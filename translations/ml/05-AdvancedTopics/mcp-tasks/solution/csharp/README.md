# C-യിലെ Tasks# (.NET)

ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ഈ വകഭേദം ഔദ്യോഗികമായ
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
പാക്കേജാണ് കൈകൊണ്ട് എക്സ്റ്റൻഷൻ എഴുതുന്നതിനുപകരം ഉപയോഗിക്കുന്നത്. ആദ്യം വായിക്കുക
[പാഠത്തിന്റെ അവലോകനം](../../README.md) ആദ്യം. ഈ [Python പരിഹാരം](../python/README.md)
മുഴുവൻ ലാബാണ്. ഇത് അതിന്റെ ചെറുപതിപ്പാണ്. ഇത് ഓപ്റ്റ്-ഇൻ, ടാസ്‌ക്
ഹാൻഡിൽ, പോളിംഗ്, റദ്ദാക്കൽ, ഓരോ ടാസ്‌കും അത് സൃഷ്ടിച്ച കോളറുമായി എങ്ങനെ ബന്ധിപ്പിക്കാമെന്നും
കാണിക്കുന്നു.

## മുൻവ്യവസ്ഥകൾ

| ടൂൾ അല്ലെങ്കിൽ പാക്കേജ് | പതിപ്പ് |
| --- | --- |
| .NET SDK | 10.0.404 (ലക്ഷ്യമാക്കുന്നത് `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks ഒരു എക്സ്റ്റൻഷനാണ്, അതിനാൽ ഇത് സ്വന്തം പാക്കേജിലാണ് ലഭ്യമാകുന്നത്. കോർ
`ModelContextProtocol` പാക്കേജിൽ ഇത് ഉൾപ്പെടുന്നില്ല.

## ഫയലുകൾ

| ഫയൽ | അതിന്റെ പ്രവർത്തനം |
| --- | --- |
| `TasksReport.csproj` | പ്രോജക്റ്റും അതിന്റെ പാക്കേജ് പിൻ ചെയ്ത പതിപ്പുകളും. |
| `ReportTools.cs` | മന്ദഗതിയിലുള്ള `generate_report` ടൂൾ. ഇതിന് Tasks-നെക്കുറിച്ച് അറിവില്ല. |
| `OwnedTaskStore.cs` | ഒരു `IMcpTaskStore` ഓരോ ടാസ്‌കും അത് സൃഷ്ടിച്ച കോളറുമായി ബന്ധിപ്പിക്കുന്ന റാപ്പർ. |
| `Program.cs` | stdio സെർവർ. `AddReportServer` ടൂൾ രജിസ്റ്റർ ചെയ്യുകയും വിളിക്കുകയും ചെയ്യുന്നു `WithTasks(store)`. |
| `SelfTest.cs` | യഥാർത്ഥ SDK-ക്കെതിരെയുള്ള അഞ്ച് അംഗീകാര പരിശോധനകൾ, പ്രവർത്തിപ്പിക്കുന്നത് `--self-test`. |

## സ്വയംപരിശോധന പ്രവർത്തിപ്പിക്കുക

ഈ ഡയറക്ടറിയിൽ:

```powershell
dotnet run -- --self-test
```

എക്സിറ്റ് കോഡ് `0` എല്ലാ പരിശോധനകളും വിജയിക്കുമ്പോൾ മാത്രമാണ്. ഈ ഔട്ട്പുട്ട് പ്രതീക്ഷിക്കുക. ടാസ്‌ക് ഐഡികൾ
ഓരോ റണ്ണിലും വ്യത്യസ്തമായിരിക്കും.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

ആദ്യത്തെ നാല് പരിശോധനകൾ Alice, Bob എന്നീ രണ്ട് കോളർമാരെ ഇൻ-മെമ്മറി
സ്ട്രീമുകളിലൂടെ ബന്ധിപ്പിക്കുന്നു. ഓരോ കോളർക്കും സ്വന്തമായ സെർവർ ഇൻസ്റ്റൻസ് ലഭിക്കും, എന്നാൽ ഇരുവരും
ഒരേ ടാസ്‌ക് സ്റ്റോർ പങ്കിടുന്നു—ഒരു ഡിപ്ലോയ്‌മെന്റിലെ രണ്ട് സൈൻ-ഇൻ ചെയ്ത ഉപയോക്താക്കളെപ്പോലെ. അവസാന പരിശോധന ഈ
പ്രോഗ്രാമിനെ ചൈൽഡ് പ്രോസസിൽ stdio സെർവറായി ആരംഭിക്കുന്നു.

ഓരോ ക്ലയന്റും പിൻ ചെയ്യുന്നത് `McpClientOptions.ProtocolVersion` ലേക്ക് `2026-07-28`ആണ്, അതിനാൽ
പഴയൊരു റിവിഷൻ മാത്രം സംസാരിക്കുന്ന സെർവർ റൺ പരാജയപ്പെടുത്തും. ഇത് പഴയ പതിപ്പിലേക്ക്
മടങ്ങില്ല.

## സെർവർ പ്രവർത്തിപ്പിക്കുക

ഇല്ലെങ്കിൽ `--self-test`പ്രോഗ്രാം ഒരു stdio MCP സെർവറാണ്. ഒരു MCP ഹോസ്റ്റിനെ
അതിലേക്ക് ബന്ധിപ്പിക്കുക:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

ലോഗുകൾ stderr-ലേക്കാണ് പോകുന്നത്, കാരണം stdout-ലൂടെയാണ് JSON-RPC സന്ദേശങ്ങൾ കൈമാറുന്നത്.

## ഇത് എങ്ങനെ പ്രവർത്തിക്കുന്നു

സെർവർ ഒരിക്കൽ ഓപ്റ്റ്-ഇൻ ചെയ്യുന്നു:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` പ്രഖ്യാപിക്കുന്നു `io.modelcontextprotocol/tasks` എക്സ്റ്റൻഷൻ, കൂടാതെ
സേവിക്കുന്നു `tasks/get`, `tasks/update`, ഒപ്പം `tasks/cancel`. ഡിഫോൾട്ടായി എല്ലാ ടൂളുകൾക്കും
ഒരു ടാസ്‌കായി പ്രവർത്തിക്കാനാകും. അഭ്യർത്ഥന ഓപ്റ്റ്-ഇൻ ചെയ്യുമ്പോൾ മാത്രമാണ് ഒരു കോൾ ടാസ്‌കാകുന്നത്:

- `CallToolAsync` ഓപ്റ്റ്-ഇൻ ചെയ്യുന്നില്ല, അതിനാൽ ഫലം നേരിട്ട് ലഭിക്കുന്നു
  `resultType: "complete"`.
- `CallToolAsTaskAsync` അഭ്യർത്ഥനയിൽ എക്സ്റ്റൻഷൻ ചേർക്കുന്നു. സെർവർ തിരികെ നൽകുന്നത്
  ഒരു `CreateTaskResult` ഉള്ള `resultType: "task"`, ഒരു ടാസ്‌ക് ID, കൂടാതെ ഒരു പോൾ
  ഇടവേളയും നൽകുന്നു; തുടർന്ന് ടൂൾ പശ്ചാത്തലത്തിൽ പ്രവർത്തിപ്പിക്കുന്നു.
- `GetTaskAsync(taskId)` തിരികെ നൽകുന്നു `working` ടാസ്‌ക് ഇതിൽ എത്തുന്നതുവരെ
  `completed`, `failed`, അല്ലെങ്കിൽ `cancelled`. കോളുകൾക്കിടയിൽ `PollIntervalMs` കാത്തിരിക്കുക.
- `CancelTaskAsync(taskId)` ടാസ്‌ക് നിർത്തണമെന്നാണ് നിങ്ങൾ ആഗ്രഹിക്കുന്നതെന്ന് മാത്രമാണ് സൂചിപ്പിക്കുന്നത്. തുടർന്നും
  പോളിംഗ് നടത്തി അന്തിമ നില കാണുക. ഇതിനകം പൂർത്തിയായ ഒരു ടാസ്‌കിന്റെ നില അതേപടി
  നിലനിൽക്കും.

## കോളറുമായി ടാസ്‌കുകൾ ബന്ധിപ്പിക്കുക

`InMemoryMcpTaskStore` ഒരു ടാസ്‌ക് സൃഷ്ടിച്ചത് ആരാണെന്ന് ട്രാക്ക് ചെയ്യുന്നില്ല. ഇത് മാത്രം ഉപയോഗിച്ചാൽ, ഏതൊരു
ടാസ്‌ക് ID അറിയുന്ന ക്ലയന്റിനും ആ ടാസ്‌ക് വായിക്കാനോ റദ്ദാക്കാനോ കഴിയും. `OwnedTaskStore`
ഓരോ കോളറിനും ഒരിക്കൽ പങ്കിട്ട സ്റ്റോറിനെ റാപ്പ് ചെയ്യുന്നു:

- `CreateTaskAsync` കോളറെ ഉടമയായി രേഖപ്പെടുത്തുന്നു.
- `GetTaskAsync` തിരികെ നൽകുന്നു `null` മറ്റൊരു കോളറുടെ ടാസ്‌കിനായി. തുടർന്ന് SDK
  മറുപടി നൽകുന്നു `-32602 Unknown task`, ID ഇല്ലാത്തപ്പോൾ ലഭിക്കുന്ന അതേ പിശക്; അതിനാൽ
  മറ്റ് കോളർമാരുടെ ടാസ്‌ക് ID-കൾ കണ്ടെത്താൻ ആർക്കും കഴിയില്ല.
- `SetCancelledAsync` കൂടാതെ `ResolveInputRequestsAsync` അതേ പിശക് ത്രോ ചെയ്യുന്നു
  മറ്റൊരു കോളറുടെ ടാസ്‌കിനായി.

റദ്ദാക്കൽ നിരസിക്കൽ നിർബന്ധമായും **ത്രോ ചെയ്യണം**. SDK 2.4.1-ൽ, `tasks/cancel` ഹാൻഡ്‌ലർ
അവഗണിക്കുന്നു `bool` തിരികെ നൽകുന്ന `SetCancelledAsync` അതിനെ. തുടർന്ന് അത്
ആ പ്രവർത്തനം അതേ സെർവർ ഇൻസ്റ്റൻസിലാണെങ്കിൽ പ്രവർത്തിച്ചുകൊണ്ടിരിക്കുന്ന ജോലി റദ്ദാക്കുകയും, എപ്പോഴും
സ്ഥിരീകരിക്കുകയും ചെയ്യുന്നു. ഈ `different caller denied` സ്റ്റോർ അവഗണിച്ചാൽ പരിശോധന പരാജയപ്പെടും
കോളറെ, അല്ലെങ്കിൽ ത്രോ ചെയ്യുന്നതിനുപകരം `false` തിരികെ നൽകിയാൽ.

## പരിമിതികൾ

- **ഇൻ-മെമ്മറി സ്റ്റോർ.** പുനരാരംഭിച്ചാലും Tasks നിലനിൽക്കില്ല. ഈ
  [Python പരിഹാരം](../python/README.md) ടാസ്‌ക് പുതിയൊരു പ്രോസസിൽ നിന്ന് പുനരാരംഭിക്കുന്ന, സ്ഥിരതയുള്ള SQLite സ്റ്റോർ
  കാണിക്കുന്നു.
- **കോളറുടെ ഐഡന്റിറ്റി ഒരു സ്ഥിരമായ സ്ട്രിങ്ങാണ്.** stdio-യ്ക്ക് ഒരു ലോക്കൽ ഉപയോക്താവേയുള്ളൂ, അതിനാൽ
  സെർവർ ഉപയോഗിക്കുന്നത് `local:stdio`ആണ്. HTTP-യിൽ, കോളറെ ഓതന്റിക്കേറ്റ് ചെയ്ത പ്രിൻസിപ്പലിൽ നിന്ന് കണ്ടെത്തുക. ആ HTTP ബന്ധിപ്പിക്കൽ
  ആണ് **സ്ഥിരീകരിക്കാത്തത്**: ഈ ഉദാഹരണം
  നടപ്പിലാക്കുകയോ പരിശോധിക്കുകയോ ചെയ്യുന്നില്ല.
- **രണ്ട് പാക്കേജുകളും ഒരുമിച്ച് അപ്‌ഗ്രേഡ് ചെയ്യുക.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 കൃത്യമായി ഇതിനെ ആശ്രയിക്കുന്നു `ModelContextProtocol` 2.4.1 (`[2.4.1]`), അതിനാൽ പിൻ ചെയ്യുക
  രണ്ടും ഒരേ പതിപ്പിലേക്ക്. അപ്‌ഗ്രേഡ് ചെയ്യുന്നതിനുമുമ്പ് വായിക്കുക
  [റിലീസ് കുറിപ്പുകൾ](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  .
- **ആദ്യം ക്ലയന്റുകൾ അപ്‌ഗ്രേഡ് ചെയ്യുക.** 2.4.1 മുതൽ, Tasks ഫലങ്ങളിൽ എല്ലായ്പ്പോഴും ഉൾപ്പെടുന്നത്
  `ttlMs`ആണ്, കൂടാതെ പരിധിയില്ലാത്ത കാലാവധി അയയ്ക്കുന്നത് `"ttlMs": null`ആയിട്ടാണ്. Tasks ക്ലയന്റുകൾ
  2.4.0-ലുള്ളവയ്ക്ക് അത് വായിക്കാനാവില്ല `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  ഈ സെർവർ സജ്ജമാക്കുന്നത് `DefaultTimeToLive` 15 മിനിറ്റായതിനാൽ, ഇത് ഒരു സംഖ്യയാണ് അയയ്ക്കുന്നത്.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->