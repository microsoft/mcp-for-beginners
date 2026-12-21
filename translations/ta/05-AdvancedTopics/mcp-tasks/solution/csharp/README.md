# C#-இல் Tasks# (.NET)

இந்தப் பாடம் இலக்காகக் கொண்டது [MCP விவரக்குறிப்பு 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

இந்த மாறுபாடு அதிகாரப்பூர்வமான
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
பேக்கேஜைப் பயன்படுத்துகிறது; extension-ஐ கையால் எழுதுவதற்குப் பதிலாக. முதலில் படிக்கவும்:
[பாடத்தின் மேலோட்டம்](../../README.md) முதலில். இந்த [Python தீர்வு](../python/README.md)
முழுமையான ஆய்வகம். இது ஒரு சிறிய எடுத்துக்காட்டு. இதில் விருப்பத்தேர்வு, task
கைப்பிடி, polling, ரத்துசெய்தல், மேலும் ஒவ்வொரு task-ஐயும் அதை உருவாக்கிய
அழைப்பாளருடன் எப்படிப் பிணைப்பது என்பன காட்டப்படுகின்றன.

## முன்நிபந்தனைகள்

| கருவி அல்லது பேக்கேஜ் | பதிப்பு |
| --- | --- |
| .NET SDK | 10.0.404 (இலக்கு `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks என்பது ஒரு extension; எனவே அது தனிப் பேக்கேஜில் வழங்கப்படுகிறது. முக்கிய
`ModelContextProtocol` பேக்கேஜில் அது சேர்க்கப்படவில்லை.

## கோப்புகள்

| கோப்பு | அதன் பணி |
| --- | --- |
| `TasksReport.csproj` | திட்டமும் அதன் பேக்கேஜ் பதிப்புக் கட்டுப்பாடுகளும். |
| `ReportTools.cs` | மெதுவான `generate_report` கருவி. அதற்கு Tasks பற்றித் தெரியாது. |
| `OwnedTaskStore.cs` | ஒரு `IMcpTaskStore` ஒவ்வொரு task-ஐயும் அதை உருவாக்கிய அழைப்பாளருடன் பிணைக்கும் wrapper. |
| `Program.cs` | stdio சேவையகம். `AddReportServer` கருவியைப் பதிவுசெய்து அழைக்கிறது `WithTasks(store)`. |
| `SelfTest.cs` | உண்மையான SDK-க்கு எதிராக இயக்கப்படும் ஐந்து ஏற்றுக்கொள்ளல் சோதனைகள், `--self-test`. |

## சுய-சோதனையை இயக்கவும்

இந்த அடைவில்:

```powershell
dotnet run -- --self-test
```

வெளியேறும் குறியீடு `0` ஒவ்வொரு சோதனையும் வெற்றிபெற்றால் மட்டுமே இவ்வாறு இருக்கும். இந்த வெளியீட்டை எதிர்பார்க்கலாம். Task ID-கள்
ஒவ்வொரு இயக்கத்திலும் வேறுபடும்.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

முதல் நான்கு சோதனைகள், நினைவகத்திலுள்ள stream-கள் வழியாக Alice மற்றும் Bob ஆகிய இரண்டு அழைப்பாளர்களை இணைக்கின்றன.
ஒவ்வொரு அழைப்பாளருக்கும் தனித்த சேவையக நிகழ்வு கிடைக்கும்; ஆனால் இருவரும் ஒரே task
சேமிப்பகத்தைப் பகிர்ந்துகொள்கிறார்கள்—ஒரே deployment-இன் இரண்டு உள்நுழைந்த பயனர்களைப் போல. கடைசி சோதனை இந்த
நிரலை child process-இல் stdio சேவையகமாகத் தொடங்குகிறது.

ஒவ்வொரு client-உம் பதிப்பை `McpClientOptions.ProtocolVersion` என `2026-07-28`நிலைப்படுத்துகிறது; ஆகவே
பழைய திருத்தத்தை மட்டுமே பேசும் சேவையகம் இயக்கத்தைத் தோல்வியடையச் செய்யும். அது பழைய பதிப்புக்குத்
திரும்பாது.

## சேவையகத்தை இயக்கவும்

இல்லாமல் `--self-test`இந்த நிரல் stdio MCP சேவையகமாக இருக்கும். ஒரு MCP host-ஐ
அதனுடன் இணைக்கவும்:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

பதிவுகள் stderr-க்கு அனுப்பப்படுகின்றன; ஏனெனில் stdout-இல் JSON-RPC செய்திகள் செல்கின்றன.

## இது எப்படிச் செயல்படுகிறது

சேவையகம் ஒருமுறை opt-in செய்கிறது:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` extension-ஐ அறிவிக்கிறது; `io.modelcontextprotocol/tasks` மேலும்
வழங்குகிறது `tasks/get`, `tasks/update`, மற்றும் `tasks/cancel`. இயல்பாகவே ஒவ்வொரு கருவியும்
task ஆக இயங்கலாம். கோரிக்கை opt-in செய்தால் மட்டுமே ஒரு அழைப்பு task ஆகிறது:

- `CallToolAsync` opt-in செய்யாது; ஆகவே முடிவு
  `resultType: "complete"`.
- `CallToolAsTaskAsync` கோரிக்கையில் extension-ஐச் சேர்க்கிறது. சேவையகம் திருப்பி அனுப்புவது
  ஒரு `CreateTaskResult` உடன் `resultType: "task"`, ஒரு task ID, மற்றும் polling
  இடைவெளி; பின்னர் கருவியைப் பின்னணியில் இயக்குகிறது.
- `GetTaskAsync(taskId)` திருப்பி அனுப்புவது `working` task அடையும் வரை
  `completed`, `failed`, அல்லது `cancelled`. அழைப்புகளுக்கு இடையில் `PollIntervalMs` காத்திருக்கவும்.
- `CancelTaskAsync(taskId)` task-ஐ நிறுத்த விரும்புகிறீர்கள் என்பதை மட்டுமே குறிப்பிடுகிறது. இறுதி நிலையைப் பார்க்க
  தொடர்ந்து polling செய்யவும். ஏற்கெனவே முடிந்த task அதன் நிலையை
  அப்படியே வைத்திருக்கும்.

## அழைப்பாளருடன் Tasks-ஐப் பிணைத்தல்

`InMemoryMcpTaskStore` ஒரு task-ஐ யார் உருவாக்கினார் என்பதைப் பதிவுசெய்வதில்லை. தனியாகப் பயன்படுத்தினால், task ID-ஐ அறிந்த எந்த
client-உம் அந்த task-ஐப் படிக்கவோ ரத்துசெய்யவோ முடியும். `OwnedTaskStore`
பகிரப்பட்ட சேமிப்பகத்தை ஒவ்வொரு அழைப்பாளருக்கும் ஒருமுறை wrapper-இல் சுற்றுகிறது:

- `CreateTaskAsync` அழைப்பாளரை உரிமையாளராகப் பதிவுசெய்கிறது.
- `GetTaskAsync` திருப்பி அனுப்புவது `null` மற்றொரு அழைப்பாளரின் task-க்கு. பின்னர் SDK
  பதிலளிக்கிறது `-32602 Unknown task`, விடுபட்ட ID-க்கான அதே பிழையுடன்; இதனால்
  மற்ற அழைப்பாளர்களின் task ID-களை யாரும் தேடிக் கண்டறிய முடியாது.
- `SetCancelledAsync` மற்றும் `ResolveInputRequestsAsync` அதே பிழையை எழுப்புகின்றன
  மற்றொரு அழைப்பாளரின் task-க்கு.

ரத்துசெய்ய மறுக்கும் செயல் **பிழையை எழுப்ப வேண்டும்**. SDK 2.4.1-இல், `tasks/cancel` கையாளி
புறக்கணிக்கிறது `bool` திருப்பி அனுப்பும் `SetCancelledAsync` என்பதை. பின்னர் அது
அந்த வேலை அதே சேவையக நிகழ்வில் இயங்கிக்கொண்டிருந்தால் அதை ரத்துசெய்கிறது; மேலும் எப்போதும்
ஏற்றுக்கொண்டதாகப் பதிலளிக்கிறது. சேமிப்பகம் `different caller denied` அழைப்பாளரைப் புறக்கணித்தாலோ
எழுப்புவதற்குப் பதிலாகத் திருப்பி அனுப்பினாலோ சோதனை தோல்வியடையும். `false` பிழையை எழுப்புவதற்குப் பதிலாகத் திருப்பி அனுப்பினால்.

## வரம்புகள்

- **நினைவகச் சேமிப்பகம்.** மறுதொடக்கத்துக்குப் பிறகும் Tasks நிலைத்திருக்காது. இந்த
  [Python தீர்வு](../python/README.md) புதிய செயல்முறையிலிருந்து ஒரு task-ஐத் தொடரக்கூடிய, நிலைத்த SQLite சேமிப்பகத்தைக்
  காட்டுகிறது.
- **அழைப்பாளரின் அடையாளம் ஒரு நிலையான சரம்.** stdio-வில் ஒரே உள்ளூர் பயனர் இருப்பதால்,
  சேவையகம் பயன்படுத்துகிறது `local:stdio`. HTTP-இல், அழைப்பாளரை
  அங்கீகரிக்கப்பட்ட principal-இலிருந்து பெறவும். இந்த HTTP பிணைப்பு **சரிபார்க்கப்படவில்லை**: இந்த எடுத்துக்காட்டு
  அதைச் செயல்படுத்தவோ சோதிக்கவோ இல்லை.
- **இரண்டு பேக்கேஜ்களையும் ஒன்றாக மேம்படுத்தவும்.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 துல்லியமாக இதையே சார்ந்துள்ளது `ModelContextProtocol` 2.4.1 (`[2.4.1]`), ஆகவே
  இரண்டையும் ஒரே பதிப்பில் நிலைப்படுத்தவும். மேம்படுத்துவதற்கு முன் படிக்கவும்:
  [வெளியீட்டுக் குறிப்புகள்](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  .
- **முதலில் client-களை மேம்படுத்தவும்.** 2.4.1 முதல், Tasks முடிவுகளில் எப்போதும்
  `ttlMs`அடங்கும்; வரம்பற்ற வாழ்நாள் `"ttlMs": null`என அனுப்பப்படும். Tasks client-கள்
  2.4.0-இல் உள்ளவை, அந்த வடிவத்தைப் படிக்க முடியாது `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  இந்தச் சேவையகம் அமைக்கிறது `DefaultTimeToLive` 15 நிமிடங்களாக; எனவே அது ஓர் எண்ணை அனுப்புகிறது.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->