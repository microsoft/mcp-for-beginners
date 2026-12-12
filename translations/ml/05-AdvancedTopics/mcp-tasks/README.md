# Tasks വിപുലീകരണം: promise-ന് പകരം ഒരു task തിരികെ നൽകുക

ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ചില tool വിളികൾക്ക് ക്ലയന്റ് കാത്തിരിക്കേണ്ടതിനെക്കാൾ കൂടുതൽ സമയമെടുക്കും. Tasks
വിപുലീകരണം ഉപയോഗിച്ച്, ഒരു സെർവറിന് `tools/call` ഫലത്തിന് പകരം ഒരു task handle സഹിതം
മറുപടി നൽകാം. നിങ്ങളുടെ ക്ലയന്റ് ആ handle സംരക്ഷിച്ച് ബന്ധം വിച്ഛേദിക്കുകയും പിന്നീട് വീണ്ടും ചോദിക്കുകയും ചെയ്യുന്നു.
പുനരാരംഭിച്ച ശേഷവും വീണ്ടും ചോദിക്കാം.

ഒരു task-നെ ക്ലോക്ക്‌റൂം ടിക്കറ്റിനെപ്പോലെ കരുതുക. നിങ്ങൾ കോട്ട് കൈമാറി കാത്തുനിൽക്കുന്നതിന് പകരം
ഒരു ടിക്കറ്റ് വാങ്ങുന്നു. നിങ്ങൾക്ക് പോകാം, പിന്നീട് ആ ടിക്കറ്റുമായി മാത്രം തിരിച്ചെത്തി
നിങ്ങളുടെ കോട്ട് തയ്യാറായോ എന്ന് ചോദിക്കാം. എന്നാൽ ടിക്കറ്റ് കോട്ട് നിങ്ങളുടേതാണെന്ന് തെളിയിക്കുന്നില്ല,
അതുകൊണ്ട് ജീവനക്കാരൻ ഇപ്പോഴും നിങ്ങളുടെ തിരിച്ചറിയൽ പരിശോധിക്കുന്നു.

> [!IMPORTANT]
> Tasks ഒരു ഔദ്യോഗിക MCP **വിപുലീകരണമാണ്**, കോർ പ്രോട്ടോക്കോളിന്റെ ഭാഗമല്ല. ഈ
> [വിപുലീകരണങ്ങളുടെ അവലോകനം](https://modelcontextprotocol.io/extensions/overview)
> ഇതിനെ **ബീറ്റ**, കോർ ആകാനുള്ള വഴിയിലുള്ളതായി (2026-12-04-ന് പരിശോധിച്ചു; പേജ്
> ഘട്ടത്തിനുള്ള തീയതി നൽകുന്നില്ല). ക്ലയന്റുകളും സെർവറുകളും പരസ്പരം ചർച്ച ചെയ്ത് സമ്മതിച്ച ശേഷമേ ഇത് ഉപയോഗിക്കൂ.
> Python SDK 2.3.0-ൽ Tasks-ന്റെ അന്തർനിർമിത നടപ്പാക്കലില്ല.
> ഇതിൽ 2025-11-25-ലെ പഴയ പരീക്ഷണാത്മക task തരങ്ങൾ മാത്രമേയുള്ളൂ. ഈ ലാബ്
> SDK-യുടെ വിപുലീകരണ
> ഹുക്കുകൾ ഉപയോഗിച്ച് വിപുലീകരണത്തിന്റെ വയർ കരാർ നേരിട്ട് നടപ്പാക്കുന്നു: `Extension` കൂടാതെ `MethodBinding` സെർവറിൽ, `ClientExtension`
> കൂടാതെ `ResultClaim` ക്ലയന്റിൽ.

## പഠന ലക്ഷ്യങ്ങൾ

- ഓരോ അഭ്യർത്ഥനയ്ക്കും `io.modelcontextprotocol/tasks` ഉപയോഗിക്കാൻ അനുമതി നൽകുകയും,
  അനുമതി നൽകാത്ത ക്ലയന്റിനായി ഒരു സെർവറും Tasks ഉപയോഗിക്കില്ലെന്ന് കാണിക്കുകയും ചെയ്യുക.
- ഒരു tool-ൽ നിന്നുള്ള രണ്ട് ഫല രൂപങ്ങളും കൈകാര്യം ചെയ്യുക: ഉടനടി ലഭിക്കുന്ന `CallToolResult` ഫലവും
  ഒരു `CreateTaskResult` ഉം `resultType: "task"`.
- ഒരു task handle സംരക്ഷിച്ച്, ക്ലയന്റും സെർവറും പുനരാരംഭിച്ച ശേഷം അതേ
  handle ഉപയോഗിച്ച് `tasks/get`.
- പൂർത്തിയാകുന്നതുവരെ പോളിംഗ് നടത്തുക. `pollIntervalMs`സെർവർ നിർദേശിച്ച പോളിംഗ് ഇടവേള പാലിക്കുക, അല്ലെങ്കിൽ
  സെർവർ ഇടവേള നിർദേശിച്ചിട്ടില്ലെങ്കിൽ ജിറ്ററോടുകൂടിയ ബാക്ക്ഓഫ് ഉപയോഗിക്കുക.
- പ്രവർത്തനത്തിനിടയിലെ task-ന്റെ ഇൻപുട്ട് അഭ്യർത്ഥനയ്ക്ക് `tasks/update`.
- മറുപടി നൽകുക. അന്തിമ ഫലങ്ങളും പിശകുകളും വായിക്കുകയും `tasks/cancel` ഒരു അഭ്യർത്ഥനയായി
  കാണുകയും ചെയ്യുക; ഉറപ്പായി ലഭിക്കുമെന്ന് കരുതരുത്.
- മറ്റൊരു വിളിക്കുന്നയാൾക്ക് task handle നിഷേധിക്കുക.
- SEP-2133-ലെ പൊതുവായ വിപുലീകരണ ചർച്ചാ നിയമങ്ങൾ Tasks-ന് മാത്രമല്ല, ഏത്
  വിപുലീകരണത്തിനും പ്രയോഗിക്കുക.

## മുൻവ്യവസ്ഥകൾ

പൂർത്തിയാക്കുക [സ്റ്റേറ്റ്ലെസ് അഭ്യർത്ഥനകൾ](../../03-GettingStarted/17-stateless-core/README.md),
[ഒന്നിലധികം റൗണ്ട്-ട്രിപ്പ് അഭ്യർത്ഥനകൾ](../../03-GettingStarted/18-multi-round-trip/README.md),
കൂടാതെ [വിപുലമായ പ്രോട്ടോക്കോൾ സവിശേഷതകൾ](../mcp-protocol-features/README.md).
ഒന്നിലധികം റൗണ്ട്-ട്രിപ്പ് പാഠം വിശദീകരിക്കുന്നത് `inputRequests` കൂടാതെ `inputResponses`എന്നിവയാണ്; അവ
Tasks വീണ്ടും ഉപയോഗിക്കുന്നു.

| ഭാഷ | റൺടൈം | പിൻ ചെയ്ത SDK | നിർദ്ദേശങ്ങൾ |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python പരിഹാരം](solution/python/README.md) |

ക്ലൗഡ് വിഭവങ്ങളോ മോഡൽ ക്രെഡൻഷ്യലുകളോ ആവശ്യമില്ല. ഡെമോ
stdio ട്രാൻസ്പോർട്ട് ഉപയോഗിക്കുന്നു. രണ്ട് ഡെമോ ക്ലയന്റുകളോടെ, മെമ്മറിയിൽ, Streamable HTTP വഴിയും
ടെസ്റ്റുകൾ സെർവർ പ്രവർത്തിപ്പിക്കുന്നു. ഏകദേശം 60 മുതൽ 75 മിനിറ്റ് വരെ അനുവദിക്കുക.

## ഒരു task എപ്പോൾ ഉപയോഗിക്കണമെന്ന് അറിയുക

"ഇതിന് കുറച്ച് സമയമെടുക്കും" എന്ന സാഹചര്യവുമായി ബന്ധപ്പെട്ടതാണ് നിരവധി MCP സവിശേഷതകൾ. അവ വ്യത്യസ്ത
ചോദ്യങ്ങൾക്ക് ഉത്തരം നൽകുന്നു.

| രീതി | ഉത്തരം നൽകുന്ന ചോദ്യം | നിലനിൽക്കുന്ന കാലയളവ് |
| --- | --- | --- |
| പുരോഗതി അറിയിപ്പുകൾ | "ഈ അഭ്യർത്ഥനയുടെ പുരോഗതി എങ്ങനെയാണ്?" | അഭ്യർത്ഥനയുടെ പ്രതികരണ സ്ട്രീം തുറന്നിരിക്കുമ്പോൾ മാത്രം. കാണുക [വിപുലമായ പ്രോട്ടോക്കോൾ സവിശേഷതകൾ](../mcp-protocol-features/README.md#progress-and-cancellation). |
| സബ്സ്ക്രിപ്ഷനുകൾ | "കാറ്റലോഗിൽ മാറ്റമുണ്ടായാൽ എന്നെ അറിയിക്കുക." | ഒരു `subscriptions/listen` സ്ട്രീം തുറന്നിരിക്കുമ്പോൾ മാത്രം. കാണുക [സബ്സ്ക്രിപ്ഷനുകൾ](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | "ഞാൻ പിന്നീട് വീണ്ടും ചോദിക്കാം." | സെർവർ task-ന്റെ നില TTL അവസാനിക്കുന്നതുവരെ നിലനിർത്തും; അതിനാൽ ബന്ധം വിച്ഛേദിച്ചാലും നിലനിൽക്കും. |
| Idempotency കീ അല്ലെങ്കിൽ പ്രവർത്തന കീ | "ഇത് ഇതിനകം ചെയ്തിട്ടുണ്ടോ?" | നിങ്ങളുടെ ആപ്ലിക്കേഷൻ അത് സൂക്ഷിക്കുന്നിടത്തോളം. ഇത് ആപ്ലിക്കേഷൻ രൂപകൽപ്പനയിലെ തിരഞ്ഞെടുപ്പാണ്, MCP സവിശേഷതയല്ല. |

ഒരു idempotency കീ, വീണ്ടും ശ്രമിച്ച വിളി ഒരു പാർശ്വഫലം ആവർത്തിക്കുന്നത് തടയുന്നു. ഒരു tool മടക്കിനൽകുന്ന
ടെക്സ്റ്റ് രൂപത്തിലുള്ള ജോലി ID സാധാരണ ഫലത്തിലെ ഉള്ളടക്കം മാത്രമാണ്. രണ്ട്
സാഹചര്യങ്ങളിലും, ഒരു പൊതുവായ MCP ക്ലയന്റിന് ഫലം പോൾ ചെയ്ത് പരിശോധിക്കാനാവില്ല; സെർവറും
തിരികെ നൽകില്ല `resultType: "task"`. Tasks ഉപയോഗിക്കുമ്പോൾ, പ്രോട്ടോക്കോൾ തന്നെ
handle, പോളിംഗ് രീതി, ഇൻപുട്ട് കൈമാറ്റം, അന്തിമ നിലകൾ എന്നിവ നിർവചിക്കുന്നു; അതിനാൽ
വിപുലീകരണത്തെ പിന്തുണയ്ക്കുന്ന ഏത് ക്ലയന്റിനും task പിന്തുടരാനാകും.

## ഒരു വിപുലീകരണവുമായി ചർച്ച ചെയ്ത് സമ്മതിക്കുക

ഏത് വിപുലീകരണം ഉപയോഗിച്ചാലും അതേ നിയമങ്ങളാണ് ബാധകം. ഈ
[പതിപ്പ് നിയന്ത്രണ പേജ്](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
പറയുന്നത്:

- വിപുലീകരണ ഐഡന്റിഫയറുകൾ **നിർബന്ധമായും** പാലിക്കണം `_meta` കീ നാമകരണ നിയമങ്ങൾ; അതിൽ
  നിർബന്ധമായ പ്രിഫിക്സും ഉൾപ്പെടുന്നു. ഇങ്ങനെ ഒരു ഐഡന്റിഫയർ `tasks` തനിച്ച് സാധുവല്ല.
- ഒരു കക്ഷി വിപുലീകരണത്തെ പിന്തുണയ്ക്കുകയും മറ്റേ കക്ഷി പിന്തുണയ്ക്കാതിരിക്കുകയും ചെയ്താൽ, പിന്തുണയ്ക്കുന്ന
  കക്ഷി **നിർബന്ധമായും** കോർ പ്രോട്ടോക്കോൾ പെരുമാറ്റത്തിലേക്ക് മടങ്ങുകയോ, അല്ലെങ്കിൽ
  ഉചിതമായ പിശകോടെ അഭ്യർത്ഥന നിരസിക്കുകയോ വേണം.
- വിപുലീകരണങ്ങൾ **ചെയ്യണം** പ്രതീക്ഷിക്കുന്ന പകരം പെരുമാറ്റം രേഖപ്പെടുത്താൻ.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) കൂടുതൽ പറയുന്നത്
വിതരണക്കാരന്റെ പ്രിഫിക്സ് **ചെയ്യണം** പോലുള്ള വിപരീത ഡൊമെയ്ൻ നാമമായിരിക്കാൻ
`io.modelcontextprotocol` അല്ലെങ്കിൽ `com.example`. ഔദ്യോഗിക വിപുലീകരണങ്ങൾ
`io.modelcontextprotocol` പ്രിഫിക്സ് ഉപയോഗിക്കുന്നു.

2026-07-28-ൽ ഹാൻഡ്‌ഷേക്ക് ഇല്ല; അതിനാൽ ഓരോ അഭ്യർത്ഥനയിലും ചർച്ച നടക്കുന്നു.
ക്ലയന്റ് അഭ്യർത്ഥനയിലെ `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

ന് കീഴിൽ സെർവർ അതേ ഐഡന്റിഫയർ പരസ്യപ്പെടുത്തുന്നു `capabilities.extensions` ൽ
അതിന്റെ `server/discover` ഫലത്തിൽ. മൂല്യം `{}` എന്നത് "പിന്തുണയ്ക്കുന്നു, ക്രമീകരണങ്ങളൊന്നുമില്ല" എന്നാണ്.

ഈ ലാബ് അതിന്റെ പകരം പെരുമാറ്റം ഇങ്ങനെ രേഖപ്പെടുത്തുന്നു:

| ക്ലയന്റ് Tasks പ്രഖ്യാപിക്കാതെ വിളിക്കുന്നു... | സെർവർ... | കാരണം |
| --- | --- | --- |
| `generate_report` | റിപ്പോർട്ട് സമന്വയ രീതിയിൽ പ്രവർത്തിപ്പിച്ച് സാധാരണ പൂർത്തിയായ ഫലം മടക്കിനൽകുന്നു. | കോർ പെരുമാറ്റത്തിലേക്ക് മടങ്ങുന്നത് സാധ്യമായതിനാൽ സെർവർ സുഗമമായി കുറഞ്ഞ ശേഷിയിലേക്ക് മാറുന്നു. |
| `generate_report` ഉപയോഗിച്ച് `require_approval: true` | പിശക് മടക്കിനൽകുന്നു `-32021` ഉപയോഗിച്ച് `data.requiredCapabilities.extensions`. | പ്രവർത്തനത്തിനിടയിലെ അംഗീകാരത്തിന് ഒരു task ആവശ്യമാണ്; അതിനാൽ സെർവർ അഭ്യർത്ഥന നിരസിക്കണം. |
| `tasks/get`, `tasks/update`അല്ലെങ്കിൽ `tasks/cancel` | പിശക് മടക്കിനൽകുന്നു `-32021`. | വിപുലീകരണം പ്രഖ്യാപിക്കാത്ത ക്ലയന്റുകൾക്കായി Tasks സ്പെസിഫിക്കേഷൻ ഇത് നിർബന്ധമാക്കുന്നു. |

SDK പ്രിഫിക്സ് നിയമവും നടപ്പാക്കുന്നു. ഒരു `Extension` സബ്‌ക്ലാസ് നിർവചിച്ച്
പ്രിഫിക്സില്ലാത്ത ഐഡന്റിഫയർ നൽകിയാൽ `TypeError` Python വായിക്കുന്ന ഉടൻ
പിശക് ഉയരും.

## ഒരു task എങ്ങനെ പ്രവർത്തിക്കുന്നു

```mermaid
sequenceDiagram
    autonumber
    participant C1 as Client, first run
    participant S as Server
    participant DB as SQLite task store
    participant C2 as Client, after restart

    C1->>S: tools/call generate_report, _meta declares io.modelcontextprotocol/tasks
    S->>DB: Insert the task and its owner, then commit
    S-->>C1: resultType task, taskId, status working, pollIntervalMs 250
    C1->>C1: Save handle.json and exit
    C2->>S: tasks/get with taskId, Mcp-Name header set to taskId
    S->>DB: Load the task for this caller only
    S-->>C2: status input_required, inputRequests approval-1
    C2->>S: tasks/update with inputResponses approval-1
    S-->>C2: Empty acknowledgment
    C2->>S: tasks/get with taskId
    S-->>C2: status completed, result holds the CallToolResult
```

ഒരു task എല്ലായ്പ്പോഴും അഞ്ച് നിലകളിൽ ഒന്നിലായിരിക്കും.

| നില | അന്തിമമാണോ | എന്താണ് `tasks/get` ഉൾക്കൊള്ളുന്നത് |
| --- | --- | --- |
| `working` | ഇല്ല | `pollIntervalMs` സെർവർ ഒന്ന് നിർദേശിച്ചാൽ |
| `input_required` | ഇല്ല | `inputRequests`; പൂർത്തിയാകാത്ത എല്ലാ അഭ്യർത്ഥനകളും കൈവശം വയ്ക്കുന്നു |
| `completed` | അതെ | `result`; task ആരംഭിച്ച അഭ്യർത്ഥനയുടെ ഫലം, അതിൽ ഉണ്ടായാലും `isError: true` |
| `failed` | അതെ | `error`; task അവസാനിപ്പിച്ച JSON-RPC പിശക് |
| `cancelled` | അതെ | അധികമായി ഒന്നുമില്ല |

## ലാബ് പ്രവർത്തിപ്പിക്കുക

ക്രമീകരിക്കുക [Python പരിഹാരം](solution/python/README.md), തുടർന്ന് ഇതിൽ നിന്ന് ഇത് പ്രവർത്തിപ്പിക്കുക
`solution/python`:

```powershell
python -W error client.py
```

ക്ലയന്റ് stdio വഴി മൂന്ന് വ്യത്യസ്ത സെർവർ പ്രക്രിയകൾ ആരംഭിക്കുന്നു. മൂന്നും
ഒരേ SQLite ഫയൽ ഉപയോഗിക്കുന്നു. ഇതുപോലുള്ള ഔട്ട്പുട്ട് കാണാം:

```text
1. Call without opting in to Tasks
2. Call with Tasks, save the handle, and disconnect
3. New client and new server process resume from the saved handle
  input requested (approval-1): Publish the report on 'quarterly incidents'? -> approve
{
  "protocolVersion": "2026-07-28",
  "withoutExtension": {
    "resultType": "complete",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  },
  "approvalWithoutExtension": {
    "code": -32021,
    "message": "Client did not declare required extension 'io.modelcontextprotocol/tasks'"
  },
  "handle": {
    "resultType": "task",
    "status": "working"
  },
  "resumed": {
    "status": "completed",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  }
}
```

| ഔട്ട്പുട്ട് | ഇത് കാണിക്കുന്നത് |
| --- | --- |
| `protocolVersion` | ക്ലയന്റും സെർവറും 2026-07-28 ഉപയോഗിച്ചു. |
| `withoutExtension` | അനുമതി നൽകാതിരുന്നപ്പോൾ അതേ tool സാധാരണ ഫലം നൽകി. ഒരു task-ഉം സൃഷ്ടിച്ചില്ല. |
| `approvalWithoutExtension` | task ഇല്ലാതെ പൂർത്തിയാക്കാനാകാത്ത വിളി `-32021`. |
| `handle` | അനുമതി നൽകിയശേഷം, സെർവർ ഒരു task handle മടക്കിനൽകി. ക്ലയന്റ് അത് സംരക്ഷിച്ച് ബന്ധം വിച്ഛേദിച്ചു. |
| `input requested` | പുതിയ സെർവർ പ്രക്രിയയുമായി ആശയവിനിമയം നടത്തിയ പുതിയ ക്ലയന്റ്, സംരക്ഷിച്ച handle പോൾ ചെയ്ത് task-ന് അംഗീകാരം ആവശ്യമാണെന്ന് കണ്ടെത്തി. |
| `resumed` | അംഗീകാരം നൽകിയശേഷം, അതേ റിപ്പോർട്ട് ടെക്സ്റ്റോടെ task പൂർത്തിയായി. |

### വയർ ട്രേസ് വായിക്കുക

Streamable HTTP വഴിയുള്ള ഒരു പ്രവർത്തനത്തിന്റെ ട്രേസ് ഇവിടെ സംരക്ഷിച്ചിരിക്കുന്നു
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
ഇതിൽ എട്ട് കൈമാറ്റങ്ങൾ കാണാം: `server/discover`, `tools/call` തിരികെ നൽകുന്ന
task, നാല് `tasks/get` പോളുകൾ, ഒരു `tasks/update`, ഒടുവിൽ `tasks/get`.
ഓരോ അഭ്യർത്ഥനയിലും `io.modelcontextprotocol/protocolVersion: 2026-07-28`
ഉൾപ്പെടുന്നു `_meta`. Task ID-കൾക്ക് പകരം `<taskId>`ഉപയോഗിച്ചിരിക്കുന്നു. ഇതാ, പോൾ ചെയ്യുമ്പോൾ
task ഇൻപുട്ടിനായി കാത്തിരിക്കുന്നതായി കണ്ടെത്തുന്നത്:

```json
{
  "request": {
    "headers": {
      "mcp-protocol-version": "2026-07-28",
      "mcp-method": "tasks/get",
      "mcp-name": "<taskId>"
    },
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "method": "tasks/get",
      "params": {
        "taskId": "<taskId>",
        "_meta": {
          "io.modelcontextprotocol/protocolVersion": "2026-07-28",
          "io.modelcontextprotocol/clientInfo": { "name": "mcp", "version": "0.1.0" },
          "io.modelcontextprotocol/clientCapabilities": {
            "extensions": { "io.modelcontextprotocol/tasks": {} }
          }
        }
      }
    }
  },
  "response": {
    "status": 200,
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "result": {
        "resultType": "complete",
        "taskId": "<taskId>",
        "status": "input_required",
        "statusMessage": "Waiting for approval to publish.",
        "pollIntervalMs": 1000,
        "inputRequests": {
          "approval-1": {
            "method": "elicitation/create",
            "params": { "mode": "form", "message": "Publish the report on 'quarterly incidents'?" }
          }
        }
      }
    }
  }
}
```

ഈ ഭാഗത്ത് ചില ഫീൽഡുകൾ, ഉദാഹരണത്തിന് `createdAt`, `ttlMs`,
എലിസിറ്റേഷന്റെ `requestedSchema`ഉം സെർവറിന്റെ `_meta`ഉം, ഒഴിവാക്കിയിട്ടുണ്ട്. ശ്രദ്ധിക്കുക,
`tasks/get` ഫലം ഉപയോഗിക്കുന്നത് `resultType: "complete"`ആണ്. ഇതിൽ നിന്ന് മാത്രം `CreateTaskResult`
ഉപയോഗിക്കുന്ന `tools/call` ഉപയോഗിക്കുന്നു `"task"`.

കമ്മിറ്റ് ചെയ്ത ട്രേസ് പരിശോധിക്കാൻ, ഇത് പ്രവർത്തിപ്പിക്കുക `python -W error wire_trace.py --check`
ൽ നിന്ന് `solution/python`.

## നിയമങ്ങൾ അറിയുക

ഈ നിയമങ്ങൾ
[Tasks സ്പെസിഫിക്കേഷനിൽ നിന്നുള്ളവയാണ്](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
പട്ടിക മറ്റൊന്നുപറയുന്നില്ലെങ്കിൽ. കീവേഡുകൾ സ്പെസിഫിക്കേഷനിലെ അതേപടി ഉപയോഗിച്ചിരിക്കുന്നു.

| നിയമം | കീവേഡ് | ലാബിൽ കാണുന്ന സ്ഥലം | ഉറവിടം |
| --- | --- | --- | --- |
| ഒരു സെർവർ തിരികെ നൽകുന്നു `CreateTaskResult` ആ അഭ്യർത്ഥനയിൽ വിപുലീകരണം ഉൾപ്പെടുത്താത്ത ക്ലയന്റിന് | **നൽകാൻ പാടില്ല** | `intercept_tool_call` ആദ്യം അഭ്യർത്ഥനയിൽ പ്രഖ്യാപിച്ച വിപുലീകരണങ്ങൾ പരിശോധിക്കുന്നു. | [ശേഷി ചർച്ച][spec-negotiation] |
| ഒരു സെർവർ തിരികെ നൽകുന്നു `CreateTaskResult` ഓരോ അഭ്യർത്ഥനയിലും സ്വന്തം വിവേചനാധികാരപ്രകാരം | **നൽകാം** | `word_count` എപ്പോഴും ഉടൻ മറുപടി നൽകുന്നു. `generate_report` ഒരു task തിരികെ നൽകുന്നു. | [ശേഷി ചർച്ച][spec-negotiation] |
| വിപുലീകരണം പ്രഖ്യാപിക്കുന്ന ക്ലയന്റ് രണ്ടിലേതും കൈകാര്യം ചെയ്യാൻ തയ്യാറായിരിക്കണം: `CallToolResult` അല്ലെങ്കിൽ `CreateTaskResult` | **നിർബന്ധമായും** | `TasksClientExtension` അവകാശപ്പെടുന്നു `resultType: "task"`. | [ശേഷി ചർച്ച][spec-negotiation] |
| പ്രഖ്യാപിക്കാത്ത ക്ലയന്റിന് task ഇല്ലാതെ സേവനം നൽകാനാകാത്ത സെർവർ തിരികെ നൽകുന്നു `-32021` കൂടാതെ വിപുലീകരണത്തിന്റെ പേര് വ്യക്തമാക്കുന്നു | **നിർബന്ധമായും** | `require_approval` അനുമതിയില്ലാതെ | [ശേഷി ചർച്ച][spec-negotiation] |
| `resultType` ആണ് `"task"` ൽ `CreateTaskResult` മറ്റ് ഫലങ്ങളിലൊന്നിലും ഒരിക്കലുമല്ല | **നിർബന്ധമായും**, **ഒരിക്കലും പാടില്ല** | Handle-കൾ ഉപയോഗിക്കുന്നത് `"task"`. `tasks/*` ഫലങ്ങൾ ഉപയോഗിക്കുന്നത് `"complete"`. | [പോളിമോർഫിക് ഫലങ്ങൾ][spec-polymorphic] |
| ഒരു സെർവർ തിരികെ നൽകുന്നു `CreateTaskResult` task സ്ഥിരമായി സൃഷ്ടിച്ചതിനു ശേഷം മാത്രം | **ഒരിക്കലും പാടില്ല** | handle തിരികെ നൽകുന്നതിന് മുമ്പ് SQLite ചേർക്കൽ കമ്മിറ്റ് ചെയ്യുന്നു. | [Task സൃഷ്ടിക്കൽ][spec-creation] |
| ക്ലയന്റുകൾ പാലിക്കുന്നു `pollIntervalMs`ഒരു task നടക്കുന്നതിനിടെ മാറാവുന്ന ഇടവേള | **ചെയ്യണം**, **ചെയ്യാം** | `TaskClient.wait` ഏറ്റവും പുതിയ ഇടവേള ഉപയോഗിക്കുന്നു: പ്രവർത്തിക്കുമ്പോൾ 250 ms, ഇൻപുട്ടിനായി കാത്തിരിക്കുമ്പോൾ 1000 ms. | [Task പോളിംഗ്][spec-polling] |
| പുനരാരംഭിച്ചശേഷം പോളിംഗ് തുടരാനായി ക്ലയന്റുകൾ task ID-കൾ സ്ഥിരമായി സൂക്ഷിക്കുന്നു | **ചെയ്യണം** | `save_handle` കൂടാതെ `load_handle` | [Task പോളിംഗ്][spec-polling] |
| ഇതിനായി `input_required`, `inputRequests` പൂർത്തിയാകാത്ത എല്ലാ അഭ്യർത്ഥനകളും ഉൾക്കൊള്ളുന്നു | **നിർബന്ധമായും** | `tasks/get` തിരികെ നൽകുന്നു `approval-1` അതിന് മറുപടി ലഭിക്കുന്നതുവരെ. | [Task പോളിംഗ്][spec-polling] |
| ക്ലയന്റുകൾ ഓരോ `inputRequests` എൻട്രിയെയും അതിന് തുല്യമായ ഒറ്റയ്ക്കുള്ള അഭ്യർത്ഥനപോലെ കൈകാര്യം ചെയ്യുന്നു | **നിർബന്ധമായും** | സ്ഥിരസ്ഥിതി മറുപടി നയം, `decline_all`ആണ്; ഒരു വ്യക്തി പരിശോധിക്കാത്തതൊന്നും ഇത് നിരസിക്കുന്നു. | [Task അപ്‌ഡേറ്റ് അഭ്യർത്ഥനകൾ][spec-update] |
| ഓരോ `inputRequests` കീയും task-ന്റെ ജീവിതകാലയളവിൽ തനതായിരിക്കും | **നിർബന്ധമായും** | `approval-1` ഒരിക്കൽ മാത്രം നൽകുന്നു. ക്ലയന്റ് ഓരോ കീയ്ക്കും ഒരിക്കൽ മാത്രം മറുപടി നൽകുന്നു. | [Task അപ്‌ഡേറ്റ് അഭ്യർത്ഥനകൾ][spec-update] |
| ഒരു സെർവർ അംഗീകരിക്കുന്നു `tasks/update` ശൂന്യമായ ഫലം നൽകി, നിലവിലുള്ളതല്ലാത്ത കീകൾ അവഗണിക്കുന്നു | **നിർബന്ധമായും ചെയ്യണം**, **ചെയ്യുന്നതാണ് ഉചിതം** | അജ്ഞാതവും ആവർത്തിച്ചുള്ളതുമായ കീകൾ അംഗീകരിക്കപ്പെടും, പക്ഷേ അവയ്ക്കു ഫലമുണ്ടാകില്ല. | [ടാസ്‌ക് അപ്‌ഡേറ്റ് അഭ്യർത്ഥനകൾ][spec-update] |
| റദ്ദാക്കലിന് `tasks/cancel`ഒരിക്കലുമല്ല `notifications/cancelled` | **ചെയ്യാൻ പാടില്ല** | `TaskClient.cancel` | [ടാസ്‌ക് റദ്ദാക്കൽ][spec-cancel] |
| റദ്ദാക്കൽ അംഗീകരിച്ചശേഷവും നില തുടരാം `working` കൂടാതെ മറ്റൊരു നിലയിൽ അവസാനിക്കാം `cancelled` | **ചെയ്യാം** | പ്രവർത്തിച്ചുകൊണ്ടിരിക്കുന്ന ടാസ്‌ക് അതിന്റെ അടുത്ത ഘട്ടത്തിൽ നിർത്തും. പൂർത്തിയായ ടാസ്‌ക് അതേ നിലയിൽ തുടരും `completed`. | [ടാസ്‌ക് റദ്ദാക്കൽ][spec-cancel] |
| `failed` ടൂൾ ഫലത്തിന് ഒരിക്കലും ഉപയോഗിക്കില്ല `isError: true`പരാജയപ്പെട്ട ടാസ്‌കിൽ ഉൾപ്പെടുന്നു `error`കൂടാതെ ഉൾപ്പെടുത്തുന്നതാണ് ഉചിതം `statusMessage` | **ചെയ്യാൻ പാടില്ല**, **ചെയ്യണം**, **ചെയ്യുന്നതാണ് ഉചിതം** | നിരസിച്ച അനുമതി `completed` സഹിതമാണ് `isError`റെൻഡറർ തകരാർ `failed` സഹിതമാണ് `-32603`. | [ടാസ്‌ക് നിർവഹണ പിശകുകൾ][spec-exec-errors] |
| Streamable HTTP-യിൽ, ക്ലയന്റ് സജ്ജീകരിക്കുന്നു `Mcp-Name` ആയി `params.taskId` വേണ്ടി `tasks/get`, `tasks/update`എന്നിവയ്ക്കായി, കൂടാതെ `tasks/cancel` | **ചെയ്യണം** | അഭ്യർത്ഥന മോഡലുകൾ സജ്ജീകരിക്കുന്നു `name_param = "taskId"`അതിനാൽ SDK ഹെഡർ പൂരിപ്പിക്കുന്നു. | [റൂട്ടിംഗ് ഹെഡറുകൾ][spec-routing] |
| അസാധുവായതോ അറിയപ്പെടാത്തതോ ആയ `taskId` തിരികെ നൽകുന്നു `-32602` | **ചെയ്യണം** വേണ്ടി `tasks/get`, **ചെയ്യുന്നതാണ് ഉചിതം** അപ്‌ഡേറ്റിനും റദ്ദാക്കലിനും | മൂന്ന് രീതികളും തിരികെ നൽകുന്നത് `-32602` "Failed to retrieve task: Task not found". | [പ്രോട്ടോക്കോൾ പിശകുകൾ][spec-protocol-errors] |
| പ്രഖ്യാപനം നടത്താത്ത ഒരു ക്ലയന്റ് അയയ്ക്കുന്ന `tasks/get`, `tasks/update`അല്ലെങ്കിൽ `tasks/cancel` ലഭിക്കുന്നു `-32021` | **ചെയ്യണം** | `_load` SDK-യുടെ `require_client_extension`. | [പ്രോട്ടോക്കോൾ പിശകുകൾ][spec-protocol-errors] |
| മൂന്നാം കക്ഷിക്ക് ഊഹിക്കാനാകാത്തത്ര എൻട്രോപ്പി ടാസ്‌ക് ഐഡികൾക്കുണ്ട് | **ചെയ്യണം** | `secrets.token_urlsafe(32)` | [സുരക്ഷാ പരിഗണനകൾ][spec-security] |
| ഓരോ ടാസ്‌ക് അഭ്യർത്ഥനയും സെർവർ പ്രാമാണീകരിക്കുകയും അംഗീകരിക്കുകയും ചെയ്യുന്നു | **ചെയ്യണം** | ഓരോ ടാസ്‌കും അതിന്റെ ഉടമയോടൊപ്പം സംഭരിക്കുകയും ആ ഉടമയ്ക്കായി മാത്രം ലോഡ് ചെയ്യുകയും ചെയ്യുന്നു. | [സുരക്ഷാ പരിഗണനകൾ][spec-security] |
| TTL കഴിഞ്ഞാൽ, സെർവറിന് ഒരു ടാസ്‌കിനെ അടയാളപ്പെടുത്താം `failed` അതിനെ ഇല്ലാതാക്കാം | **ചെയ്യാം** | കാലാവധി കഴിഞ്ഞ ടാസ്‌ക് ലാബ് ഇല്ലാതാക്കി തിരികെ നൽകുന്നത് `-32602` "Task has expired". | [ടാസ്‌ക് പോളിംഗ്][spec-polling] |
| HTTP-യിൽ, പൊരുത്തപ്പെടാത്ത ഒരു `Mcp-Name` ഹെഡർ ബോഡിയുമായി പൊരുത്തപ്പെടുന്നില്ലെങ്കിൽ HTTP 400 സഹിതം സെർവർ നിരസിക്കുന്നു, കൂടാതെ `-32020` | **ചെയ്യണം** (കോർ) | `check_routing_header` | [Streamable HTTP സെർവർ പരിശോധന](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### ഈ ലാബിലെ പ്രയോഗം

ഈ തിരഞ്ഞെടുപ്പുകൾ സ്പെസിഫിക്കേഷന്റെ ആവശ്യകതകളല്ല. ഇവ എൻജിനീയറിങ് രീതികളാണ്; അവ
ലാബിനെ കൂടുതൽ സുരക്ഷിതമാക്കുകയോ പിന്തുടരാൻ എളുപ്പമാക്കുകയോ ചെയ്യുന്നു.

- **മറ്റൊരു വിളിപ്പിക്കുന്നയാളുടെ ടാസ്‌കിനും ഒരേ പിശക്.** ഒരു
  ഓരോ ടാസ്‌ക് അഭ്യർത്ഥനയിലും അംഗീകാര പരിശോധന ആവശ്യമാണ്, എന്നാൽ തെറ്റായ
  വിളിപ്പിക്കുന്നയാൾക്കുള്ള പിശക് നിർവചിക്കുന്നില്ല. ലാബ് തിരികെ നൽകുന്നത് `-32602` ടാസ്‌ക് ഇല്ലാത്തപ്പോഴുള്ള അതേ "Task not found" പിശകാണ്
  അതിനാൽ, മറ്റൊരാളുടെ ടാസ്‌ക്
  നിലവിലുണ്ടോ എന്ന് വിളിപ്പിക്കുന്നയാൾക്ക് അറിയാനാകില്ല.
- **ജിറ്ററോടുകൂടിയ ബാക്ക്ഓഫ്.** സെർവർ ഇടവേള നിർദ്ദേശിക്കുമ്പോൾ, ക്ലയന്റ്
  ആ സമയത്തേക്ക് കാത്തിരിക്കുന്നു; കൂടാതെ 10% വരെ ക്രമരഹിതമായ ജിറ്ററും ചേർക്കുന്നു, ഇത് നിരവധി
  ക്ലയന്റുകളുടെ അഭ്യർത്ഥനകൾ ഇടവിട്ട് വരാൻ സഹായിക്കുന്നു. നിർദ്ദേശമില്ലെങ്കിൽ, കാത്തിരിപ്പ് 1 സെക്കൻഡിൽ നിന്ന് പരമാവധി 30
  സെക്കൻഡായി ക്രമേണ വർധിപ്പിക്കുന്നു.
- **`Mcp-Name` എന്നതിനുള്ള പരിശോധന `tasks/*`.** കോർ ഹെഡർ പട്ടികയിൽ
  `Mcp-Name` മാത്രമാണ് ഉൾപ്പെടുത്തിയിരിക്കുന്നത് `tools/call`, `resources/read`വേണ്ടി `prompts/get`വേണ്ടി
  SDK ആ രീതികൾ മാത്രമേ പരിശോധിക്കുന്നുള്ളൂ. Tasks സ്പെസിഫിക്കേഷൻ ക്ലയന്റുകൾക്ക്
  അയയ്ക്കാൻ `Mcp-Name` റൂട്ടിംഗിനായി നിർദ്ദേശിക്കുന്നതിനാൽ, ലാബ് കോർ സെർവർ പരിശോധനാ
  നിയമം `tasks/*` ഇവിടെയും പ്രയോഗിക്കുന്നു; അതുവഴി റൂട്ടറും സെർവറും
  ഒരു അഭ്യർത്ഥന ഏത് ടാസ്‌കിനുള്ളതാണെന്നതിൽ ഒരിക്കലും വിയോജിക്കില്ല.
- **മന്ദഗതിയിലുള്ള ഒരു വർക്കർ.** സിമുലേറ്റ് ചെയ്ത റിപ്പോർട്ട് ലോഡ് ചെയ്യുന്ന ഓരോ തവണയും ക്ലോക്കിനെ അടിസ്ഥാനമാക്കി ഒരു ഘട്ടം മുന്നേറുന്നു. ഇത് പരിശോധനകളെ നിർണിതമാക്കുന്നു.
  യഥാർഥ സെർവർ പശ്ചാത്തലത്തിലോ ക്യൂവിലോ ജോലി നടത്തുന്നു.
  SQLite സംഭരണം
- **ഒരു ടാസ്‌ക് റീസ്റ്റാർട്ടിന് ശേഷവും നിലനിൽക്കുമെന്ന് തെളിയിക്കാൻ SQLite മതിയാകും..** റീസ്റ്റാർട്ടിന് ശേഷവും നിലനിൽക്കുമെന്ന് തെളിയിക്കാൻ SQLite മതിയാകും.
  നിരവധി സെർവർ ഇൻസ്റ്റൻസുകളുള്ള വിന്യാസത്തിന് പങ്കിട്ട സംഭരണം ആവശ്യമാണ്,
  അല്ലെങ്കിൽ `Mcp-Name` ടാസ്‌ക് കൈവശമുള്ള ഇൻസ്റ്റൻസിലേക്കുള്ള റൂട്ടിംഗ് ആവശ്യമാണ്.
- **stdio-യിലെ ഒരു പ്രാദേശിക പ്രിൻസിപ്പൽ.** stdio-യിൽ പ്രാമാണീകരണമില്ല, അതിനാൽ ഓരോ
  stdio ടാസ്‌കും പ്രാദേശിക ഉപയോക്താവിന്റേതാണ്. HTTP-യിൽ, ടാസ്‌കുകൾ
  പ്രാമാണീകരിച്ച വിളിപ്പിക്കുന്നയാളുടേതാണ്.
- **സ്ഥിരമായ ഡെമോ ടോക്കണുകൾ.** HTTP പരിശോധനകൾ സ്വീകരിക്കുന്നത് `alice-token` കൂടാതെ
  `bob-token`ആണ്. യഥാർഥ സെർവർ, അംഗീകാര സെർവർ
  നൽകുന്ന ടോക്കണുകൾ സാധൂകരിക്കുന്നു.

> [!WARNING]
> വിളിപ്പിക്കുന്നയാൾക്ക് ടാസ്‌ക് കാണാൻ അനുമതിയുണ്ടെന്നതിന് ടാസ്‌ക് ഐഡി തെളിവല്ല. സെർവറിന് സ്വന്തം സംഭരിച്ച നിലയിലേക്കുള്ള ബെയറർ ടോക്കണുകളായി ടാസ്‌ക് ഐഡികളെ കണക്കാക്കാൻ സ്പെസിഫിക്കേഷൻ
> അനുവദിക്കുന്നുണ്ടെങ്കിലും, ഓരോ ടാസ്‌ക് അഭ്യർത്ഥനയിലും പ്രാമാണീകരണവും അംഗീകാര പരിശോധനയും
> ഇപ്പോഴും ആവശ്യമാണ്. ഓരോ ടാസ്‌കും അത് സൃഷ്ടിച്ച വിളിപ്പിക്കുന്നയാളുമായി ബന്ധിപ്പിക്കുക.
> നിർബന്ധമാണ്.

## സെർവറിനെ മനസ്സിലാക്കുക

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) ഒരു വിപുലീകരണ ക്ലാസ് നിർവചിക്കുന്നു.
`intercept_tool_call` SDK-യുടെ സാധാരണ ടൂൾ കൈകാര്യം ചെയ്യലിന് മുമ്പ് പ്രവർത്തിക്കുന്നു; അതിനാൽ ഇതിന്
ഫലത്തിന്റെ രൂപം തിരഞ്ഞെടുക്കാനാകും:

```python
if not client_declared_tasks(ctx):
    if arguments.require_approval:
        # Mid-flight approval needs a task, so reject with -32021.
        require_client_extension(ctx, TASKS_EXTENSION)
    # Graceful degradation: run synchronously and return a core result.
    return await call_next(ctx)
record = self._create(principal_of(ctx), arguments)
return {"resultType": "task", **self._task_view(record)}
```

`methods()` രജിസ്റ്റർ ചെയ്യുന്നു `tasks/get`, `tasks/update`കൂടാതെ `tasks/cancel` ആയി
`MethodBinding` പ്രോട്ടോക്കോൾ പതിപ്പിൽ മാത്രം SDK നൽകുന്ന ഒബ്ജക്റ്റുകളായി
2026-07-28. ഓരോ ടാസ്‌ക് രീതിയും ഒരേ ക്രമത്തിൽ ടാസ്‌ക് ലോഡ് ചെയ്യുന്നു:

1. എന്ന് പരിശോധിക്കുക `Mcp-Name` പൊരുത്തപ്പെടുന്നുണ്ടോ `params.taskId` HTTP-യിൽ.
2. ഈ അഭ്യർത്ഥന വിപുലീകരണം പ്രഖ്യാപിച്ചിട്ടുണ്ടെന്ന് പരിശോധിക്കുക.
3. ഉടമയായ വിളിപ്പിക്കുന്നയാൾക്കായി മാത്രം ടാസ്‌ക് ലോഡ് ചെയ്യുക.
4. TTL കഴിഞ്ഞിട്ടുണ്ടെങ്കിൽ ടാസ്‌ക് ഇല്ലാതാക്കി പിശക് തിരികെ നൽകുക.
5. സിമുലേറ്റ് ചെയ്ത ജോലി നിലവിലെ സമയത്തേക്ക് മുന്നോട്ടുകൊണ്ടുപോകുക.

`tasks/cancel` ഉദ്ദേശ്യം മാത്രം രേഖപ്പെടുത്തുന്നു. പ്രവർത്തിച്ചുകൊണ്ടിരിക്കുന്ന ടാസ്‌ക് അതിന്റെ അടുത്ത
ഘട്ടത്തിന്റെ അതിർത്തിയിൽ നിർത്തുന്നു. ഇൻപുട്ടിനായി കാത്തിരിക്കുന്ന ടാസ്‌കിന് പുരോഗമിക്കുന്ന ജോലിയില്ല; അതിനാൽ അത്
ഉടൻ റദ്ദാക്കപ്പെടുന്നു. ഇതിനകം അവസാനിച്ച ടാസ്‌ക് അതിന്റെ അന്തിമ നിലയിൽ തുടരുന്നു.

ലാബ് നടപ്പിലാക്കുന്നില്ല `tasks/result` അല്ലെങ്കിൽ `tasks/list`അവ
പഴയ പരീക്ഷണാത്മക Tasks API-യുടേതാണ്; ഈ വിപുലീകരണത്തിൽ അവ നിലവിലില്ല.

## ക്ലയന്റിനെ മനസ്സിലാക്കുക

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) ഒരു ടാസ്‌ക് ഉപയോഗിക്കാനുള്ള രണ്ട് വഴികൾ നൽകുന്നു.

- **സുതാര്യമായത്.** `TasksClientExtension` വിപുലീകരണം പ്രഖ്യാപിക്കുകയും അവകാശപ്പെടുകയും ചെയ്യുന്നു
  ഫലങ്ങൾ `resultType: "task"`. `Client.call_tool` തുടർന്ന് നിങ്ങൾക്കുവേണ്ടി ടാസ്‌ക് പോൾ ചെയ്യുകയും അന്തിമ
  ഫലം തിരികെ നൽകുകയും ചെയ്യുന്നു `CallToolResult`അതിനാൽ നിങ്ങളുടെ കോഡ് അതേപോലെ കാണപ്പെടുന്നു
  ടാസ്‌ക് ഉപയോഗിക്കാത്ത ഒരു വിളിയെപ്പോലെ.
- **വ്യക്തമായത്.** `session.call_tool(..., allow_claimed=True)` അസംസ്കൃതമായ
  ഹാൻഡിൽ തിരികെ നൽകുന്നു. അത് സംരക്ഷിച്ചുവെക്കുക; പിന്നീട് അത് കൈമാറുക `TaskClient.wait`ഇതിന്; ഇത് പോൾ ചെയ്യുകയും മറുപടി നൽകുകയും ചെയ്യുന്നു
  ഓരോ ഇൻപുട്ട് അഭ്യർത്ഥനയ്ക്കും ഒരിക്കൽ, തുടർന്ന് അന്തിമ നില തിരികെ നൽകുന്നു.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` ഒരു അന്തിമ ടാസ്‌കിനെ ഇതാക്കി മാറ്റുന്നു `tools/call` ആയിരിക്കുമായിരുന്നോ
ഉയർത്തുന്നു `MCPError` വേണ്ടി `failed` കൂടാതെ `TaskCancelledError` വേണ്ടി
`cancelled`.

> [!NOTE]
> ഇൻപുട്ട് അഭ്യർത്ഥന ഡെമോ സ്വയം അംഗീകരിക്കുന്നു; അതിനാൽ നിങ്ങളുടെ
> സാന്നിധ്യമില്ലാതെയും ഇത് പ്രവർത്തിക്കും. യഥാർഥ ഹോസ്റ്റിൽ, നേരിട്ടുള്ള
> അഭ്യർത്ഥനയിലെന്നപോലെ, ഒരു വ്യക്തിക്ക് എലിസിറ്റേഷൻ കാണിക്കുക. `elicitation/create` ടാസ്‌ക് ഉയർന്ന വിശ്വാസ്യതയുള്ള ഒരു ചാനലല്ല.

## പ്രവർത്തനം പരിശോധിക്കുക

ഇതിൽ നിന്ന് [`solution/python`](solution/python/README.md)21 പരിശോധനകൾ പ്രവർത്തിപ്പിക്കുക
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

മിക്ക പരിശോധനകളും ഒരു നെഗറ്റീവ് കേസും പരിശോധിക്കുന്നു; അതിനാൽ പ്രവർത്തനം തകരാറിലായാൽ അവ ശരിയായ കാരണത്താൽ പരാജയപ്പെടും.
പ്രവർത്തനം തകരാറിലായാൽ അവ ശരിയായ കാരണത്താൽ പരാജയപ്പെടും.

| പരിശോധന | എന്താണ് തെളിയിക്കുന്നത് |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | ഓപ്റ്റ്-ഇൻ ഇല്ലാതെ, വിളി പൂർണ ഫലം നൽകുകയും ടാസ്‌ക് സ്റ്റോർ ശൂന്യമായി തുടരുകയും ചെയ്യുന്നു. ഓപ്റ്റ്-ഇൻ ചെയ്ത അതേ വിളി ഒരു ടാസ്‌ക് സൃഷ്ടിക്കുന്നു. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`കൂടാതെ `tasks/cancel` പ്രഖ്യാപിക്കാത്ത ക്ലയന്റിൽ നിന്നുള്ളവ തിരികെ നൽകുന്നത് `-32021` വിപുലീകരണത്തെ പേരെടുത്തുപറയുന്നു. നിരസിച്ച റദ്ദാക്കലിന് ഫലമില്ല. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | ടാസ്‌കില്ലാതെ പ്രവർത്തിക്കാനാകാത്ത ഒരു വിളി നിരസിക്കപ്പെടുന്നു; ടാസ്‌കൊന്നും സൃഷ്ടിക്കപ്പെടുന്നില്ല. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` 2026-07-28-ൽ വിപുലീകരണം പരസ്യപ്പെടുത്തുന്നു. പ്രിഫിക്സ് ഇല്ലാത്ത ഐഡന്റിഫയർ നിരസിക്കപ്പെടുന്നു. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | ഓപ്റ്റ്-ഇൻ ചെയ്ത ക്ലയന്റിന് ഇതിൽ നിന്ന് ഉടനടി ഫലം ലഭിക്കുന്നു `word_count` കൂടാതെ ഇതിൽ നിന്ന് ടാസ്‌ക് ലഭിക്കുന്നു `generate_report`. അസാധുവായ ആർഗ്യുമെന്റുകൾ ടൂൾ പിശക് നൽകുന്നു; ടാസ്‌കല്ല. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` ടാസ്‌കിന്റെ അന്തിമ ഫലം തിരികെ നൽകുന്നു. |
| `test_task_survives_client_and_server_restart` | അതേ SQLite ഫയലിലുള്ള പുതിയ സെർവറും പുതിയ ക്ലയന്റും സംരക്ഷിച്ച ഹാൻഡിൽ ഉപയോഗിച്ച് തുടർന്നു പൂർത്തിയാക്കുന്നു. സംരക്ഷിച്ച ഹാൻഡിലിൽ ഉടമയെക്കുറിച്ചുള്ള വിവരമില്ല. ശൂന്യമായ സ്റ്റോർ "Task not found" തിരികെ നൽകുന്നു. |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | ജിറ്റർ ഓഫാക്കി വ്യാജ ക്ലോക്ക് ഉപയോഗിക്കുമ്പോൾ, ക്ലയന്റ് നിർദ്ദേശിച്ച ഇടവേളകൾ കൃത്യമായി കാത്തിരിക്കുന്നു (ഇൻപുട്ടിനായി കാത്തിരിക്കുമ്പോൾ 250 ms, തുടർന്ന് 1000 ms). ഓരോ `tasks/*` അഭ്യർത്ഥനയിലും അതിന്റെ ടാസ്‌ക് ഐഡി ഉൾപ്പെടുന്നത് `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | പ്രയോഗം: ജിറ്റർ കാത്തിരിപ്പ് സമയം മാത്രം കൂട്ടുകയും അത് 10%-ൽ താഴെയായി നിലനിർത്തുകയും ചെയ്യുന്നു. നിർദ്ദേശമില്ലെങ്കിൽ, ഇടവേള ഇരട്ടിയായി 30 സെക്കൻഡ് വരെ വർധിക്കുന്നു. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | തെറ്റായതോ ഇല്ലാത്തതോ ആയ `Mcp-Name` HTTP 400 നൽകുന്നു, കൂടാതെ `-32020`. ശരിയായ ഹെഡർ ടാസ്‌ക് തിരികെ നൽകുന്നു. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` മറുപടി നൽകുന്നു `approval-1`; തുടർന്ന് ടാസ്‌ക് പുനരാരംഭിച്ച് പൂർത്തിയാകുന്നു. അജ്ഞാതവും ആവർത്തിച്ചുള്ളതുമായ കീകൾ അവഗണിക്കപ്പെടുന്നു. |
| `test_declined_input_completes_with_tool_error_not_failed` | നിരസിച്ച അനുമതി അവസാനിക്കുന്നത് `completed` ആയിട്ടാണ് `isError: true`ആയിട്ടല്ല `failed`. |
| `test_completed_task_carries_the_tool_result` | പൂർത്തിയായ ടാസ്‌കിൽ ടൂൾ ഫലം ഉണ്ടാകും. പ്രവർത്തിച്ചുകൊണ്ടിരിക്കുന്ന ടാസ്‌കിന് ഇതുവരെ ഫലമുണ്ടാകില്ല. |
| `test_failed_task_carries_the_json_rpc_error` | പരാജയപ്പെട്ട ടാസ്‌കിൽ ഉണ്ടാകുന്നത് `-32603` ഒരു നിലാ സന്ദേശവും. `final_result` അത് ഉയർത്തുന്നു. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | റദ്ദാക്കൽ അംഗീകരിച്ചശേഷവും ടാസ്‌ക് ഇപ്പോഴും `working`ആണ്. അത് `cancelled` അടുത്ത ഘട്ടത്തിന് ശേഷമാണ് മാത്രം |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | പൂർത്തിയായ ടാസ്‌ക് റദ്ദാക്കിയാലും അത് `completed`ആയി തുടരും. ഇൻപുട്ടിനായി കാത്തിരിക്കുന്ന ടാസ്‌ക് ഉടൻ റദ്ദാക്കപ്പെടുന്നു. |
| `test_different_principal_is_denied_the_handle` | ശരിയായ ടാസ്‌ക് ഐഡി കൈവശമുള്ള മറ്റൊരു വിളിപ്പിക്കുന്നയാൾക്ക്, മൂന്ന് ടാസ്‌ക് രീതികളിൽനിന്നും "Task not found" ലഭിക്കുന്നു. ഉടമയുടെ ടാസ്‌ക് ഇപ്പോഴും പൂർത്തിയാകുന്നു. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | അജ്ഞാതവും കാലാവധി കഴിഞ്ഞതുമായ ടാസ്‌ക് ഐഡികൾ തിരികെ നൽകുന്നത് `-32602`ആണ്; കാലാവധി കഴിഞ്ഞ ടാസ്‌ക് ഇല്ലാതാക്കപ്പെടുകയും ചെയ്യുന്നു. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | കമ്മിറ്റ് ചെയ്ത ട്രേസിൽ എല്ലാ അഭ്യർത്ഥനകളിലും 2026-07-28 അയച്ചു. താഴ്ന്ന പതിപ്പോ ഇല്ലാത്ത `Mcp-Name` വിപുലീകരണമോ കണ്ടെത്തപ്പെടുന്നു. |
| `test_fresh_capture_matches_the_committed_trace` | പുതിയ ക്യാപ്ചർ കമ്മിറ്റ് ചെയ്ത ട്രേസുമായി പൊരുത്തപ്പെടുന്നു. |
| `test_documented_client_resumes_in_new_processes` | `client.py` യഥാർഥ സബ്‌പ്രോസസുകളിൽ പ്രവർത്തിക്കുകയും, നേരത്തെ കാണിച്ച റിപ്പോർട്ട് പ്രിന്റ് ചെയ്യുകയും, അതിന്റെ സ്റ്റേറ്റ് ഡയറക്ടറി നീക്കം ചെയ്യുകയും ചെയ്യുന്നു. |

## പ്രശ്നപരിഹാരം

| ലക്ഷണം | കാരണം, പരിഹാരം |
| --- | --- |
| `-32021` "Client did not declare required extension" | അഭ്യർത്ഥന പ്രഖ്യാപിച്ചിട്ടില്ല `io.modelcontextprotocol/tasks`. കൈമാറുക `extensions=[TasksClientExtension()]` ഇതിന് `Client`യ്ക്ക്. പ്രഖ്യാപനം ഓരോ അഭ്യർത്ഥനയ്ക്കും വേറെയാണ്; അതിനാൽ ഓരോ ടാസ്‌ക് അഭ്യർത്ഥനയിലും ഇത് ഉൾപ്പെടുത്തണം. |
| `-32602` "Failed to retrieve task: Task not found" | ഐഡി തെറ്റാണ്, ടാസ്‌ക് മറ്റൊരു വിളിപ്പിക്കുന്നയാളുടേതാണ്, അല്ലെങ്കിൽ സെർവർ മറ്റൊരു `--db` ഫയൽ ഉപയോഗിച്ചാണ് ആരംഭിച്ചത്. |
| `-32602` "Failed to retrieve task: Task has expired" | ടാസ്‌കിന്റെ 15 മിനിറ്റ് TTL കഴിഞ്ഞു. പുതിയ ടാസ്‌ക് ആരംഭിക്കുക. |
| ഇതോടുകൂടിയ HTTP 400 `-32020` | `Mcp-Name` പൊരുത്തപ്പെടുന്നില്ല `params.taskId`. നിങ്ങൾക്കുവേണ്ടി ഹെഡർ സജ്ജീകരിക്കുന്ന `client.py`ൽ നിന്നുള്ള ടാസ്‌ക് അഭ്യർത്ഥന മോഡലുകൾ അയയ്ക്കുക. |
| `UnexpectedClaimedResult` | നിങ്ങൾ വിളിച്ചു `session.call_tool` ടാസ്‌ക് ഫലത്തിൽ, ഇല്ലാതെ `allow_claimed=True`. ഉപയോഗിക്കുക `Client.call_tool`, അല്ലെങ്കിൽ കൈമാറുക `allow_claimed=True` കൂടാതെ ഹാൻഡിൽ സ്വയം കൈകാര്യം ചെയ്യുക. |
| `test_fresh_capture_matches_the_committed_trace` SDK അപ്‌ഗ്രേഡിന് ശേഷം പരാജയപ്പെടുന്നു | ട്രേസ് SDK-യുടെ ക്ലയന്റ് പേരും പതിപ്പും രേഖപ്പെടുത്തുന്നു. ഇത് ഉപയോഗിച്ച് വീണ്ടും സൃഷ്ടിച്ച് `python -W error wire_trace.py` വ്യത്യാസങ്ങൾ പരിശോധിക്കുക. |

## ഇത് എന്തിനെ മാറ്റിസ്ഥാപിക്കുന്നു

2025-11-25-ലെ സ്പെസിഫിക്കേഷനിൽ ഒരു പരീക്ഷണാത്മക
[tasks യൂട്ടിലിറ്റി](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
കോർ പ്രോട്ടോക്കോളിൽ ഉണ്ടായിരുന്നു. അതിൽ അഭ്യർത്ഥനയിലെ ഒരു `task` പാരാമീറ്ററും, തടസ്സപ്പെടുത്തുന്ന ഒരു
`tasks/result` മെതേഡും ഉണ്ടായിരുന്നു, കൂടാതെ `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) നീക്കി
tasks-നെ ഈ എക്സ്റ്റൻഷനിലേക്ക് മാറ്റുകയും രൂപകൽപ്പനയിൽ മാറ്റം വരുത്തുകയും ചെയ്തു:

- ഓരോ അഭ്യർത്ഥനയ്ക്കും മറുപടിയായി ഒരു task നൽകണമോ എന്ന് സെർവർ തീരുമാനിക്കുന്നു. ക്ലയന്റ് ചെയ്യേണ്ടത്
  ഒന്ന് കൈകാര്യം ചെയ്യാനാകുമെന്ന് പ്രഖ്യാപിക്കുക മാത്രമാണ്.
- `tasks/get` അന്തിമ ഫലം നേരിട്ട് നൽകുന്നു, അതിനാൽ `tasks/result`.
- ഒന്നുമില്ല `tasks/list`, അതിനാൽ ഒരു വിളിക്കുന്നയാൾക്ക് മറ്റൊരാളുടെ
  tasks കണ്ടെത്താനാവില്ല.
- പ്രവർത്തനത്തിനിടയിലെ ഇൻപുട്ടിന് `inputRequests` കൂടാതെ `tasks/update`ഉപയോഗിക്കുന്നു; ഇവ
  ഒന്നിലധികം റൗണ്ട്-ട്രിപ്പ് അഭ്യർത്ഥനകളിലേതുപോലെയുള്ള ഘടനകളാണ്.

ഈ എക്സ്റ്റൻഷൻ പരീക്ഷണാത്മക പതിപ്പുമായി വയർ-അനുയോജ്യമല്ല. പഴയ
ഉദാഹരണങ്ങൾ `tasks/result` അല്ലെങ്കിൽ `tasks/list` നിലവിലെ നടപ്പാക്കലിലേക്ക് പകർത്തരുത്. ഈ ലാബിന്റെ സെർവർ രണ്ട് മെതേഡുകൾക്കും
രണ്ടും മറുപടി നൽകുന്നത് `-32601` മെതേഡ്
കണ്ടെത്തിയില്ല എന്നാണ്.

ഈ ലാബ്,
[വിപുലമായ പ്രോട്ടോക്കോൾ സവിശേഷതകൾ](../mcp-protocol-features/README.md#logging-and-extensions),
എന്നതിലെ Tasks ഖണ്ഡികയുടെ പ്രായോഗിക തുടർഭാഗമാണ്; അതിൽ Tasks ഉദ്ദേശപൂർവം പരസ്യപ്പെടുത്തുന്നില്ല. മറ്റ് Beta എക്സ്റ്റൻഷനുകൾക്കായി കാണുക
[Beta എക്സ്റ്റൻഷനുകൾ](../mcp-beta-extensions/README.md).

## പരിമിതികൾ

ഈ ഭാഗങ്ങൾ പരീക്ഷിച്ചിട്ടില്ല. ഇവയെ **പരിശോധിച്ചിട്ടില്ലാത്തവ**.

- മറ്റ് ഭാഷകൾ. ഇവിടെ Python പരിഹാരം മാത്രമാണ് രേഖപ്പെടുത്തിയിരിക്കുന്നത്.
- യഥാർത്ഥ OAuth, TLS, നെറ്റ്‌വർക്ക് ലിസണറുകൾ. HTTP പരിശോധനകൾ ഇൻ-മെമ്മറി
  ASGI ട്രാൻസ്‌പോർട്ടും സ്ഥിരമായ ഡെമോ ടോക്കണുകളും ഉപയോഗിക്കുന്നു.
- `notifications/tasks` മേൽ `subscriptions/listen`. ഒരു സെർവർ **ചെയ്യാം** തള്ളിവിടുക
  ഈ രീതിയിൽ task നില; എന്നാൽ ഈ ലാബ് പോളിംഗ് മാത്രമാണ് നടത്തുന്നത്.
- ഇതിലും വേഗത്തിൽ പോൾ ചെയ്യുന്ന ക്ലയന്റുകൾക്ക് സെർവർ-വശ നിരക്ക് നിയന്ത്രണം
  `pollIntervalMs`.
- ഉപയോഗിച്ച് റൂട്ടിംഗ് `Mcp-Name` ഒന്നിലധികം സെർവർ ഇൻസ്റ്റൻസുകളിലുടനീളം.
- ഇവയ്ക്കുള്ള `-32601` പ്രതികരണങ്ങളും `tasks/result` കൂടാതെ `tasks/list` പരിശോധിച്ചു
  എന്നാൽ പരിശോധനയിലൂടെയല്ല, മാനുവൽ അഭ്യർത്ഥനയിലൂടെയാണ്.

## ഉറവിടത്തിന്റെ ആധികാരികത

- [Tasks എക്സ്റ്റൻഷൻ അവലോകനം](https://modelcontextprotocol.io/extensions/tasks/overview)
  കൂടാതെ [എക്സ്റ്റൻഷനുകളുടെ അവലോകനം](https://modelcontextprotocol.io/extensions/overview),
  Beta ഘട്ടം വ്യക്തമാക്കുന്നു. ഘട്ടങ്ങൾ നിർവചിച്ചിരിക്കുന്നത്
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Tasks സ്പെസിഫിക്കേഷനും സ്കീമയും, പിൻ ചെയ്തിരിക്കുന്നത് `modelcontextprotocol/ext-tasks`
  കമ്മിറ്റിൽ `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  കൂടാതെ
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: Tasks എക്സ്റ്റൻഷൻ](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  കൂടാതെ [SEP-2133: എക്സ്റ്റൻഷനുകൾ](https://modelcontextprotocol.io/seps/2133-extensions).
- Core 2026-07-28 പേജുകൾ:
  [എക്സ്റ്റൻഷൻ ചർച്ച ചെയ്യൽ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [പിശക് കോഡുകൾ](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  കൂടാതെ [Streamable HTTP സെർവർ പരിശോധന](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (ഇൻസ്റ്റാൾ ചെയ്ത wheel): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` കൈകാര്യം ചെയ്യൽ),
  `mcp/server/request_state.py` (`authenticated_principal`), കൂടാതെ
  `mcp_types/_types.py` (2025-11-25-ൽ മാത്രം ഉണ്ടായിരുന്ന task തരങ്ങൾ).

തിരികെ പോകുക [മൊഡ്യൂൾ പഠനപാതയിലേക്ക്](../README.md#lessons-and-sample-projects).

[spec-negotiation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#capability-negotiation
[spec-polymorphic]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#polymorphic-results
[spec-creation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-creation
[spec-polling]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling
[spec-update]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-update-requests
[spec-cancel]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation
[spec-exec-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-execution-errors
[spec-routing]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#streamable-http-routing-headers
[spec-protocol-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors
[spec-security]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->