# C ലെ ടാസ്‌കുകൾ# (.NET)

ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ഈ വകഭേദം ഔദ്യോഗിക
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
പാക്കേജ് ഉപയോഗിക്കുന്നു; എക്സ്റ്റൻഷൻ കൈകൊണ്ട് എഴുതുന്നതിനുപകരം. ആദ്യം വായിക്കുക
[പാഠത്തിന്റെ അവലോകനം](../../README.md) ആദ്യം. [Python പരിഹാരം](../python/README.md)
പൂർണ്ണ ലാബാണ്. ഇതിലുള്ളത് ചെറിയൊരു ഉദാഹരണമാണ്. ഇത് ഓപ്റ്റ്-ഇൻ, ടാസ്‌ക്
ഹാൻഡിൽ, പോളിംഗ്, റദ്ദാക്കൽ, ഓരോ ടാസ്‌കിനെയും അത് സൃഷ്ടിച്ച കോളറുമായി എങ്ങനെ ബന്ധിപ്പിക്കാം എന്നിവ കാണിക്കുന്നു
അത് സൃഷ്ടിച്ചു.

## മുൻവ്യവസ്ഥകൾ

| ഉപകരണം അല്ലെങ്കിൽ പാക്കേജ് | പതിപ്പ് |
| --- | --- |
| .NET SDK | 10.0.404 (ലക്ഷ്യം `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks ഒരു എക്സ്റ്റൻഷനാണ്, അതിനാൽ അത് സ്വന്തം പാക്കേജിലാണ് വിതരണം ചെയ്യുന്നത്. കോർ
`ModelContextProtocol` പാക്കേജിൽ ഇത് ഉൾപ്പെടുന്നില്ല.

## ഫയലുകൾ

| ഫയൽ | അതിന്റെ പ്രവർത്തനം |
| --- | --- |
| `TasksReport.csproj` | പ്രോജക്റ്റും അതിന്റെ പാക്കേജ് പതിപ്പുകളും. |
| `ReportTools.cs` | വേഗത കുറഞ്ഞ `generate_report` ടൂൾ. ഇതിന് ടാസ്‌കുകളെക്കുറിച്ച് അറിവില്ല. |
| `OwnedTaskStore.cs` | ഒരു `IMcpTaskStore` അത് സൃഷ്ടിച്ച കോളറുമായി ഓരോ ടാസ്‌കിനെയും ബന്ധിപ്പിക്കുന്ന റാപ്പർ. |
| `Program.cs` | stdio സെർവർ. `AddReportServer` ടൂൾ രജിസ്റ്റർ ചെയ്യുകയും വിളിക്കുകയും ചെയ്യുന്നു `WithTasks(store)`. |
| `SelfTest.cs` | യഥാർത്ഥ SDK-യ്‌ക്കെതിരായ അഞ്ച് അംഗീകാര പരിശോധനകൾ, പ്രവർത്തിപ്പിക്കുന്നത് `--self-test`. |

## സ്വയംപരിശോധന പ്രവർത്തിപ്പിക്കുക

ഈ ഡയറക്ടറിയിൽ:

```powershell
dotnet run -- --self-test
```

എക്സിറ്റ് കോഡ് `0` എല്ലാ പരിശോധനകളും വിജയിക്കുമ്പോൾ മാത്രം. ഈ ഔട്ട്പുട്ട് പ്രതീക്ഷിക്കുക. ടാസ്‌ക് ID-കൾ
ഓരോ റണ്ണിലും വ്യത്യസ്തമായിരിക്കും.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

ആദ്യത്തെ നാല് പരിശോധനകൾ ഇൻ-മെമ്മറി സ്ട്രീമുകളിലൂടെ ആലീസും ബോബും എന്ന രണ്ട് കോളറുകളെ ബന്ധിപ്പിക്കുന്നു.
ഓരോ കോളർക്കും സ്വന്തമായ സെർവർ ഇൻസ്റ്റൻസ് ലഭിക്കുന്നു, എന്നാൽ രണ്ടുപേരും ഒരേ ടാസ്‌ക് സ്റ്റോർ പങ്കിടുന്നു,
ഒരു ഡിപ്ലോയ്‌മെന്റിലെ രണ്ട് സൈൻ-ഇൻ ചെയ്ത ഉപയോക്താക്കളെപ്പോലെ. അവസാന പരിശോധന ഈ
പ്രോഗ്രാമിനെ ചൈൽഡ് പ്രോസസ്സിൽ stdio സെർവറായി ആരംഭിക്കുന്നു.

എല്ലാ ക്ലയന്റുകളും പിൻ ചെയ്യുന്നത് `McpClientOptions.ProtocolVersion` ലേക്ക് `2026-07-28`, അതിനാൽ ഒരു
പഴയ റിവിഷൻ മാത്രം പിന്തുണയ്ക്കുന്ന സെർവർ റൺ പരാജയപ്പെടുത്തും. ഇത് പഴയ പതിപ്പിലേക്ക്
മടങ്ങിപ്പോകില്ല.

## സെർവർ പ്രവർത്തിപ്പിക്കുക

ഇല്ലാതെ `--self-test`, പ്രോഗ്രാം ഒരു stdio MCP സെർവറാണ്. ഒരു MCP ഹോസ്റ്റിനെ
ഇതിലേക്ക് പോയിന്റ് ചെയ്യുക:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

stdout-ൽ JSON-RPC സന്ദേശങ്ങളുള്ളതിനാൽ ലോഗുകൾ stderr-ലേക്ക് പോകുന്നു.

## ഇത് എങ്ങനെ പ്രവർത്തിക്കുന്നു

സെർവർ ഒരിക്കൽ ഓപ്റ്റ്-ഇൻ ചെയ്യുന്നു:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` പരസ്യപ്പെടുത്തുന്നു `io.modelcontextprotocol/tasks` എക്സ്റ്റൻഷനും
സേവനം നൽകുന്നു `tasks/get`, `tasks/update`കൂടാതെ `tasks/cancel`. സ്ഥിരമായി എല്ലാ ടൂളുകൾക്കും
ടാസ്‌കായി പ്രവർത്തിക്കാം. അഭ്യർത്ഥന ഓപ്റ്റ്-ഇൻ ചെയ്യുമ്പോൾ മാത്രമാണ് ഒരു കോൾ ടാസ്‌കാകുന്നത്:

- `CallToolAsync` ഓപ്റ്റ്-ഇൻ ചെയ്യുന്നില്ല, അതിനാൽ ഫലം ഇൻലൈൻ ആയി തിരികെ ലഭിക്കുന്നു
  `resultType: "complete"`.
- `CallToolAsTaskAsync` അഭ്യർത്ഥനയിൽ എക്സ്റ്റൻഷൻ ചേർക്കുന്നു. സെർവർ തിരികെ നൽകുന്നത്
  ഒരു `CreateTaskResult` ഇതോടൊപ്പം `resultType: "task"`, ഒരു ടാസ്‌ക് ID, ഒരു പോൾ
  ഇടവേള; തുടർന്ന് ടൂൾ പശ്ചാത്തലത്തിൽ പ്രവർത്തിപ്പിക്കുന്നു.
- `GetTaskAsync(taskId)` തിരികെ നൽകുന്നു `working` ടാസ്‌ക് എത്തുന്നതുവരെ
  `completed`, `failed`, അല്ലെങ്കിൽ `cancelled`. കാത്തിരിക്കുക `PollIntervalMs` കോളുകൾക്കിടയിൽ.
- `CancelTaskAsync(taskId)` ടാസ്‌ക് നിർത്തണമെന്നാണ് മാത്രം സൂചിപ്പിക്കുന്നത്. തുടരുക
  അന്തിമ നില കാണാൻ പോളിംഗ് ചെയ്യുന്നത്. ഇതിനകം പൂർത്തിയായ ടാസ്‌ക് അതിന്റെ
  നില നിലനിർത്തും.

## ടാസ്‌കുകളെ കോളറുമായി ബന്ധിപ്പിക്കുക

`InMemoryMcpTaskStore` ഒരു ടാസ്‌ക് സൃഷ്ടിച്ചത് ആരാണെന്ന് ട്രാക്ക് ചെയ്യുന്നില്ല. ഒറ്റയ്ക്ക് ഉപയോഗിക്കുമ്പോൾ, ഏതൊരു
ടാസ്‌ക് ID അറിയുന്ന ക്ലയന്റിനും ആ ടാസ്‌ക് വായിക്കാനോ റദ്ദാക്കാനോ കഴിയും. `OwnedTaskStore`
ഓരോ കോളറിനും ഒരിക്കൽ പങ്കിട്ട സ്റ്റോറിനെ റാപ്പ് ചെയ്യുന്നു:

- `CreateTaskAsync` കോളറെ ഉടമയായി രേഖപ്പെടുത്തുന്നു.
- `GetTaskAsync` തിരികെ നൽകുന്നു `null` മറ്റൊരു കോളറുടെ ടാസ്‌കിനായി. SDK തുടർന്ന്
  മറുപടി നൽകുന്നു `-32602 Unknown task`, കാണാത്ത ID-ക്കുള്ള അതേ പിശക്; അതിനാൽ
  മറ്റുള്ള കോളറുകളുടെ ടാസ്‌ക് ID-കൾ ആരും പരിശോധിച്ചറിയാൻ കഴിയില്ല.
- `SetCancelledAsync` കൂടാതെ `ResolveInputRequestsAsync` അതേ പിശക് ഉയർത്തുന്നു
  മറ്റൊരു കോളറുടെ ടാസ്‌കിനായി.

റദ്ദാക്കൽ നിരസിക്കുമ്പോൾ നിർബന്ധമായും **ഉയർത്തണം**. SDK 2.4.1-ൽ, `tasks/cancel` ഹാൻഡ്‌ലർ
അവഗണിക്കുന്നു `bool` തിരികെ നൽകുന്ന `SetCancelledAsync` . തുടർന്ന് അത് റദ്ദാക്കുന്നത്
പ്രവർത്തിക്കുന്ന ജോലി അതേ സെർവർ ഇൻസ്റ്റൻസിലാണെങ്കിൽ, കൂടാതെ എല്ലായ്പ്പോഴും
അംഗീകരിക്കുന്നു. ഈ `different caller denied` സ്റ്റോർ അവഗണിച്ചാൽ പരിശോധന പരാജയപ്പെടും
കോളറെ അല്ലെങ്കിൽ തിരികെ നൽകുകയാണെങ്കിൽ `false` ഉയർത്തുന്നതിനുപകരം.

## പരിമിതികൾ

- **ഇൻ-മെമ്മറി സ്റ്റോർ.** പുനരാരംഭിച്ചാൽ ടാസ്‌കുകൾ നിലനിൽക്കില്ല. ഈ
  [Python പരിഹാരം](../python/README.md) സ്ഥിരമായ SQLite സ്റ്റോർ കാണിക്കുന്നു, അത്
  പുതിയ പ്രോസസ്സിൽ നിന്ന് ഒരു ടാസ്‌ക് പുനരാരംഭിക്കുന്നു.
- **കോളറുടെ ഐഡന്റിറ്റി ഒരു സ്ഥിരമായ സ്ട്രിംഗ് ആണ്.** stdio-യിൽ ഒരു പ്രാദേശിക ഉപയോക്താവ് മാത്രമുള്ളതിനാൽ,
  സെർവർ ഉപയോഗിക്കുന്നത് `local:stdio`. HTTP-യിൽ, കോളറെ
  പ്രാമാണീകരിച്ച പ്രിൻസിപ്പലിൽ നിന്ന് കണ്ടെത്തുക. ഈ HTTP ബന്ധിപ്പിക്കൽ **സ്ഥിരീകരിക്കാത്തതാണ്**: ഈ സാമ്പിളിൽ
  അത് നടപ്പിലാക്കുകയോ പരിശോധിക്കുകയോ ചെയ്യുന്നില്ല.
- **രണ്ട് പാക്കേജുകളും ഒരുമിച്ച് അപ്‌ഗ്രേഡ് ചെയ്യുക.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 കൃത്യമായി ആശ്രയിക്കുന്നത് `ModelContextProtocol` 2.4.1 (`[2.4.1]`), അതിനാൽ പിൻ ചെയ്യുക
  രണ്ടും ഒരേ പതിപ്പിലേക്ക്. വായിക്കുക
  [റിലീസ് കുറിപ്പുകൾ](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  അപ്‌ഗ്രേഡ് ചെയ്യുന്നതിന് മുമ്പ്.
- **ആദ്യം ക്ലയന്റുകളെ അപ്‌ഗ്രേഡ് ചെയ്യുക.** 2.4.1 മുതൽ, Tasks ഫലങ്ങളിൽ എല്ലായ്പ്പോഴും ഉൾപ്പെടുന്നത്
  `ttlMs`, കൂടാതെ പരിധിയില്ലാത്ത കാലാവധി അയയ്ക്കുന്നത് `"ttlMs": null`. Tasks ക്ലയന്റുകൾ
  2.4.0-ലെ ഇത് വായിക്കാനാവില്ല `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  ഈ സെർവർ സജ്ജീകരിക്കുന്നത് `DefaultTimeToLive` 15 മിനിറ്റായി, അതിനാൽ ഇത് ഒരു സംഖ്യ അയയ്ക്കുന്നു.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->