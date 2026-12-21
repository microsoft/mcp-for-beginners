# టాస్క్‌లు: C# (.NET)

ఈ పాఠం లక్ష్యంగా చేసుకున్నది [MCP స్పెసిఫికేషన్ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ఈ రూపాంతరంలో ఎక్స్‌టెన్షన్‌ను స్వయంగా రాసే బదులు అధికారిక
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
ప్యాకేజీని ఉపయోగిస్తుంది. ముందుగా
[పాఠం అవలోకనాన్ని](../../README.md) చదవండి. [Python పరిష్కారం](../python/README.md)
పూర్తి ల్యాబ్. ఇది చిన్న ఉదాహరణ. ఇది ఆప్ట్-ఇన్, టాస్క్
హ్యాండిల్, పోలింగ్, రద్దు, అలాగే ప్రతి టాస్క్‌ను దాన్ని సృష్టించిన
కాలర్‌కు ఎలా కట్టుబడి ఉంచాలో చూపుతుంది.

## ముందస్తు అవసరాలు

| సాధనం లేదా ప్యాకేజీ | వెర్షన్ |
| --- | --- |
| .NET SDK | 10.0.404 (లక్ష్యం `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks ఒక ఎక్స్‌టెన్షన్ కాబట్టి, దాని కోసం ప్రత్యేక ప్యాకేజీ ఉంది. ప్రధాన
`ModelContextProtocol` ప్యాకేజీలో అది ఉండదు.

## ఫైళ్లు

| ఫైల్ | దాని పని |
| --- | --- |
| `TasksReport.csproj` | ప్రాజెక్ట్ మరియు దాని నిర్దిష్ట ప్యాకేజీ వెర్షన్లు. |
| `ReportTools.cs` | నెమ్మదిగా పనిచేసే `generate_report` సాధనం. దీనికి టాస్క్‌ల గురించి తెలియదు. |
| `OwnedTaskStore.cs` | ఒక `IMcpTaskStore` ర్యాపర్; ఇది ప్రతి టాస్క్‌ను దాన్ని సృష్టించిన కాలర్‌కు కట్టుబడి ఉంచుతుంది. |
| `Program.cs` | stdio సర్వర్. `AddReportServer` సాధనాన్ని నమోదు చేసి, దీనిని పిలుస్తుంది: `WithTasks(store)`. |
| `SelfTest.cs` | అసలైన SDKపై ఐదు అంగీకార తనిఖీలు; వీటిని ఇలా అమలు చేస్తారు: `--self-test`. |

## స్వీయ పరీక్షను అమలు చేయండి

ఈ డైరెక్టరీలో:

```powershell
dotnet run -- --self-test
```

నిష్క్రమణ కోడ్ `0` అన్ని తనిఖీలు విజయవంతమైనప్పుడు మాత్రమే వస్తుంది. ఈ అవుట్‌పుట్‌ను ఆశించండి. టాస్క్ IDలు
ప్రతి అమలులో మారతాయి.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

మొదటి నాలుగు తనిఖీలు Alice మరియు Bob అనే ఇద్దరు కాలర్‌లను ఇన్-మెమరీ
స్ట్రీమ్‌ల ద్వారా కనెక్ట్ చేస్తాయి. ప్రతి కాలర్‌కు ప్రత్యేక సర్వర్ ఇన్‌స్టాన్స్ ఉంటుంది, కానీ ఇద్దరూ ఒకే టాస్క్
స్టోర్‌ను పంచుకుంటారు; ఒకే డిప్లాయ్‌మెంట్‌లో సైన్ ఇన్ చేసిన ఇద్దరు వినియోగదారుల వలె. చివరి తనిఖీ ఈ
ప్రోగ్రామ్‌ను చైల్డ్ ప్రాసెస్‌లో stdio సర్వర్‌గా ప్రారంభిస్తుంది.

ప్రతి క్లయింట్ `McpClientOptions.ProtocolVersion` ను దీనికి నిర్దిష్టంగా సెట్ చేస్తుంది: `2026-07-28`, కాబట్టి
పాత రివిజన్‌తో మాత్రమే పనిచేసే సర్వర్ ఉంటే అమలు విఫలమవుతుంది. ఇది
పాత వెర్షన్‌కు తిరిగి మారదు.

## సర్వర్‌ను అమలు చేయండి

ఇది లేకుండా: `--self-test`, ప్రోగ్రామ్ ఒక stdio MCP సర్వర్‌గా పనిచేస్తుంది. దానికి MCP హోస్ట్‌ను
అనుసంధానించండి:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

stdout JSON-RPC సందేశాలను తీసుకెళ్తుంది కాబట్టి లాగ్‌లు stderrకు వెళ్తాయి.

## ఇది ఎలా పనిచేస్తుంది

సర్వర్ ఒకసారి ఆప్ట్ ఇన్ అవుతుంది:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` ఈ ఎక్స్‌టెన్షన్‌ను ప్రకటిస్తుంది: `io.modelcontextprotocol/tasks` మరియు
వీటికి సేవలందిస్తుంది: `tasks/get`, `tasks/update`, మరియు `tasks/cancel`. డిఫాల్ట్‌గా ప్రతి సాధనం
టాస్క్‌గా అమలు కావచ్చు. అభ్యర్థన ఆప్ట్ ఇన్ చేసినప్పుడు మాత్రమే కాల్ టాస్క్‌గా మారుతుంది:

- `CallToolAsync` ఆప్ట్ ఇన్ చేయదు, కాబట్టి ఫలితం దీనితో పాటు ఇన్‌లైన్‌లో తిరిగి వస్తుంది:
  `resultType: "complete"`.
- `CallToolAsTaskAsync` అభ్యర్థనకు ఎక్స్‌టెన్షన్‌ను జోడిస్తుంది. సర్వర్ తిరిగి ఇచ్చేది
  ఒక `CreateTaskResult` దీనితో కూడినది: `resultType: "task"`, టాస్క్ ID మరియు పోలింగ్
  విరామం; ఆ తర్వాత సాధనాన్ని బ్యాక్‌గ్రౌండ్‌లో అమలు చేస్తుంది.
- `GetTaskAsync(taskId)` దీనిని తిరిగి ఇస్తుంది: `working` టాస్క్ ఈ స్థితుల్లో ఒకదానికి చేరుకునే వరకు:
  `completed`, `failed`, లేదా `cancelled`. కాల్‌ల మధ్య `PollIntervalMs` వేచి ఉండండి.
- `CancelTaskAsync(taskId)` టాస్క్‌ను ఆపాలని మీరు కోరుకుంటున్నట్లు మాత్రమే తెలియజేస్తుంది.
  తుది స్థితిని తెలుసుకోవడానికి పోలింగ్ కొనసాగించండి. ఇప్పటికే పూర్తయిన టాస్క్ తన
  స్థితిని అలాగే ఉంచుకుంటుంది.

## టాస్క్‌లను కాలర్‌కు కట్టుబడి ఉంచండి

`InMemoryMcpTaskStore` టాస్క్‌ను ఎవరు సృష్టించారో ట్రాక్ చేయదు. దానిని మాత్రమే ఉపయోగిస్తే,
టాస్క్ ID తెలుసుకున్న ఏ క్లయింట్ అయినా ఆ టాస్క్‌ను చదవవచ్చు లేదా రద్దు చేయవచ్చు. `OwnedTaskStore`
పంచుకున్న స్టోర్‌ను ప్రతి కాలర్‌కు ఒకసారి ర్యాప్ చేస్తుంది:

- `CreateTaskAsync` కాలర్‌ను యజమానిగా నమోదు చేస్తుంది.
- `GetTaskAsync` దీనిని తిరిగి ఇస్తుంది: `null` మరో కాలర్ టాస్క్ కోసం. ఆ తర్వాత SDK
  ఈ సమాధానాన్ని ఇస్తుంది: `-32602 Unknown task`, ఇది లేని IDకి ఇచ్చే అదే ఎర్రర్, కాబట్టి
  ఎవరూ ఇతర కాలర్‌ల టాస్క్ IDలను అన్వేషించలేరు.
- `SetCancelledAsync` మరియు `ResolveInputRequestsAsync` అదే ఎర్రర్‌ను త్రో చేస్తాయి
  మరో కాలర్ టాస్క్ కోసం.

రద్దు నిరాకరణ తప్పనిసరిగా **త్రో చేయాలి**. SDK 2.4.1లో, `tasks/cancel` హ్యాండ్లర్
దీనిని విస్మరిస్తుంది: `bool` దీనిని `SetCancelledAsync` తిరిగి ఇస్తుంది. ఆ తర్వాత అది
అమలవుతున్న పని అదే సర్వర్ ఇన్‌స్టాన్స్‌లో ఉంటే దానిని రద్దు చేస్తుంది; ఎల్లప్పుడూ
అంగీకారాన్ని తెలియజేస్తుంది. స్టోర్ `different caller denied` కాలర్‌ను విస్మరించినా లేదా
త్రో చేయడానికి బదులు దీనిని తిరిగి ఇచ్చినా `false` తనిఖీ విఫలమవుతుంది.

## పరిమితులు

- **ఇన్-మెమరీ స్టోర్.** పునఃప్రారంభం తర్వాత టాస్క్‌లు నిలిచి ఉండవు.
  [Python పరిష్కారం](../python/README.md) కొత్త ప్రాసెస్ నుంచి టాస్క్‌ను తిరిగి ప్రారంభించే
  స్థిరమైన SQLite స్టోర్‌ను చూపుతుంది.
- **కాలర్ గుర్తింపు ఒక స్థిరమైన స్ట్రింగ్.** stdioకు ఒక స్థానిక వినియోగదారే ఉంటారు, కాబట్టి
  సర్వర్ దీనిని ఉపయోగిస్తుంది: `local:stdio`. HTTPలో కాలర్‌ను ధృవీకరించబడిన ప్రిన్సిపల్ నుంచి
  గుర్తించండి. ఆ HTTP బైండింగ్ **ధృవీకరించబడలేదు**: ఈ నమూనా
  దానిని అమలు చేయదు, పరీక్షించదు కూడా.
- **రెండు ప్యాకేజీలను కలిపి అప్‌గ్రేడ్ చేయండి.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 ఖచ్చితంగా దీనిపై ఆధారపడి ఉంటుంది: `ModelContextProtocol` 2.4.1 (`[2.4.1]`), కాబట్టి
  రెండింటినీ ఒకే వెర్షన్‌కు నిర్దిష్టంగా సెట్ చేయండి. అప్‌గ్రేడ్ చేసే ముందు
  [విడుదల గమనికలను](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  చదవండి.
- **ముందుగా క్లయింట్‌లను అప్‌గ్రేడ్ చేయండి.** 2.4.1 నుంచి, Tasks ఫలితాల్లో ఎల్లప్పుడూ ఇది ఉంటుంది:
  `ttlMs`, మరియు అపరిమిత జీవితకాలాన్ని ఇలా పంపుతారు: `"ttlMs": null`. 2.4.0లోని Tasks క్లయింట్‌లు
  ఆ విలువను చదవలేవు: `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  ఈ సర్వర్ `DefaultTimeToLive` ను 15 నిమిషాలకు సెట్ చేస్తుంది, కాబట్టి ఒక సంఖ్యను పంపుతుంది.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->