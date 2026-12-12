# Cలో టాస్క్‌లు# (.NET)

ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP స్పెసిఫికేషన్ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ఈ వేరియంట్ అధికారిక
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
ప్యాకేజీని ఉపయోగిస్తుంది; ఎక్స్‌టెన్షన్‌ను చేతితో రాయదు. ముందుగా
[పాఠం అవలోకనాన్ని](../../README.md) చదవండి. ఈ [Python పరిష్కారం](../python/README.md)
పూర్తి ప్రయోగశాల. ఇది దానికంటే చిన్న ఉదాహరణ. ఇది ఆప్ట్-ఇన్, టాస్క్
హ్యాండిల్, పోలింగ్, రద్దు, అలాగే ప్రతి టాస్క్‌ను దాన్ని సృష్టించిన కాలర్‌కు ఎలా
బైండ్ చేయాలో చూపిస్తుంది.

## ముందస్తు అవసరాలు

| సాధనం లేదా ప్యాకేజీ | వెర్షన్ |
| --- | --- |
| .NET SDK | 10.0.404 (లక్ష్యం `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks ఒక ఎక్స్‌టెన్షన్, కాబట్టి ఇది ప్రత్యేక ప్యాకేజీలో అందించబడుతుంది. కోర్
`ModelContextProtocol` ప్యాకేజీలో ఇది ఉండదు.

## ఫైళ్లు

| ఫైల్ | దాని పని |
| --- | --- |
| `TasksReport.csproj` | ప్రాజెక్ట్ మరియు దాని ప్యాకేజీ వెర్షన్ పిన్‌లు. |
| `ReportTools.cs` | నెమ్మదిగా పనిచేసే `generate_report` సాధనం. దీనికి టాస్క్‌ల గురించి తెలియదు. |
| `OwnedTaskStore.cs` | ఒక `IMcpTaskStore` ప్రతి టాస్క్‌ను దాన్ని సృష్టించిన కాలర్‌కు బైండ్ చేసే ర్యాపర్. |
| `Program.cs` | stdio సర్వర్. `AddReportServer` సాధనాన్ని నమోదు చేసి, దాన్ని పిలుస్తుంది `WithTasks(store)`. |
| `SelfTest.cs` | నిజమైన SDKతో చేసే ఐదు అంగీకార తనిఖీలు; వీటిని `--self-test`. |

## స్వీయ-పరీక్షను అమలు చేయండి

ఈ డైరెక్టరీలో:

```powershell
dotnet run -- --self-test
```

ఎగ్జిట్ కోడ్ `0` ప్రతి తనిఖీ విజయవంతమైనప్పుడు మాత్రమే 0 అవుతుంది. ఈ అవుట్‌పుట్ వస్తుందని ఆశించండి. టాస్క్ IDలు
ప్రతి అమలులో మారుతాయి.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

మొదటి నాలుగు తనిఖీలు, ఇన్-మెమరీ స్ట్రీమ్‌ల ద్వారా Alice మరియు Bob అనే ఇద్దరు కాలర్‌లను
కలుపుతాయి. ప్రతి కాలర్‌కు దాని స్వంత సర్వర్ ఇన్‌స్టాన్స్ ఉంటుంది, కానీ ఇద్దరూ ఒకే టాస్క్
స్టోర్‌ను పంచుకుంటారు—ఒకే డిప్లాయ్‌మెంట్‌లో సైన్ ఇన్ చేసిన ఇద్దరు వినియోగదారుల్లా. చివరి తనిఖీ ఈ
ప్రోగ్రామ్‌ను చైల్డ్ ప్రాసెస్‌లో stdio సర్వర్‌గా ప్రారంభిస్తుంది.

ప్రతి క్లయింట్ `McpClientOptions.ProtocolVersion` కు పిన్ చేస్తుంది `2026-07-28`కాబట్టి,
పాత రివిజన్‌నే మాట్లాడగల సర్వర్ ఈ రన్‌లో విఫలమవుతుంది. ఇది పాత వెర్షన్‌కు
తిరిగి తగ్గదు.

## సర్వర్‌ను అమలు చేయండి

లేకపోతే `--self-test`ఈ ప్రోగ్రామ్ stdio MCP సర్వర్ అవుతుంది. MCP హోస్ట్‌ను దీనికి
కనెక్ట్ చేయండి:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

లాగ్‌లు stderrకు వెళ్తాయి, ఎందుకంటే stdoutలో JSON-RPC సందేశాలు ఉంటాయి.

## ఇది ఎలా పనిచేస్తుంది

సర్వర్ ఒక్కసారి ఆప్ట్-ఇన్ చేస్తుంది:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` దీనిని ప్రకటిస్తుంది `io.modelcontextprotocol/tasks` ఎక్స్‌టెన్షన్‌ను, అలాగే
అందిస్తుంది `tasks/get`, `tasks/update`మరియు `tasks/cancel`. డిఫాల్ట్‌గా ప్రతి సాధనం
టాస్క్‌గా అమలవుతుంది. అభ్యర్థన ఆప్ట్-ఇన్ చేసినప్పుడే ఒక కాల్ టాస్క్ అవుతుంది:

- `CallToolAsync` ఆప్ట్-ఇన్ చేయదు, కాబట్టి ఫలితం నేరుగా ఇన్‌లైన్‌లో తిరిగి వస్తుంది
  `resultType: "complete"`.
- `CallToolAsTaskAsync` అభ్యర్థనకు ఎక్స్‌టెన్షన్‌ను జోడిస్తుంది. సర్వర్ తిరిగి ఇస్తుంది
  ఒక `CreateTaskResult` తో `resultType: "task"`, టాస్క్ ID, అలాగే పోలింగ్
  విరామాన్ని; ఆపై సాధనాన్ని బ్యాక్‌గ్రౌండ్‌లో అమలు చేస్తుంది.
- `GetTaskAsync(taskId)` తిరిగి ఇస్తుంది `working` టాస్క్ చేరుకునే వరకు
  `completed`, `failed`లేదా `cancelled`వేచి ఉండండి `PollIntervalMs` కాల్‌ల మధ్య.
- `CancelTaskAsync(taskId)` టాస్క్‌ను ఆపాలని మీరు కోరుతున్నారని మాత్రమే సూచిస్తుంది. కొనసాగించండి
  చివరి స్థితిని చూడటానికి పోలింగ్ చేయడం. ఇప్పటికే పూర్తయిన టాస్క్ దాని
  స్థితిని అలాగే ఉంచుతుంది.

## టాస్క్‌లను కాలర్‌కు బైండ్ చేయండి

`InMemoryMcpTaskStore` టాస్క్‌ను ఎవరు సృష్టించారో ట్రాక్ చేయదు. దానంతట అదే ఉంటే, ఏ
టాస్క్ ID తెలిసిన క్లయింట్ అయినా ఆ టాస్క్‌ను చదవవచ్చు లేదా రద్దు చేయవచ్చు. `OwnedTaskStore`
ప్రతి కాలర్‌కు ఒకసారి షేర్డ్ స్టోర్‌ను ర్యాప్ చేస్తుంది:

- `CreateTaskAsync` కాలర్‌ను యజమానిగా నమోదు చేస్తుంది.
- `GetTaskAsync` తిరిగి ఇస్తుంది `null` మరో కాలర్ టాస్క్‌కు. అప్పుడు SDK
  సమాధానంగా ఇస్తుంది `-32602 Unknown task`, ID లేనప్పుడు ఇచ్చే అదే ఎర్రర్‌ను; అందువల్ల
  ఇతర కాలర్‌ల టాస్క్ IDలను ఎవరూ అన్వేషించలేరు.
- `SetCancelledAsync` మరియు `ResolveInputRequestsAsync` అదే ఎర్రర్‌ను విసురుతాయి
  మరో కాలర్ టాస్క్‌కు.

రద్దు నిరాకరణ తప్పనిసరిగా **విసరాలి**. SDK 2.4.1లో, `tasks/cancel` హ్యాండ్లర్
విస్మరిస్తుంది `bool` అది `SetCancelledAsync` తిరిగి ఇస్తుంది. ఆపై అది
అదే సర్వర్ ఇన్‌స్టాన్స్‌లో ఉంటే నడుస్తున్న పనిని రద్దు చేస్తుంది; అలాగే ఎల్లప్పుడూ
అంగీకరిస్తుంది. స్టోర్ `different caller denied` ను పట్టించుకోకపోతే
కాలర్‌ను లేదా విసరడానికి బదులుగా `false` తిరిగి ఇస్తే తనిఖీ విఫలమవుతుంది.

## పరిమితులు

- **ఇన్-మెమరీ స్టోర్.** పునఃప్రారంభించిన తర్వాత టాస్క్‌లు నిలిచి ఉండవు. ఈ
  [Python పరిష్కారం](../python/README.md) కొత్త ప్రాసెస్ నుంచి టాస్క్‌ను
  తిరిగి ప్రారంభించే, నిల్వ ఉండే SQLite స్టోర్‌ను చూపిస్తుంది.
- **కాలర్ గుర్తింపు స్థిరమైన స్ట్రింగ్.** stdioకు ఒక స్థానిక వినియోగదారుడే ఉంటారు, కాబట్టి
  సర్వర్ ఉపయోగిస్తుంది `local:stdio`. HTTPలో, కాలర్‌ను
  ధృవీకరించిన ప్రిన్సిపల్ నుంచి పొందండి. ఆ HTTP బైండింగ్ **ధృవీకరించబడలేదు**: ఈ నమూనా
  దాన్ని అమలు చేయదు, పరీక్షించదు కూడా.
- **రెండు ప్యాకేజీలనూ కలిపి అప్‌గ్రేడ్ చేయండి.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 ఖచ్చితంగా దీనిపైనే ఆధారపడుతుంది `ModelContextProtocol` 2.4.1 (`[2.4.1]`), కాబట్టి పిన్ చేయండి
  రెండింటినీ ఒకే వెర్షన్‌కు. అప్‌గ్రేడ్ చేయడానికి ముందు
  [విడుదల గమనికలను](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  చదవండి.
- **ముందుగా క్లయింట్‌లను అప్‌గ్రేడ్ చేయండి.** 2.4.1 నుంచి, Tasks ఫలితాల్లో ఎల్లప్పుడూ
  `ttlMs`ఉంటుంది; అపరిమిత జీవితకాలాన్ని `"ttlMs": null`గా పంపిస్తారు. Tasks క్లయింట్‌లు
  2.4.0లో దీన్ని చదవలేవు `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  ఈ సర్వర్ దీన్ని సెట్ చేస్తుంది `DefaultTimeToLive` 15 నిమిషాలకు, కాబట్టి ఇది సంఖ్యను పంపుతుంది.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->