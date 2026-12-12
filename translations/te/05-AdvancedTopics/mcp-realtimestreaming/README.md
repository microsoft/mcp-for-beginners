# MCP ద్వారా నిజ-సమయ డేటాను ప్రాసెస్ చేయండి

> ఈ పాఠం లక్ష్యంగా పెట్టుకుంది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

అమలు చేయగల ఉదాహరణలు Pythonను ఉపయోగిస్తాయి **3.13.17** మరియు `mcp` **2.3.0** నుండి
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**దశ 5 · అధునాతన · అంచనా సమయం 60–120 నిమిషాలు**, సెటప్, డౌన్‌లోడ్‌లు,
మరియు క్లౌడ్ ప్రొవిజనింగ్ మినహా. పూర్తి చేయండి [మాడ్యూల్ 09](../../09-CaseStudy/README.md)
మరియు సిద్ధం చేసుకోండి [స్థానిక పరీక్షా వాతావరణాన్ని](../README.md#run-and-validate).
బ్రోకర్ అనేది అప్లికేషన్ల మధ్య ఈవెంట్‌లను స్వీకరించి పంపిణీ చేసే సేవ.
Pulsar సబ్‌స్క్రిప్షన్ వినియోగదారులు సందేశాలను ఎలా పంచుకుంటారు, ధృవీకరిస్తారు అనేదాన్ని నిర్వచిస్తుంది.
సర్వర్-పంపిన ఈవెంట్‌లు (SSE) HTTP ద్వారా సర్వర్ ఈవెంట్‌లను పంపే ఒక మార్గం.

## అభ్యసన లక్ష్యాలు

- బ్రోకర్ డేటా స్ట్రీమింగ్‌ను MCP ప్రతిస్పందన స్ట్రీమింగ్ నుండి వేరు చేయండి.
- అభ్యర్థన పరిధిలోని పురోగతితో పరిమిత ఈవెంట్ బ్యాచ్‌ను ప్రాసెస్ చేయండి.
- బ్యాక్‌ప్రెషర్, రద్దు, క్రమబద్ధీకరణ, రీప్లే విధానాలను వర్తింపజేయండి.
- టాస్క్ హ్యాండిల్, సబ్‌స్క్రిప్షన్, అభ్యర్థన పురోగతి—వీటిలో దేనిని ఎంచుకోవాలో తెలుసుకుని,
  ప్రతి దాని వైఫల్యం నుంచి తిరిగి కోలుకోండి.
- Kafka/పరస్పర అనుకూల MCP ఎండ్‌పాయింట్ వెనుక Pulsar సమీకరణాన్ని రూపొందించండి.

## ఉదాహరణను అమలు చేయండి

దీనితో ప్రారంభించండి `stream_observations` లో
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). ఇది 1-10
సింథటిక్ పరిశీలనలను ప్రాసెస్ చేసి, ఒక్కొక్కటి తర్వాత పురోగతిని తెలియజేసి, తుది
నిర్మిత ఫలితాన్ని అందిస్తుంది. సింథటిక్ విలువలు స్పష్టమైన పరీక్షా ఫిక్చర్‌లు; బ్రోకర్ విఫలమైనప్పుడు
ఉత్పత్తి ప్రత్యామ్నాయంగా ఉపయోగించేవి కావు.

దీనినుంచి `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

పరీక్ష అధికారిక SDK ద్వారా కాల్ చేసి, పరిశీలనల క్రమం, మూడు పురోగతి నవీకరణలను ధృవీకరించి, తుది
ఫలితాన్ని తనిఖీ చేస్తుంది `resultType: "complete"`.
క్లయింట్ అవుట్‌పుట్‌లో,
క్రమ సంఖ్య విలువలతో `0`, `1`, మరియు `2`. Python దిగుమతి విఫలమైతే,
దీనిలోని వాతావరణాన్ని సక్రియం చేయండి [మాడ్యూల్ సెటప్](../README.md#run-and-validate).
ఈ [క్యూ అడాప్టర్](../../../../05-AdvancedTopics/samples/queue_transport.py) పరిమిత
ఒక-సందేశ క్యూ‌లు, నిర్ణీత ట్రాన్స్‌పోర్ట్ శుభ్రపరిచే విధానాన్ని చూపిస్తుంది.

## మూడు వేర్వేరు స్ట్రీమ్‌లు

| స్ట్రీమ్ | ప్రయోజనం | జీవితకాలం |
| --- | --- | --- |
| బ్రోకర్ టాపిక్ | శాశ్వత ఈవెంట్‌లు, చెక్‌పాయింట్లు | MCPపై ఆధారపడదు |
| టూల్ ప్రతిస్పందన/పురోగతి | ఒక ఆపరేషన్ కోసం పనిని నివేదించండి | ఆ అభ్యర్థన |
| `subscriptions/listen` | ఎంచుకుని ప్రారంభించే మార్పు నోటిఫికేషన్‌లు | ఒక POST స్ట్రీమ్ |

యాదృచ్ఛిక టెలిమెట్రీని MCP వనరు-మార్పు నోటిఫికేషన్‌లుగా పంపవద్దు; అలాగే
సాధారణ బ్రోకర్ సబ్‌స్క్రిప్షన్‌లా టూల్ అభ్యర్థనను నిరవధికంగా తెరిచి ఉంచవద్దు. పరిమిత
ప్రశ్నలు, స్నాప్‌షాట్‌లు లేదా అప్లికేషన్‌కు తగిన సర్వర్-సృష్టించిన కర్సర్ హ్యాండిల్‌లను అందించండి.
హ్యాండిల్‌ల గడువు ముగియాలి, వాటిని రద్దు చేయగలగాలి, ప్రతి వినియోగంలో అనుమతి తనిఖీ జరగాలి.

MCPలో అన్ని కనెక్షన్‌లకు ఉమ్మడైన ప్రారంభీకరణ లేదా ప్రోటోకాల్ సెషన్ ఉండదు. విరిగిన
ప్రతిస్పందన స్ట్రీమ్‌లో ప్రస్తుత అభ్యర్థన పోతుంది; ప్రస్తుత Streamable HTTP, SSE ఈవెంట్ IDల ద్వారా తిరిగి ప్రారంభించదు లేదా
ద్వారా కొనసాగించదు `Last-Event-ID`అప్లికేషన్ కర్సర్ ఉద్దేశపూర్వక రీప్లేకు
మద్దతు ఇవ్వగలదు, కానీ అది ట్రాన్స్‌పోర్ట్ పునఃప్రారంభ సామర్థ్యం కాదు.

## తర్వాత మళ్లీ అడగండి, మారినప్పుడు నాకు చెప్పండి లేదా దాని పురోగతి ఎలా ఉందో చెప్పండి

క్లయింట్ సమాధానం కోసం వేచి ఉండలేనప్పుడు, అది మూడు
ప్రశ్నల్లో ఒకదాన్ని అడుగుతోంది. MCP 2026-07-28 ఒక్కో ప్రశ్నకు వేర్వేరు విధానాన్ని సమాధానంగా ఇస్తుంది; వాటిలో ప్రతి
ఒక్కటి వేర్వేరు విధంగా విఫలమవుతుంది. “స్ట్రీమింగ్” అనే పదం ఆధారంగా కాకుండా, మీరు అడిగే ప్రశ్న ఆధారంగా ఎంచుకోండి:
ఈ విధంగా:

| నమూనా | MCP విధానం | ఉపయోగించే స్ట్రీమ్ | ఎవరు ప్రారంభిస్తారు | వైఫల్యం జరిగినప్పుడు ఏమవుతుంది | క్లయింట్ తర్వాత ఏమి చేస్తుంది | ల్యాబ్ |
| --- | --- | --- | --- | --- | --- | --- |
| **తర్వాత మళ్లీ అడగండి** | Tasks ఎక్స్‌టెన్షన్, `io.modelcontextprotocol/tasks`. ఇది మీరు ఎంచుకుని ప్రారంభించే బీటా ఎక్స్‌టెన్షన్; కోర్ ప్రోటోకాల్‌లో భాగం కాదు. ఒక కాల్ టాస్క్ హ్యాండిల్‌ను ఇస్తుంది; ఆ తర్వాత మీరు ఉపయోగించేది `tasks/get`, `tasks/update`, మరియు `tasks/cancel`. | ఏదీ తెరిచి ఉంచబడదు. ప్రతి పోలింగ్ దాని స్వంత ప్రతిస్పందనతో కూడిన చిన్న అభ్యర్థన. | క్లయింట్ ఎక్స్‌టెన్షన్‌ను ప్రకటిస్తుంది. ఒక్కో అభ్యర్థనకు హ్యాండిల్ ఇవ్వాలా వద్దా అని సర్వర్ నిర్ణయిస్తుంది. | మరొక కాలర్‌ది `tasks/get` అవుతుంది `-32602`. ఒక `tasks/cancel` టాస్క్ ఇంకా కొనసాగుతుండగానే ధృవీకరించబడుతుంది `working`. | టాస్క్ IDని శాశ్వత నిల్వలో ఉంచి, టాస్క్ తుది స్థితికి చేరేవరకు `pollIntervalMs` వద్ద పోలింగ్ చేయండి. | [Tasks ల్యాబ్](../mcp-tasks/README.md#run-the-lab) |
| **కేటలాగ్ మారినప్పుడు నాకు చెప్పండి** | కోర్ `subscriptions/listen`, వంటి ఫిల్టర్‌లతో `toolsListChanged` లేదా `resourceSubscriptions`, ధృవీకరణతో, సబ్‌స్క్రిప్షన్ IDతో గుర్తించిన నోటిఫికేషన్‌లతో. | వినడానికి చేసిన అభ్యర్థనకు చెందిన దీర్ఘకాలిక ప్రతిస్పందన స్ట్రీమ్. | క్లయింట్, తనకు కావాల్సిన నోటిఫికేషన్ రకాలను పేర్కొంటూ. | స్ట్రీమ్ ముగుస్తుంది; కానీ `subscriptions/listen` ఫలితం ఉండదు. అది ఆఫ్‌లైన్‌లో ఉన్నప్పుడు జరిగిన మార్పు మళ్లీ పంపబడదు. | కొత్త అభ్యర్థన IDతో మళ్లీ వినండి, కొత్త ధృవీకరణ కోసం వేచి ఉండండి, ఆపై మీకు అవసరమైన దాన్ని మళ్లీ చదవండి. | [సబ్‌స్క్రిప్షన్‌ల ల్యాబ్](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **ఈ అభ్యర్థన ఎలా సాగుతోందో నాకు చెప్పండి** | కోర్ `notifications/progress`, అభ్యర్థన పంపిన `progressToken` తో సరిపోల్చబడుతుంది `_meta`. | ఆ ఒక్క అభ్యర్థనకు చెందిన ప్రతిస్పందన స్ట్రీమ్. | క్లయింట్, `progressToken`ను పంపడం ద్వారా. నివేదించాలా వద్దా అని సర్వర్ నిర్ణయిస్తుంది. | 2లో 2 పురోగతి చేరిన తర్వాత ప్రతిస్పందన పోతుంది. స్ట్రీమ్‌ను కొనసాగించేదీ, ప్రతిస్పందనను మళ్లీ పంపేదీ ఏదీ ఉండదు. | ఫలితాన్ని తెలుసుకోవడానికి మళ్లీ చదవండి, లేదా కొత్త అభ్యర్థన IDతో కొత్త అభ్యర్థన పంపండి. రైట్ ఆపరేషన్‌తో పాటు ఆపరేషన్ కీని పంపండి. | [సబ్‌స్క్రిప్షన్‌ల ల్యాబ్, కాల్ స్ట్రీమ్](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

వాటిని కలిపి ఉపయోగించవచ్చు. సబ్‌స్క్రిప్షన్‌ల ల్యాబ్ ఒక వినికిడి స్ట్రీమ్‌ను తెరిచి ఉంచుతుంది
అదే సమయంలో పురోగతిని నివేదించే టూల్‌ను కాల్ చేస్తుంది; క్లయింట్ ఈ రెండింటిని
వేరు చేయడానికి `subscriptionId` మరియు `progressToken`.

### ట్రేస్‌లను సంగ్రహించి తనిఖీ చేయండి

క్రింద ఉన్న ప్రతి వైఫల్య ట్రేస్ ల్యాబ్‌ల స్వంత సర్వర్ కోడ్‌ను నిజంగా అమలు చేయడం ద్వారా వచ్చింది;
చేతితో రాసిన ఉదాహరణ కాదు. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) అమలు చేస్తుంది
ప్రతి సందర్భాన్ని ప్రత్యేక Python ప్రాసెస్‌లో, ప్రతి సందేశాన్ని రికార్డ్ చేస్తూ, ఒక వైఫల్యాన్ని ప్రవేశపెడుతూ
నుంచి `05-AdvancedTopics/mcp-realtimestreaming/traces`, అమలు చేయండి:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` రెండు ల్యాబ్‌లను మళ్లీ అమలు చేసి, కొత్త క్యాప్చర్‌ను సేవ్ చేసిన
ఫిక్చర్‌లతో పోలుస్తుంది. ఇది ముద్రించేది `Checked 3 fixtures: a fresh capture of each lab matches.`
స్క్రిప్ట్‌ను `--check` ఉపయోగించకుండా అమలు చేస్తే, ల్యాబ్ మారిన తర్వాత ఫిక్చర్‌లు తిరిగి వ్రాయబడతాయి.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) సేవ్ చేసిన ఫిక్చర్‌లను మాత్రమే చదువుతుంది, కనుక దీనికి
నెట్‌వర్క్ అవసరం లేదు. ఇది ముగింపులో `Ran 19 tests` మరియు `OK`ను చూపిస్తుంది; ప్రతి పరీక్షకు
තనిఖీ చేసే అంశం ఆధారంగా పేరు ఉంటుంది, ఉదాహరణకు
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

ప్రతి భాగాన్ని ఒక్కో సందేశానికి ఒక పంక్తిగా సంక్షిప్తం చేశారు:

- `->` క్లయింట్ నుంచి సర్వర్‌కు వెళ్లే సందేశం, `<-` సర్వర్ నుంచి క్లయింట్‌కు వెళ్లే సందేశం, `XX` సర్వర్
  సందేశాన్ని టెస్ట్ రిలే వదిలివేసింది.
- `#` పంక్తులు క్లయింట్ యాప్ చూసినదాన్ని లేదా ల్యాబ్ చేసిన చర్యను చూపిస్తాయి.
- ఈ భాగాల్లో `jsonrpc`, ప్రతి అభ్యర్థనకు సంబంధించిన `_meta` (ప్రోటోకాల్ వెర్షన్,
  క్లయింట్ సమాచారం, సామర్థ్యాలు), క్యాష్ సూచనలు, TTLలు, టాస్క్ టైమ్‌స్టాంప్‌లు,
  `isError: false`, కంటెంట్ `type`, అలాగే వనరుకు చెందిన `uri` మరియు `mimeType` ను
  రీడ్ ఫలితాల్లో వదిలేశారు. అలాగే `server/discover` మరియు `tools/list`
  మార్పిడి వివరాలనూ వదిలేశారు. ఇందులో ఉంచింది `progressToken` మరియు సబ్‌స్క్రిప్షన్ ID. ఫిక్చర్‌లలో
  ప్రతి సందేశం ఉంటుంది; అలాగే `test_readme_excerpts_come_from_the_fixtures`
  ప్రతి భాగంలోని పంక్తిని వాటితో పోల్చి తనిఖీ చేస్తుంది.

### వైఫల్య ట్రేస్: తర్వాత మళ్లీ అడగండి

మూలం: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
ఇక్కడి నుంచి సంగ్రహించబడింది [Python Tasks ల్యాబ్](../mcp-tasks/solution/python/README.md)
మెమరీలోని Streamable HTTP ద్వారా. ప్రతి `->` మరియు `<-` జత ఒక POST, దాని
HTTP ప్రతిస్పందనను సూచిస్తుంది. Alice, Bob వేర్వేరు క్లయింట్లు; వారికి వారి స్వంత బేరర్
టోకెన్‌లు ఉన్నాయి, అందువల్ల ప్రతి ఒక్కరూ అభ్యర్థన ID 1తో ప్రారంభిస్తారు; `server/discover`. `<taskId>`
యాదృచ్ఛిక టాస్క్ IDని భర్తీ చేస్తుంది; ఫిక్చర్‌లో ఎప్పుడూ `Authorization`
హెడర్ నమోదు కాదు.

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

**ఇది చూపించేది:** టాస్క్ హ్యాండిల్ అనేది ఆధారపత్రం కాదు; రద్దు
ధృవీకరణ అంటే పని ముగిసిందని కాదు. Bobకు నిరాకరణ వస్తుంది; Alice టాస్క్
అలానే `working` ఉంటుంది; తర్వాతి పోలింగ్‌లో `cancelled`.

చూపబడే వరకు `tasks/get` ప్రతిస్పందనలో, `resultType: "complete"` ప్రతిస్పందనను వివరిస్తుంది;
మరియు `status` టాస్క్‌ను వివరిస్తుంది. ఈ నియమాలు
[Tasks స్పెసిఫికేషన్](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [టాస్క్ రద్దు](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  "విజయవంతమైతే, సర్వర్ **తప్పనిసరిగా** ఖాళీ
  ఫలితంతో అభ్యర్థనను ధృవీకరించాలి." టాస్క్ యొక్క గమనించగల స్థితి "**అవకాశం ఉంది** అలానే `working` (కొనసాగవచ్చు
  లేదా మరేదైనా తుది కాని స్థితిలో) ధృవీకరణ తర్వాత కూడా ఉండవచ్చు." "రద్దు అనేది
  **సహకారపూర్వకమైనది**: అభ్యర్థన ఉద్దేశాన్ని తెలియజేస్తుంది; దాన్ని గౌరవించాలా,
  ఎప్పుడు గౌరవించాలా అన్నది సర్వర్ నిర్ణయిస్తుంది."
- [భద్రతా అంశాలు](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  "సర్వర్‌లు **తప్పనిసరిగా** ప్రతి టాస్క్-సంబంధిత అభ్యర్థనపై ప్రామాణీకరణ, అనుమతి తనిఖీలు
  చేసి, క్లయింట్‌కు టాస్క్‌ను యాక్సెస్ చేసే అనుమతి ఉందని నిర్ధారించాలి
  ."
- [టాస్క్ పోలింగ్](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  "క్లయింట్‌లు **చేయాలి** టాస్క్ IDలను శాశ్వత నిల్వలో భద్రపరచాలి, తద్వారా పోలింగ్
  క్రాష్ లేదా పునఃప్రారంభం తర్వాత కొనసాగించవచ్చు."

"చెల్లని లేదా లేని `taskId`కోసం, స్పెసిఫికేషన్‌లోని
[ప్రోటోకాల్ దోషాలు](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
ఇలా చెబుతున్నాయి: "సర్వర్‌లు **తప్పనిసరిగా** ఈ దోషాన్ని `tasks/get`కోసం తిరిగి ఇవ్వాలి" అంటే `-32602`.
మరొక కాలర్‌కు చెందిన టాస్క్ కోసం ఏ దోషాన్ని ఇవ్వాలో స్పెసిఫికేషన్ నిర్వచించదు. అదే
`-32602` తిరిగి ఇవ్వడం ఈ ల్యాబ్ యొక్క
[విధానం](../mcp-tasks/README.md#practice-in-this-lab); దాంతో కాలర్‌కు మరొకరి టాస్క్ ఉందో లేదో
తెలియదు. క్లయింట్
ను పిలిచిన తర్వాత పోలింగ్ ఆపడానికి కూడా స్పెసిఫికేషన్ అనుమతిస్తుంది. ఫలితం మీకు ముఖ్యమైతే, `tasks/cancel`పోలింగ్ కొనసాగించండి: పని ఇంకా
గా పూర్తవవచ్చు `completed`.

### వైఫల్య ట్రేస్: కేటలాగ్ మారినప్పుడు నాకు చెప్పండి

మూలం:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
ఇక్కడి నుంచి సంగ్రహించబడింది [సబ్‌స్క్రిప్షన్‌ల ల్యాబ్](../../03-GettingStarted/19-subscriptions/README.md)
అధికారిక SDK యొక్క మెమరీలోని స్ట్రీమ్‌ల ద్వారా; ఇవి
stdio ద్వారా వెళ్లే సందేశాలనే మోస్తాయి. `A`, `writer`, మరియు `B` ఒకే సర్వర్‌కు చెందిన మూడు క్లయింట్ కనెక్షన్‌లు,
ఒక బోర్డు. అభ్యర్థన IDలు SDKకి చెందినవే; ఏదీ దాచలేదు.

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

**ఇది చూపించేది:** కొత్త వినికిడి స్ట్రీమ్‌కు కొత్త ID, కొత్త
ధృవీకరణ వస్తాయి; కానీ అది కోల్పోయిన మార్పు రాదు. క్లయింట్‌కు
`Missed during disconnect` బోర్డును మళ్లీ చదివినప్పుడే తెలుస్తుంది; దాని
రివిజన్ 0 నుంచి రివిజన్ 1కి మారింది.

ఈ నియమాలు
[Subscriptions](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
పేజీ నుంచి వచ్చాయి:

- [ధృవీకరణ](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  "సర్వర్ **తప్పనిసరిగా** పంపాలి `notifications/subscriptions/acknowledged` సబ్‌స్క్రిప్షన్ IDని కలిగి ఉన్న మొదటి సందేశంగా
  ను `_meta` కింద
  `io.modelcontextprotocol/subscriptionId`".
- [సజావుగా మూసివేత](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  పూర్తి ఫలితం లేకుండానే ట్రాన్స్‌పోర్ట్ మూసుకుపోతే, అది "
  అనూహ్యంగా డిస్‌కనెక్ట్ అయిందని సూచిస్తుంది; క్లయింట్ దాన్ని **గా** తిరిగి కనెక్ట్ కావడానికి ఒక సంకేతంగా
  పరిగణించవచ్చు." stdioలో, "క్లయింట్ **తప్పనిసరిగా** మళ్లీ పంపాలి `subscriptions/listen` ద్వారా
  సబ్‌స్క్రిప్షన్‌లను తిరిగి స్థాపించడానికి — కనెక్షన్‌లు మళ్లీ కలిసినప్పుడు సర్వర్ ఎలాంటి సబ్‌స్క్రిప్షన్ స్థితినీ నిల్వచేసి ఉంచదు."
  "

కొత్త స్ట్రీమ్‌లో కోల్పోయిన మార్పు మళ్లీ పంపబడదు; అందుకే కొత్త ధృవీకరణ తర్వాత మళ్లీ చదవడం ద్వారా క్లయింట్ తాజా స్థితిని పొందుతుంది. ల్యాబ్ ఒక
వనరు యొక్క నవీకరణలకు సబ్‌స్క్రైబ్ అవుతుంది. ఇక్కడ సబ్‌స్క్రిప్షన్
అప్‌డేట్‌లను `toolsListChanged`, `promptsListChanged`మరియు
`resourcesListChanged` ఫిల్టర్‌లు అదే వినికిడి స్ట్రీమ్, ధృవీకరణ,
పునరుద్ధరణను ఉపయోగిస్తాయి; అయితే ఈ ట్రేస్ వాటిని పరీక్షించదు.

### వైఫల్య ట్రేస్: ఈ అభ్యర్థన ఎలా సాగుతోందో నాకు చెప్పండి

మూలం: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
ఇక్కడి నుంచి సంగ్రహించబడింది; సబ్‌స్క్రిప్షన్‌ల ల్యాబ్‌లోని `import_tasks` మరియు `add_task` టూల్‌ల ద్వారా
అదే మెమరీలోని స్ట్రీమ్‌లపై. కనెక్షన్ `C` కు వినికిడి స్ట్రీమ్ ఇప్పటికే
`listen-1` తెరిచి ఉంది. రిలే రెండు ప్రతిస్పందనలను వదిలివేస్తుంది: `import_tasks` తర్వాతి ఫలితం,
రెండు పురోగతి నోటిఫికేషన్‌ల తర్వాత, అలాగే కీతో చేసిన `add_task`కు వచ్చిన ప్రతిస్పందన. SDK యొక్క
ఒక-సెకను గడువు ముగింపు అప్పుడు నివేదిస్తుంది `-32001`.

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

**ఇది చూపించేది:** పురోగతి 2లో 2కి చేరింది; కానీ ప్రతిస్పందన ఎప్పుడూ రాలేదు, కాబట్టి
ప్రగతి సమాచారం పని జరుగుతోందని క్లయింట్‌కు తెలిపింది, అది ఎలా ముగిసిందో కాదు. క్లయింట్
చదివి దిగుమతి ఫలితాన్ని తెలుసుకుంటుంది, ఆపై అదే ఆపరేషన్ కీతో కొత్త అభ్యర్థనగా వ్రాతను మళ్లీ ప్రయత్నిస్తుంది
(ID 4, 3 కాదు) అదే ఆపరేషన్ కీతో; సర్వర్ దాన్ని
రెండుసార్లు వర్తింపజేయదు.

ఈ నియమాలు స్పెసిఫికేషన్ నుంచి వచ్చాయి:

- [మార్పుల నమోదు, ప్రధాన మార్పు 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "అభ్యర్థన పరిధికి చెందిన నోటిఫికేషన్‌లు, ఉదాహరణకు `notifications/progress` మరియు
  `notifications/message` వంటివి, అవి సంబంధితమైన
  అభ్యర్థనకు చెందిన ప్రతిస్పందన స్ట్రీమ్‌లోనే కొనసాగుతాయి; `subscriptions/listen` స్ట్రీమ్‌లో కాదు".
- [మార్పుల నమోదు, ప్రధాన మార్పు 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "ప్రతిస్పందన స్ట్రీమ్ తెగిపోతే, మధ్యలో ఉన్న అభ్యర్థన పోతుంది; క్లయింట్లు **MUST**
  కొత్త అభ్యర్థన IDతో దాన్ని కొత్త అభ్యర్థనగా మళ్లీ పంపాలి".
- [ప్రగతి](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  "ప్రగతి నోటిఫికేషన్‌లు **MUST** పూర్తయిన తర్వాత ఆగిపోవాలి".
- [రద్దు](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  stdioలో, "క్లయింట్ **MUST** అభ్యర్థన IDని సూచించే ఒక `notifications/cancelled`
  నోటిఫికేషన్ పంపాలి." Streamable HTTPలో, "
  SSE ప్రతిస్పందన స్ట్రీమ్‌ను మూసివేయడమే రద్దు సంకేతం."

ఈ మెమరీలోని స్ట్రీమ్‌లలో, stdioలో మాదిరిగానే, లిసన్ అప్‌డేట్ మరియు ప్రగతి
ఒకే ఛానెల్‌ను పంచుకుంటాయి; `subscriptionId` మరియు `progressToken` వాటిని వేరుగా ఉంచండి.
Streamable HTTPలో, ప్రగతి `tools/call` POST యొక్క స్వంత SSE
ప్రతిస్పందన స్ట్రీమ్‌లో ప్రయాణించేది. `-32001` ఇది Python SDKలోని టైమ్‌ఔట్ కోడ్; స్పెసిఫికేషన్ లోపం కాదు:
మార్పుల నమోదు `-32000` ను `-32019` అమలు నిర్ణయానికి వదిలేస్తుంది.
`operation_key` ఆర్గ్యుమెంట్ ప్రోటోకాల్ లక్షణం కాదు; ఇది ల్యాబ్‌లోని ఇంజినీరింగ్ పద్ధతి. చూడండి
; [విశ్వసనీయత సైడ్‌కార్లు](../../08-BestPractices/reliability-sidecars/README.md).

## ఒక టూల్ వెనుక Kafka లేదా Pulsarను కనెక్ట్ చేయండి

ప్రామాణిక MCP సర్వర్‌ను పబ్లిక్ ఇంటర్‌ఫేస్‌గా ఉంచి, అంతర్గతంగా బ్రోకర్
కన్స్యూమర్‌ను ఉపయోగించండి. Kafka కోసం, టాపిక్/పార్టిషన్ ప్రామాణీకరణ, కన్స్యూమర్-గ్రూప్ యాజమాన్యం, ఆఫ్‌సెట్ కమిట్‌లు, డూప్లికేట్‌ల నిర్వహణను నిర్వచించండి. Pulsar కోసం,
సబ్‌స్క్రిప్షన్ రకం, అక్‌నాలెడ్జ్‌మెంట్‌లు, నెగటివ్ అక్‌నాలెడ్జ్‌మెంట్‌లు,
రీడెలివరీ విధానాన్ని నిర్వచించండి. అనుమతించిన జాబితా నుంచి తప్పించుకోవడానికి
మోడల్ అందించిన టాపిక్ లేదా సబ్‌స్క్రిప్షన్‌ను ఉపయోగించవద్దు.
అనుమతుల జాబితా.

అంతర్గత క్యూలకు పరిమితి విధించి, అపరిమిత మెమరీకి బదులుగా బ్యాక్‌ప్రెషర్‌ను ఉపయోగించండి.
డెడ్‌లైన్‌లు, రద్దును ముందుకు పంపండి; లైఫ్‌సైకిల్
క్లీనప్‌లో కన్స్యూమర్‌లను మూసివేయండి. సందేశం అందినట్లు చేసే అక్‌నాలెడ్జ్‌మెంట్‌ను విజయవంతమైన ప్రాసెసింగ్ నుంచి వేరు చేయండి.
మీ అప్లికేషన్ ఇన్‌వేరియంట్ నెరవేరిన తర్వాత మాత్రమే సురక్షితమైన చెక్‌పాయింట్‌ను నమోదు చేయండి.
MCPగానీ బ్రోకర్‌గానీ సైడ్ ఎఫెక్ట్‌ను స్వయంచాలకంగా ఒక్కసారే జరిగేలా చేయవు.

IoT కోసం, ఈవెంట్ సమయాన్ని ఉపయోగించి ఆలస్యంగా వచ్చే రీడింగ్‌లను అనుమతించండి. ఆర్థిక లేదా కార్యాచరణ
నిర్ణయాల కోసం, తక్కువ లేటెన్సీని సరైనదనంతో సమానంగా పరిగణించవద్దు; పాత డేటా,
క్రమం తప్పిన డేటా విధానాలను నిర్వచించండి. అనలిటిక్స్ కోసం, రీప్లే/బ్యాక్‌ఫిల్ పనిభారాల నుంచి వేరు చేసి,
పంచుకున్న కోటాలకు రక్షణ కల్పించండి.

## పరిమితులను పరీక్షించి, ఆధారాలు సేకరించండి

పరిమితమైన టూల్ ఇంటర్‌ఫేస్‌ను అలాగే ఉంచుతూ, సింథటిక్ పరిశీలన ప్రొడ్యూసర్ స్థానంలో మీరు నియంత్రించే బ్రోకర్‌ను ఉపయోగించండి.
డూప్లికేట్, క్రమం తప్పిన ఈవెంట్‌లు, కన్స్యూమర్
వైఫల్యం, గడువు ముగిసిన కర్సర్, రద్దు, నిండిన అంతర్గత క్యూను పరీక్షించండి. అభ్యర్థన లేటెన్సీతో పాటు
ఈవెంట్ మొదలైనప్పటి నుంచి గడిచిన సమయాన్ని కూడా కొలవండి.

స్థానిక ఉదాహరణ MCP సరిహద్దును పరీక్షిస్తుంది; ఇది ప్రత్యక్ష
Kafka/లేదా Pulsar కనెక్టివిటీ, నిల్వచేసిన రీప్లే, క్లౌడ్ డిప్లాయ్‌మెంట్, త్రూపుట్ లేదా
పూర్తి ఈవెంట్-ప్రాసెసింగ్ ప్లాట్‌ఫారమ్‌ను నిరూపించదు. కేటాయించిన బ్రోకర్‌లతో వాటిని పరీక్షించండి.

వైఫల్య ట్రేస్‌లు మెమరీలోని ట్రాన్స్‌పోర్ట్‌లు, నకిలీ గడియారాన్ని ఉపయోగిస్తాయి. అవి
నిజమైన నెట్‌వర్క్ అంతరాయం, Streamable HTTP ప్రతిస్పందన స్ట్రీమ్ మధ్యలో
ప్రగతి సమయంలో తెగిపోవడం లేదా C# Tasks ల్యాబ్‌ను చూపవు.

## పరిశీలన, పునశ్చరణ

ఒక టూల్ కాల్ నుంచి వచ్చే ప్రగతి స్ట్రీమ్ శాశ్వత బ్రోకర్ సబ్‌స్క్రిప్షనా?
కాదు. అది ఆ అభ్యర్థనకే చెందుతుంది; శాశ్వత రీప్లే, చెక్‌పాయింట్‌లు వేరే
అప్లికేషన్, బ్రోకర్‌కు సంబంధించిన అంశాలు. స్థానిక ఉదాహరణ పరిమితమైన
సింథటిక్ బ్యాచ్‌ను ప్రాసెస్ చేస్తుంది, ప్రత్యక్ష ఈవెంట్‌లను కాదు.

సర్వర్ మీ అభ్యర్థన `tasks/cancel`ను అంగీకరించింది. పని ఆగిపోయిందా? తప్పనిసరిగా కాదు. రద్దు సహకారపూర్వకంగా జరుగుతుంది కాబట్టి, ఫలితం
ముఖ్యమైతే స్థితిని అడుగుతూనే ఉండండి. మీ లిసన్ స్ట్రీమ్ తెగిపోతే, మళ్లీ లిసన్ చేసి తిరిగి చదవండి: కొత్త
స్ట్రీమ్‌లో మీరు కోల్పోయినవి మళ్లీ రావు.
మీరు మిస్ అయినవి మళ్లీ అందులో ఉండవు.

## తర్వాత ఏమిటి

**మునుపటి:** [వెబ్ శోధన](../web-search-mcp/README.md) ·
**తదుపరి:** [రియల్-టైమ్ వెబ్ శోధన](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->