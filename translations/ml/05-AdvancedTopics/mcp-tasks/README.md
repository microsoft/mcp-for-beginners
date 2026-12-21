# Tasks എക്സ്റ്റൻഷൻ: പ്രോമിസല്ല, ഒരു ടാസ്‌ക് തിരികെ നൽകുക

ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ചില ടൂൾ കോൾകൾ ഒരു ക്ലയന്റ് കാത്തിരിക്കേണ്ടതിനെക്കാൾ കൂടുതൽ സമയം എടുക്കും. Tasks
എക്സ്റ്റൻഷൻ ഉപയോഗിച്ച്, ഒരു സെർവറിന് `tools/call` ഫലത്തിന് പകരം ടാസ്‌ക് ഹാൻഡിൽ സഹിതം
മറുപടി നൽകാം. ക്ലയന്റ് ആ ഹാൻഡിൽ സൂക്ഷിച്ച്, ബന്ധം വിച്ഛേദിച്ച്, പിന്നീട് വീണ്ടും ചോദിക്കുന്നു.
പുനരാരംഭിച്ചതിന് ശേഷവും വീണ്ടും ചോദിക്കാം.

ഒരു ടാസ്‌കിനെ വസ്ത്രശാലയിലെ ടോക്കൺ പോലെ കരുതുക. നിങ്ങൾ കോട്ട് ഏൽപ്പിച്ച് കാത്തുനിൽക്കുന്നതിനു പകരം ഒരു
ടോക്കൺ വാങ്ങുന്നു. നിങ്ങൾക്ക് പോകാം, ആ
ടോക്കണുമായി തിരിച്ചുവന്ന് കോട്ട് തയ്യാറായോ എന്ന് ചോദിക്കാം. എന്നാൽ ടോക്കൺ കോട്ട് നിങ്ങളുടേതാണെന്ന് തെളിയിക്കുന്നില്ല;
അതുകൊണ്ട് ജീവനക്കാരൻ ഇപ്പോഴും നിങ്ങൾ ആരാണെന്ന് പരിശോധിക്കുന്നു.

> [!IMPORTANT]
> Tasks ഒരു ഔദ്യോഗിക MCP **എക്സ്റ്റൻഷനാണ്**, കോർ പ്രോട്ടോക്കോളിന്റെ ഭാഗമല്ല. ഇതിന്റെ
> [എക്സ്റ്റൻഷനുകളുടെ അവലോകനം](https://modelcontextprotocol.io/extensions/overview)
> ഇതിനെ **ബീറ്റ**, കോർ ഭാഗമാകാനുള്ള വഴിയിലുള്ളതായി (നൽകുന്നു; 2026-12-04-ന് പരിശോധിച്ചപ്പോൾ, ആ പേജിൽ
> ഈ ഘട്ടത്തിലെത്താനുള്ള തീയതി നൽകിയിട്ടില്ല). ക്ലയന്റുകളും സെർവറുകളും തമ്മിൽ ഇത് ചർച്ച ചെയ്ത് അംഗീകരിച്ചശേഷം മാത്രമേ ഉപയോഗിക്കൂ.
> Python SDK 2.3.0-ൽ ബിൽറ്റ്-ഇൻ Tasks നടപ്പാക്കൽ ഇല്ല.
> അതിൽ പഴയ 2025-11-25 പരീക്ഷണാത്മക ടാസ്‌ക് തരങ്ങൾ മാത്രമേയുള്ളൂ. ഈ ലാബ്
> SDK-യുടെ എക്സ്റ്റൻഷൻ ഹുക്കുകൾ ഉപയോഗിച്ച് എക്സ്റ്റൻഷന്റെ വയർ കരാർ
> സ്വയം നടപ്പാക്കുന്നു: `Extension` കൂടാതെ `MethodBinding` സെർവറിലും, `ClientExtension`
> കൂടാതെ `ResultClaim` ക്ലയന്റിലും.

## പഠന ലക്ഷ്യങ്ങൾ

- ഓരോ അഭ്യർത്ഥനയ്ക്കും `io.modelcontextprotocol/tasks` ഓപ്റ്റ് ഇൻ ചെയ്യുക, കൂടാതെ ഒരു
  ഓപ്റ്റ് ഇൻ ചെയ്യാത്ത ക്ലയന്റിനായി സെർവർ ഒരിക്കലും Tasks ഉപയോഗിക്കില്ലെന്ന് ഉറപ്പാക്കുക.
- ഒരു ടൂളിൽ നിന്നുള്ള രണ്ട് ഫലരൂപങ്ങളും കൈകാര്യം ചെയ്യുക: ഉടനടി ലഭിക്കുന്ന `CallToolResult` ഒന്നും
  ഒരു `CreateTaskResult` ഉള്ള `resultType: "task"`.
- ഒരു ടാസ്‌ക് ഹാൻഡിൽ സൂക്ഷിച്ച്, ക്ലയന്റും സെർവറും പുനരാരംഭിച്ച ശേഷം അതേ
  ഹാൻഡിൽ ഉപയോഗിച്ച് പൂർത്തിയാകുന്നതുവരെ `tasks/get`.
- സെർവർ നിർദേശിക്കുന്ന `pollIntervalMs`ഇടവേള പാലിക്കുക; സെർവർ ഇടവേള നിർദേശിച്ചില്ലെങ്കിൽ ജിറ്ററോടുകൂടിയ ബാക്ക്ഓഫ്
  ഉപയോഗിക്കുക.
- ടാസ്‌ക് നടന്നു കൊണ്ടിരിക്കെ അതിന് ലഭിക്കുന്ന ഇൻപുട്ട് അഭ്യർത്ഥനയ്ക്ക് `tasks/update`.
- മറുപടി നൽകുക. അവസാന ഫലങ്ങളും പിശകുകളും വായിക്കുക; കൂടാതെ `tasks/cancel` ഒരു അഭ്യർത്ഥനയായി
  കാണുക, ഉറപ്പായി ലഭിക്കുന്ന ഫലമായി കാണരുത്.
- മറ്റൊരു കോളർക്ക് ടാസ്‌ക് ഹാൻഡിൽ നൽകാതിരിക്കുക.
- SEP-2133-ലെ പൊതുവായ എക്സ്റ്റൻഷൻ ചർച്ചാ നിയമങ്ങൾ Tasks-ന് മാത്രമല്ല, ഏത്
  എക്സ്റ്റൻഷനും ബാധകമാക്കുക.

## മുൻവ്യവസ്ഥകൾ

പൂർത്തിയാക്കുക [സ്റ്റേറ്റ്ലെസ് അഭ്യർത്ഥനകൾ](../../03-GettingStarted/17-stateless-core/README.md),
[ഒന്നിലധികം റൗണ്ട്-ട്രിപ്പ് അഭ്യർത്ഥനകൾ](../../03-GettingStarted/18-multi-round-trip/README.md),
കൂടാതെ [വിപുലമായ പ്രോട്ടോക്കോൾ സവിശേഷതകൾ](../mcp-protocol-features/README.md).
ഒന്നിലധികം റൗണ്ട്-ട്രിപ്പ് പാഠം വിശദീകരിക്കുന്നത് `inputRequests` യും `inputResponses`യും ആണ്; ഇവ
Tasks വീണ്ടും ഉപയോഗിക്കുന്നു.

| ഭാഷ | റൺടൈം | നിശ്ചിത SDK | നിർദ്ദേശങ്ങൾ |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python പരിഹാരം](solution/python/README.md) |

ക്ലൗഡ് വിഭവങ്ങളോ മോഡൽ ക്രെഡൻഷ്യലുകളോ ആവശ്യമില്ല. ഡെമോ
stdio ട്രാൻസ്പോർട്ട് ഉപയോഗിക്കുന്നു. രണ്ട് ഡെമോ കോളർമാരോടൊപ്പം, മെമ്മറിയിൽ പ്രവർത്തിക്കുന്ന Streamable HTTP വഴിയും
ടെസ്റ്റുകൾ സെർവർ പ്രവർത്തിപ്പിക്കുന്നു. ഏകദേശം 60 മുതൽ 75 മിനിറ്റ് വരെ അനുവദിക്കുക.

## ഒരു ടാസ്‌ക് എപ്പോൾ ഉപയോഗിക്കണമെന്ന് അറിയുക

“ഇതിന് കുറച്ച് സമയമെടുക്കും” എന്ന സാഹചര്യവുമായി നിരവധി MCP സവിശേഷതകൾ ബന്ധപ്പെട്ടിരിക്കുന്നു. അവ വ്യത്യസ്ത
ചോദ്യങ്ങൾക്കാണ് ഉത്തരം നൽകുന്നത്.

| സംവിധാനം | ഉത്തരം നൽകുന്ന ചോദ്യം | നിലനിൽക്കുന്ന കാലയളവ് |
| --- | --- | --- |
| പുരോഗതി അറിയിപ്പുകൾ | “ഈ അഭ്യർത്ഥനയുടെ പുരോഗതി എങ്ങനെയാണ്?” | അഭ്യർത്ഥനയുടെ പ്രതികരണ സ്ട്രീം തുറന്നിരിക്കുന്ന സമയത്ത് മാത്രം. കാണുക [വിപുലമായ പ്രോട്ടോക്കോൾ സവിശേഷതകൾ](../mcp-protocol-features/README.md#progress-and-cancellation). |
| സബ്‌സ്‌ക്രിപ്ഷനുകൾ | “കാറ്റലോഗിൽ മാറ്റമുണ്ടാകുമ്പോൾ എന്നെ അറിയിക്കുക.” | ഒരു `subscriptions/listen` സ്ട്രീം തുറന്നിരിക്കുന്ന സമയത്ത് മാത്രം. കാണുക [സബ്‌സ്‌ക്രിപ്ഷനുകൾ](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | “ഞാൻ പിന്നീട് വീണ്ടും ചോദിക്കാം.” | TTL അവസാനിക്കുന്നതുവരെ സെർവർ ടാസ്‌കിന്റെ അവസ്ഥ സൂക്ഷിക്കുന്നതിനാൽ, ബന്ധം വിച്ഛേദിച്ചാലും അത് നിലനിൽക്കും. |
| ഐഡംപൊട്ടൻസി കീ അല്ലെങ്കിൽ ഓപ്പറേഷൻ കീ | “നിങ്ങൾ ഇത് ഇതിനകം ചെയ്തോ?” | നിങ്ങളുടെ ആപ്ലിക്കേഷൻ അത് സൂക്ഷിക്കുന്നിടത്തോളം. ഇത് ആപ്ലിക്കേഷൻ രൂപകൽപ്പനയിലെ തിരഞ്ഞെടുപ്പാണ്; MCP സവിശേഷതയല്ല. |

ഐഡംപൊട്ടൻസി കീ, വീണ്ടും ശ്രമിച്ച കോൾ ഒരു പാർശ്വഫലം ആവർത്തിക്കുന്നത് തടയുന്നു. ഒരു ടൂൾ ടെക്സ്റ്റായി തിരികെ നൽകുന്ന ജോബ്
ID സാധാരണ ഫലത്തിലെ ഉള്ളടക്കം മാത്രമാണ്. ഈ രണ്ട് സാഹചര്യങ്ങളിലും, ഒരു പൊതുവായ MCP ക്ലയന്റിന് ഫലം പോൾ ചെയ്യാനാവില്ല; സെർവർ ഒരിക്കലും
തിരികെ നൽകുകയുമില്ല
ഉണ്ടെന്ന്. Tasks ഉപയോഗിക്കുമ്പോൾ, പ്രോട്ടോക്കോൾ തന്നെ `resultType: "task"`ഹാൻഡിൽ, പോളിംഗ് രീതി, ഇൻപുട്ട് കൈമാറ്റം, അവസാന അവസ്ഥകൾ എന്നിവ നിർവചിക്കുന്നു. അതിനാൽ
എക്സ്റ്റൻഷനെ പിന്തുണയ്ക്കുന്ന ഏത് ക്ലയന്റിനും ടാസ്‌ക് പിന്തുടരാനാകും.
എന്നാൽ,

## ഒരു എക്സ്റ്റൻഷൻ ചർച്ചചെയ്യുക

ഏത് എക്സ്റ്റൻഷൻ ഉപയോഗിച്ചാലും അതേ നിയമങ്ങളാണ് ബാധകം. ഈ
[വേർഷനിംഗ് പേജ്](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
പറയുന്നത്:

- എക്സ്റ്റൻഷൻ ഐഡന്റിഫയറുകൾ **MUST** പാലിക്കണം `_meta` കീ നാമകരണ നിയമങ്ങൾ; കൂടാതെ ഇവയ്ക്ക്
  നിർബന്ധമായ ഒരു പ്രിഫിക്സ് വേണം. ഇതുപോലൊരു ഐഡന്റിഫയർ `tasks` മാത്രമായി സാധുവല്ല.
- ഒരു കക്ഷി എക്സ്റ്റൻഷനെ പിന്തുണയ്ക്കുകയും മറ്റേ കക്ഷി പിന്തുണയ്ക്കാതിരിക്കുകയും ചെയ്താൽ, പിന്തുണയ്ക്കുന്ന കക്ഷി
  ഒന്നുകിൽ **MUST** കോർ പ്രോട്ടോക്കോൾ പെരുമാറ്റത്തിലേക്ക് മടങ്ങണം, അല്ലെങ്കിൽ
  അനുയോജ്യമായ പിശകോടെ അഭ്യർത്ഥന നിരസിക്കണം.
- എക്സ്റ്റൻഷനുകൾ അവയുടെ പ്രതീക്ഷിക്കുന്ന ഫാൾബാക്ക് പെരുമാറ്റം **SHOULD** രേഖപ്പെടുത്തണം.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) ഇതും ചേർക്കുന്നു:
വെൻഡർ പ്രിഫിക്സ് **SHOULD** ഇതുപോലെ തലകീഴാക്കിയ ഡൊമെയ്ൻ നാമമായിരിക്കണം
`io.modelcontextprotocol` അല്ലെങ്കിൽ `com.example`. ഔദ്യോഗിക എക്സ്റ്റൻഷനുകൾ
`io.modelcontextprotocol` പ്രിഫിക്സ് ഉപയോഗിക്കുന്നു.

2026-07-28-ൽ ഹാൻഡ്‌ഷേക്ക് ഇല്ല; അതിനാൽ ഓരോ അഭ്യർത്ഥനയിലും ചർച്ച നടക്കുന്നു.
ഒരു ക്ലയന്റ് അഭ്യർത്ഥനയുടെ `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

ൽ എക്സ്റ്റൻഷൻ പ്രഖ്യാപിക്കുന്നു. സെർവർ അതേ ഐഡന്റിഫയർ `capabilities.extensions` ൽ
തന്റെ `server/discover` ഫലത്തിൽ പരസ്യപ്പെടുത്തുന്നു. മൂല്യം `{}` എന്നാൽ “പിന്തുണയ്ക്കുന്നു, ക്രമീകരണങ്ങളൊന്നുമില്ല” എന്നർത്ഥം.

ഈ ലാബ് ഫാൾബാക്ക് ഇങ്ങനെ രേഖപ്പെടുത്തുന്നു:

| ക്ലയന്റ് Tasks പ്രഖ്യാപിക്കാതെ ഈ ടൂൾ വിളിക്കുന്നു... | സെർവർ... | കാരണം |
| --- | --- | --- |
| `generate_report` | റിപ്പോർട്ട് സമകാലികമായി പ്രവർത്തിപ്പിച്ച് സാധാരണ പൂർത്തിയായ ഫലം തിരികെ നൽകുന്നു. | കോർ പെരുമാറ്റത്തിലേക്ക് മടങ്ങാനാകുന്നതിനാൽ സെർവർ സൗമ്യമായി പരിമിതമായ രീതിയിൽ പ്രവർത്തിക്കുന്നു. |
| `generate_report` സഹിതം `require_approval: true` | പിശക് തിരികെ നൽകുന്നു `-32021` സഹിതം `data.requiredCapabilities.extensions`. | നടന്നുകൊണ്ടിരിക്കെ അനുമതി ആവശ്യപ്പെടാൻ ടാസ്‌ക് വേണം; അതിനാൽ സെർവർ അഭ്യർത്ഥന നിരസിക്കണം. |
| `tasks/get`, `tasks/update`അല്ലെങ്കിൽ `tasks/cancel` | പിശക് തിരികെ നൽകുന്നു `-32021`. | എക്സ്റ്റൻഷൻ പ്രഖ്യാപിക്കാത്ത ക്ലയന്റുകൾക്ക് ഇത് ആവശ്യമാണ് എന്ന് Tasks സ്പെസിഫിക്കേഷൻ പറയുന്നു. |

SDK പ്രിഫിക്സ് നിയമവും നടപ്പാക്കുന്നു. ഒരു `Extension` സബ്‌ക്ലാസ് നിർവചിച്ച് അതിന്
പ്രിഫിക്സ് ഇല്ലാത്ത ഐഡന്റിഫയർ നൽകിയാൽ, Python `TypeError` വായിക്കുന്ന ഉടൻ
ഒരു പിശക് ഉയരും.

## ഒരു ടാസ്‌ക് എങ്ങനെ പ്രവർത്തിക്കുന്നു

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

ഒരു ടാസ്‌ക് എല്ലായ്പ്പോഴും അഞ്ച് അവസ്ഥകളിൽ ഒന്നിലായിരിക്കും.

| നില | അവസാനാവസ്ഥയാണോ | എന്താണ് `tasks/get` ഉൾപ്പെടുന്നത് |
| --- | --- | --- |
| `working` | ഇല്ല | `pollIntervalMs` സെർവർ ഒന്ന് നിർദേശിക്കുമ്പോൾ |
| `input_required` | ഇല്ല | `inputRequests`നിലവിലുള്ള എല്ലാ അഭ്യർത്ഥനകളും കൈവശം വയ്ക്കുന്നു |
| `completed` | അതെ | `result`ടാസ്‌ക് അവസാനിപ്പിച്ച JSON-RPC പിശക് `isError: true` |
| `failed` | അതെ | `error`അതെ |
| `cancelled` | അതെ | അധികമായി ഒന്നുമില്ല |

## ലാബ് പ്രവർത്തിപ്പിക്കുക

സജ്ജമാക്കുക [Python പരിഹാരം](solution/python/README.md); തുടർന്ന് ഇതിൽ നിന്ന് ഇത് പ്രവർത്തിപ്പിക്കുക
`solution/python`:

```powershell
python -W error client.py
```

ക്ലയന്റ് stdio വഴി മൂന്ന് വ്യത്യസ്ത സെർവർ പ്രോസസ്സുകൾ ആരംഭിക്കുന്നു. ഇവ മൂന്നും
ഒരേ SQLite ഫയൽ ഉപയോഗിക്കുന്നു. ഇങ്ങനെയുള്ള ഔട്ട്പുട്ട് കാണാം:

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
| `withoutExtension` | ഓപ്റ്റ് ഇൻ ചെയ്യാതെ, അതേ ടൂൾ സാധാരണ ഫലം നൽകി. ടാസ്‌ക് സൃഷ്ടിച്ചില്ല. |
| `approvalWithoutExtension` | ടാസ്‌ക് ഇല്ലാതെ പൂർത്തിയാക്കാനാവാത്ത കോൾ നിരസിക്കപ്പെട്ടു `-32021`. |
| `handle` | ഓപ്റ്റ് ഇൻ ചെയ്തശേഷം സെർവർ ഒരു ടാസ്‌ക് ഹാൻഡിൽ തിരികെ നൽകി. ക്ലയന്റ് അത് സൂക്ഷിച്ച് ബന്ധം വിച്ഛേദിച്ചു. |
| `input requested` | പുതിയ സെർവർ പ്രോസസ്സുമായി ആശയവിനിമയം നടത്തിയ പുതിയ ക്ലയന്റ് സൂക്ഷിച്ച ഹാൻഡിൽ പോൾ ചെയ്ത് ടാസ്‌കിന് അനുമതി ആവശ്യമാണെന്ന് കണ്ടെത്തി. |
| `resumed` | അനുമതി നൽകിയശേഷം, അതേ റിപ്പോർട്ട് ടെക്സ്റ്റോടെ ടാസ്‌ക് പൂർത്തിയായി. |

### വയർ ട്രേസ് വായിക്കുക

Streamable HTTP വഴിയുള്ള ഒരു റൺ ഇവിടെ സൂക്ഷിച്ചിരിക്കുന്നു
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
അതിൽ എട്ട് കൈമാറ്റങ്ങൾ കാണാം: `server/discover`, ഒരു `tools/call` തിരികെ നൽകുന്ന
ടാസ്‌ക്, നാല് `tasks/get` പോളുകൾ, ഒരു `tasks/update`ഒപ്പം അവസാന `tasks/get`.
ഓരോ അഭ്യർത്ഥനയിലും `io.modelcontextprotocol/protocolVersion: 2026-07-28`
ഉള്ളിൽ `_meta`. ടാസ്‌ക് ID-കൾക്ക് പകരം `<taskId>`വച്ചിരിക്കുന്നു. കണ്ടെത്തുന്ന പോൾ ഇതാ
ഇൻപുട്ടിനായി കാത്തിരിക്കുന്ന ടാസ്‌ക്:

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

ഈ ഉദാഹരണഭാഗത്തിൽ ചില ഫീൽഡുകൾ ഉൾപ്പെടുത്തിയിട്ടില്ല; ഉദാഹരണത്തിന് `createdAt`, `ttlMs`,
എലിസിറ്റേഷന്റെ `requestedSchema`, സെർവറിന്റെ `_meta`. ശ്രദ്ധിക്കുക:
`tasks/get` ഫലം ഉപയോഗിക്കുന്നത് `resultType: "complete"`ആണ്. എന്നാൽ `CreateTaskResult`
ൽ നിന്നുള്ള `tools/call` ഉപയോഗിക്കുന്നു. `"task"`.

കമ്മിറ്റ് ചെയ്ത ട്രേസ് പരിശോധിക്കാൻ, പ്രവർത്തിപ്പിക്കുക `python -W error wire_trace.py --check`
ൽ നിന്ന് `solution/python`.

## നിയമങ്ങൾ അറിയുക

ഈ നിയമങ്ങൾ വരുന്നത്
[Tasks specification](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
ൽ നിന്നാണ്; പട്ടിക മറ്റൊന്നായി പറയുന്നിടങ്ങൾ ഒഴികെ. കീവേഡുകൾ സ്പെസിഫിക്കേഷനിലുള്ളതുപോലെ തന്നെയാണ്.

| നിയമം | കീവേഡ് | ലാബിൽ കാണുന്ന സ്ഥലം | ഉറവിടം |
| --- | --- | --- | --- |
| ഒരു സെർവർ തിരികെ നൽകുന്നു `CreateTaskResult` ആ അഭ്യർത്ഥനയിൽ എക്സ്റ്റൻഷൻ ഉൾപ്പെടുത്താത്ത ക്ലയന്റിന് | **MUST NOT** | `intercept_tool_call` ആദ്യം അഭ്യർത്ഥനയിൽ പ്രഖ്യാപിച്ച എക്സ്റ്റൻഷനുകൾ പരിശോധിക്കുന്നു. | [ശേഷി ചർച്ച][spec-negotiation] |
| ഒരു സെർവർ തിരികെ നൽകുന്നു `CreateTaskResult` ഓരോ അഭ്യർത്ഥനയ്ക്കും സ്വന്തം വിവേചനാധികാരപ്രകാരം | **MAY** | `word_count` എപ്പോഴും ഉടനടി മറുപടി നൽകുന്നു. `generate_report` ഒരു ടാസ്‌ക് തിരികെ നൽകുന്നു. | [ശേഷി ചർച്ച][spec-negotiation] |
| പ്രഖ്യാപിക്കുന്ന ക്ലയന്റ് രണ്ടിലേതും കൈകാര്യം ചെയ്യാൻ തയ്യാറാണ് `CallToolResult` അല്ലെങ്കിൽ `CreateTaskResult` | **MUST** | `TasksClientExtension` പ്രഖ്യാപിക്കുന്നു `resultType: "task"`. | [ശേഷി ചർച്ച][spec-negotiation] |
| പ്രഖ്യാപിക്കാത്ത ക്ലയന്റിന് ടാസ്‌ക് ഇല്ലാതെ സേവനം നൽകാനാകാത്ത സെർവർ തിരികെ നൽകുന്നത് `-32021` കൂടാതെ എക്സ്റ്റൻഷന്റെ പേര് വ്യക്തമാക്കുകയും ചെയ്യുന്നു | **MUST** | `require_approval` ഓപ്റ്റ്-ഇൻ ഇല്ലാതെ | [ശേഷി ചർച്ച][spec-negotiation] |
| `resultType` ആണ് `"task"` ൽ `CreateTaskResult` മറ്റേതെങ്കിലും ഫലത്തിൽ ഒരിക്കലും അല്ല | **MUST**, **MUST NOT** | ഹാൻഡിലുകൾ ഉപയോഗിക്കുന്നത് `"task"`. `tasks/*` ഫലങ്ങൾ ഉപയോഗിക്കുന്നത് `"complete"`. | [പോളിമോർഫിക് ഫലങ്ങൾ][spec-polymorphic] |
| ഒരു സെർവർ തിരികെ നൽകുന്നു `CreateTaskResult` ടാസ്‌ക് സ്ഥിരമായി സൃഷ്ടിച്ചതിന് ശേഷം മാത്രമേ | **MUST NOT** | ഹാൻഡിൽ തിരികെ നൽകുന്നതിന് മുമ്പ് SQLite ഇൻസേർട്ട് കമ്മിറ്റ് ചെയ്യുന്നു. | [ടാസ്‌ക് സൃഷ്ടിക്കൽ][spec-creation] |
| ക്ലയന്റുകൾ മാനിക്കുന്നു `pollIntervalMs`ടാസ്‌ക് നടക്കുന്നതിനിടെ മാറാവുന്ന | **SHOULD**, **MAY** | `TaskClient.wait` ഏറ്റവും പുതിയ ഇടവേളയാണ് ഉപയോഗിക്കുന്നത്: പ്രവർത്തിക്കുമ്പോൾ 250 ms, ഇൻപുട്ടിനായി കാത്തിരിക്കുമ്പോൾ 1000 ms. | [ടാസ്‌ക് പോളിംഗ്][spec-polling] |
| പുനരാരംഭിച്ചശേഷം പോളിംഗ് തുടരാനായി ക്ലയന്റുകൾ ടാസ്‌ക് ID-കൾ സൂക്ഷിക്കുന്നു | **SHOULD** | `save_handle` കൂടാതെ `load_handle` | [ടാസ്‌ക് പോളിംഗ്][spec-polling] |
| ഇതിന് `input_required`, `inputRequests` നിലവിലുള്ള എല്ലാ അഭ്യർത്ഥനകളും ഉൾക്കൊള്ളുന്നു | **MUST** | `tasks/get` തിരികെ നൽകുന്നു `approval-1` അതിനുള്ള മറുപടി ലഭിക്കുന്നതുവരെ. | [ടാസ്‌ക് പോളിംഗ്][spec-polling] |
| ഓരോന്നിനെയും ക്ലയന്റുകൾ കണക്കാക്കുന്നു `inputRequests` പ്രവേശനത്തെ അതിന് തുല്യമായ ഒറ്റപ്പെട്ട അഭ്യർത്ഥനയായി | **MUST** | സ്ഥിരസ്ഥിതി മറുപടി നയം, `decline_all`വ്യക്തി അവലോകനം ചെയ്യാത്ത എന്തും നിരസിക്കുന്നു. | [ടാസ്‌ക് അപ്‌ഡേറ്റ് അഭ്യർത്ഥനകൾ][spec-update] |
| ഓരോ `inputRequests` കീയുടെയും മൂല്യം ടാസ്‌കിന്റെ മുഴുവൻ കാലയളവിലും സവിശേഷമാണ് | **MUST** | `approval-1` ഒരിക്കൽ മാത്രമാണ് പുറപ്പെടുവിക്കുന്നത്. ക്ലയന്റ് ഓരോ കീയ്ക്കും ഒരിക്കൽ മാത്രം മറുപടി നൽകുന്നു. | [ടാസ്‌ക് അപ്‌ഡേറ്റ് അഭ്യർത്ഥനകൾ][spec-update] |
| ഒരു സെർവർ അംഗീകരിക്കുന്നു `tasks/update` ശൂന്യമായ ഫലത്തോടെ, കാത്തിരിക്കുന്നവയിൽ ഇല്ലാത്ത കീകൾ അവഗണിക്കുകയും ചെയ്യുന്നു | **MUST**, **SHOULD** | അജ്ഞാതവും ആവർത്തിച്ചതുമായ കീകൾ അംഗീകരിക്കപ്പെടും, പക്ഷേ അവയ്ക്ക് യാതൊരു ഫലവുമുണ്ടാകില്ല. | [ടാസ്‌ക് അപ്‌ഡേറ്റ് അഭ്യർത്ഥനകൾ][spec-update] |
| റദ്ദാക്കൽ ഉപയോഗിക്കുന്നത് `tasks/cancel`, ഒരിക്കലും `notifications/cancelled` | **MUST NOT** | `TaskClient.cancel` | [ടാസ്‌ക് റദ്ദാക്കൽ][spec-cancel] |
| റദ്ദാക്കൽ അംഗീകരിച്ചശേഷവും, നില തുടരാം `working` കൂടാതെ മറ്റൊരു നിലയിൽ അവസാനിക്കാം `cancelled` | **MAY** | പ്രവർത്തിക്കുന്ന ടാസ്‌ക് അടുത്ത ഘട്ടത്തിൽ നിർത്തും. പൂർത്തിയായ ടാസ്‌ക് അതേപടി തുടരും `completed`. | [ടാസ്‌ക് റദ്ദാക്കൽ][spec-cancel] |
| `failed` ഒരു ടൂൾ ഫലത്തിന് ഒരിക്കലും ഉപയോഗിക്കില്ല `isError: true`. പരാജയപ്പെട്ട ടാസ്‌കിൽ ഉൾപ്പെടും `error`, കൂടാതെ ഉൾപ്പെടുത്തേണ്ടതുമാണ് `statusMessage` | **MUST NOT**, **MUST**, **SHOULD** | നിരസിച്ച അംഗീകാരത്തിന്റെ നില `completed` ആയിരിക്കും `isError`. ഒരു റെൻഡറർ തകരാർ `failed` ആയിരിക്കും `-32603`. | [ടാസ്‌ക് നിർവഹണ പിശകുകൾ][spec-exec-errors] |
| Streamable HTTP-യിൽ, ക്ലയന്റ് സജ്ജമാക്കുന്നത് `Mcp-Name` ആയി `params.taskId` എന്നതിനായി `tasks/get`, `tasks/update`ക്കായി, കൂടാതെ `tasks/cancel` | **MUST** | അഭ്യർത്ഥനാ മോഡലുകൾ സജ്ജമാക്കുന്നത് `name_param = "taskId"`ആണ്, അതിനാൽ SDK ഹെഡർ പൂരിപ്പിക്കുന്നു. | [റൂട്ടിംഗ് ഹെഡറുകൾ][spec-routing] |
| അസാധുവായതോ അറിയപ്പെടാത്തതോ ആയ `taskId` തിരികെ നൽകുന്നത് `-32602` | **MUST** നായി `tasks/get`, **SHOULD** അപ്‌ഡേറ്റിനും റദ്ദാക്കലിനും | മൂന്ന് രീതികളും തിരികെ നൽകുന്നത് `-32602` "Failed to retrieve task: Task not found". | [പ്രോട്ടോക്കോൾ പിശകുകൾ][spec-protocol-errors] |
| പ്രഖ്യാപനം നടത്താത്ത ഒരു ക്ലയന്റ് അയയ്ക്കുന്ന `tasks/get`, `tasks/update`അല്ലെങ്കിൽ `tasks/cancel` ലഭിക്കുന്നത് `-32021` | **MUST** | `_load` SDK-യുടെ `require_client_extension`. | [പ്രോട്ടോക്കോൾ പിശകുകൾ][spec-protocol-errors] |
| ഒരു മൂന്നാം കക്ഷിക്ക് ഊഹിക്കാനാകാത്തത്ര എൻട്രോപ്പി ടാസ്‌ക് ഐഡികളിലുണ്ട് | **MUST** | `secrets.token_urlsafe(32)` | [സുരക്ഷാ പരിഗണനകൾ][spec-security] |
| ഓരോ ടാസ്‌ക് അഭ്യർത്ഥനയും സെർവർ ആധികാരികത പരിശോധിക്കുകയും അംഗീകരിക്കുകയും ചെയ്യുന്നു | **MUST** | ഓരോ ടാസ്‌കും അതിന്റെ ഉടമയോടൊപ്പം സംഭരിക്കുകയും ആ ഉടമയ്ക്കായി മാത്രം ലോഡ് ചെയ്യുകയും ചെയ്യുന്നു. | [സുരക്ഷാ പരിഗണനകൾ][spec-security] |
| TTL കഴിഞ്ഞാൽ, സെർവറിന് ഒരു ടാസ്‌കിനെ ഇങ്ങനെ അടയാളപ്പെടുത്താം `failed` അതിനെ ഇല്ലാതാക്കുകയും ചെയ്യാം | **MAY** | ലാബ് കാലാവധി കഴിഞ്ഞ ടാസ്‌ക് ഇല്ലാതാക്കി തിരികെ നൽകുന്നത് `-32602` "Task has expired". | [ടാസ്‌ക് പോളിംഗ്][spec-polling] |
| HTTP-യിൽ, സെർവർ നിരസിക്കുന്നത് `Mcp-Name` ബോഡിയുമായി പൊരുത്തപ്പെടാത്ത ഹെഡറിനെ HTTP 400 സഹിതം, കൂടാതെ `-32020` | **MUST** (കോർ) | `check_routing_header` | [Streamable HTTP സെർവർ വാലിഡേഷൻ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### ഈ ലാബിലെ പ്രായോഗിക പരിചയം

ഈ തിരഞ്ഞെടുപ്പുകൾ സ്പെക് ആവശ്യകതകളല്ല. അവ എഞ്ചിനീയറിംഗ് രീതികളാണ്, അവ
ലാബിനെ കൂടുതൽ സുരക്ഷിതമാക്കുകയോ പിന്തുടരാൻ എളുപ്പമാക്കുകയോ ചെയ്യുന്നു.

- **മറ്റൊരു വിളിക്കുന്നയാളുടെ ടാസ്‌കിനും അതേ പിശക്.** സ്പെക് ആവശ്യപ്പെടുന്നത്
  ഓരോ ടാസ്‌ക് അഭ്യർത്ഥനയിലും അംഗീകാര പരിശോധനയാണ്, എന്നാൽ തെറ്റായ
  വിളിക്കുന്നയാൾക്കുള്ള പിശക് നിർവചിക്കുന്നില്ല. ലാബ് കാണിക്കുന്നത്, `-32602` ടാസ്‌ക് ഇല്ലാത്തപ്പോൾ ലഭിക്കുന്ന അതേ "Task not found" പിശകാണ്
  അതിനാൽ വിളിക്കുന്നയാൾക്ക് മറ്റൊരാളുടെ ടാസ്‌ക്
  നിലവിലുണ്ടോ എന്ന് അറിയാനാകില്ല.
- **ജിറ്ററോടുകൂടിയ ബാക്ക്ഓഫ്.** സെർവർ ഒരു ഇടവേള നിർദേശിക്കുമ്പോൾ, ക്ലയന്റ്
  ആ സമയത്തേക്കു കാത്തിരിക്കുകയും അതിനുപുറമേ പരമാവധി 10% വരെ യാദൃച്ഛിക ജിറ്റർ ചേർക്കുകയും ചെയ്യുന്നു; ഇത് നിരവധി
  ക്ലയന്റുകളിലെ അഭ്യർത്ഥനകൾ പരത്തുന്നു. നിർദേശം ഇല്ലെങ്കിൽ, കാത്തിരിപ്പ് 1 സെക്കൻഡിൽ നിന്ന് പരമാവധി 30
  സെക്കൻഡ് വരെ വർധിപ്പിക്കുന്നു.
- **`Mcp-Name` വാലിഡേഷൻ `tasks/*`.** കോർ ഹെഡർ പട്ടികയിൽ പറയുന്നത്
  `Mcp-Name` മാത്രം `tools/call`, `resources/read`നും `prompts/get`നും
  SDK ആ രീതികൾ മാത്രം പരിശോധിക്കുന്നു. Tasks സ്പെക് ക്ലയന്റുകളോട്
  അയയ്ക്കാൻ ആവശ്യപ്പെടുന്നതിനാൽ `Mcp-Name` റൂട്ടിംഗിനായി, ലാബ് കോർ സെർവർ വാലിഡേഷൻ നിയമം പ്രയോഗിക്കുന്നു
  ഇതിനും `tasks/*` അതുകൊണ്ട് റൂട്ടറും സെർവറും തമ്മിൽ അഭിപ്രായവ്യത്യാസമുണ്ടാകില്ല
  ഒരു അഭ്യർത്ഥന ഏത് ടാസ്‌കിനായാണെന്ന കാര്യത്തിൽ.
- **മടിയനായ വർക്കർ.** സിമുലേറ്റ് ചെയ്ത റിപ്പോർട്ട് ലോഡ് ചെയ്യുന്ന ഓരോ തവണയും ഒരു ഘട്ടം മുന്നേറും; ഇത്
  ക്ലോക്കിനെ അടിസ്ഥാനമാക്കിയുള്ളതാണ്. ഇതുവഴി ടെസ്റ്റുകൾ നിർണയാത്മകമായി തുടരും.
  യഥാർത്ഥ സെർവർ പശ്ചാത്തലത്തിലോ ക്യൂവിലോ ജോലി നടത്തുന്നു.
- **SQLite സംഭരണം.** റീസ്റ്റാർട്ടിന് ശേഷവും ടാസ്‌ക് നിലനിൽക്കുന്നുവെന്ന് തെളിയിക്കാൻ SQLite മതിയാകും.
  ഒന്നിലധികം സെർവർ ഇൻസ്റ്റൻസുകളുള്ള വിന്യാസത്തിന് പങ്കിട്ട സംഭരണം ആവശ്യമാണ്,
  അല്ലെങ്കിൽ ടാസ്‌ക് കൈവശമുള്ള ഇൻസ്റ്റൻസിലേക്ക് `Mcp-Name` റൂട്ട് ചെയ്യണം.
- **stdio-യിലെ ലോക്കൽ പ്രിൻസിപ്പൽ.** stdio-യിൽ ആധികാരികതയില്ല, അതിനാൽ ഓരോ
  stdio ടാസ്‌കും ലോക്കൽ ഉപയോക്താവിന്റേതാണ്. HTTP-യിൽ, ടാസ്‌കുകൾ
  ആധികാരികത പരിശോധിച്ച വിളിക്കുന്നയാളുടേതാണ്.
- **സ്ഥിര demo ടോക്കണുകൾ.** HTTP ടെസ്റ്റുകൾ സ്വീകരിക്കുന്നത് `alice-token` യും
  `bob-token`യുമാണ്. യഥാർത്ഥ സെർവർ ആധികാരികതാ സെർവർ
  നൽകുന്ന ടോക്കണുകൾ വാലിഡേറ്റ് ചെയ്യുന്നു.

> [!WARNING]
> വിളിക്കുന്നയാൾക്ക് ടാസ്‌ക് കാണാനുള്ള അനുമതിയുണ്ടെന്നതിന് ടാസ്‌ക് ഐഡി തെളിവല്ല. സ്പെക്
> ഒരു സെർവറിന് ടാസ്‌ക് ഐഡികളെ അതിന്റെ സംഭരിച്ച നിലയിലേക്കുള്ള ബെയറർ ടോക്കണുകളായി പരിഗണിക്കാൻ അനുവദിക്കുന്നു, എന്നാൽ
> ഓരോ ടാസ്‌ക് അഭ്യർത്ഥനയിലും ആധികാരികതയും അംഗീകാരവും പരിശോധിക്കണമെന്ന് അത് ഇപ്പോഴും ആവശ്യപ്പെടുന്നു.
> ഓരോ ടാസ്‌കും അത് സൃഷ്ടിച്ച വിളിക്കുന്നയാളുമായി ബന്ധിപ്പിക്കുക.

## സെർവർ മനസ്സിലാക്കുക

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) ഒരു വിപുലീകരണ ക്ലാസ് നിർവചിക്കുന്നു.
`intercept_tool_call` SDK-യുടെ സാധാരണ ടൂൾ കൈകാര്യം ചെയ്യലിന് മുമ്പ് പ്രവർത്തിക്കുന്നതിനാൽ, അതിന്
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

`methods()` രജിസ്റ്റർ ചെയ്യുന്നു `tasks/get`, `tasks/update`, കൂടാതെ `tasks/cancel` ആയി
`MethodBinding` പ്രോട്ടോക്കോൾ പതിപ്പിൽ മാത്രം SDK സേവിക്കുന്ന ഒബ്ജക്റ്റുകൾ
2026-07-28. ഓരോ ടാസ്‌ക് രീതിയും ഒരേ ക്രമത്തിൽ ടാസ്‌ക് ലോഡ് ചെയ്യുന്നു:

1. പരിശോധിക്കുക `Mcp-Name` പൊരുത്തപ്പെടുന്നുണ്ടോ എന്ന് `params.taskId` HTTP-യിൽ.
2. ഈ അഭ്യർത്ഥന വിപുലീകരണം പ്രഖ്യാപിച്ചിട്ടുണ്ടോ എന്ന് പരിശോധിക്കുക.
3. ടാസ്‌കിന്റെ ഉടമയായ വിളിക്കുന്നയാൾക്കായി മാത്രം ടാസ്‌ക് ലോഡ് ചെയ്യുക.
4. TTL കഴിഞ്ഞിട്ടുണ്ടെങ്കിൽ ടാസ്‌ക് ഇല്ലാതാക്കി ഒരു പിശക് തിരികെ നൽകുക.
5. നിലവിലെ സമയത്തേക്ക് സിമുലേറ്റ് ചെയ്ത ജോലി മുന്നോട്ടുകൊണ്ടുപോകുക.

`tasks/cancel` ഉദ്ദേശ്യം മാത്രം രേഖപ്പെടുത്തുന്നു. പ്രവർത്തിക്കുന്ന ടാസ്‌ക് അടുത്ത
ഘട്ട അതിർത്തിയിൽ നിർത്തും. ഇൻപുട്ടിനായി കാത്തിരിക്കുന്ന ടാസ്‌കിന് പുരോഗമിക്കുന്ന ജോലിയില്ല, അതിനാൽ അത്
ഉടൻ റദ്ദാക്കപ്പെടുന്നു. ഇതിനകം അവസാനിച്ച ടാസ്‌ക് അതിന്റെ അന്തിമ നിലയിൽ തുടരും.

ലാബ് നടപ്പിലാക്കാത്തത് `tasks/result` അല്ലെങ്കിൽ `tasks/list`ആണ്. അവ
പഴയ പരീക്ഷണാത്മക tasks API-യുടെ ഭാഗമാണ്; ഈ വിപുലീകരണത്തിൽ അവ നിലവിലില്ല.

## ക്ലയന്റ് മനസ്സിലാക്കുക

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) ഒരു ടാസ്‌ക് ഉപയോഗിക്കാനുള്ള രണ്ട് വഴികൾ നൽകുന്നു.

- **സുതാര്യമായ.** `TasksClientExtension` വിപുലീകരണം പ്രഖ്യാപിക്കുകയും അവകാശപ്പെടുകയും ചെയ്യുന്നു
  ഫലങ്ങൾ `resultType: "task"`. `Client.call_tool` ശേഷം ടാസ്‌ക് പോൾ ചെയ്യുന്നു
  നിങ്ങൾക്കായി, അന്തിമമായ `CallToolResult`തിരികെ നൽകുന്നു; അതിനാൽ നിങ്ങളുടെ കോഡ്
  ടാസ്‌ക് ഉപയോഗിക്കാത്ത ഒരു കോൾ പോലെത്തന്നെ കാണപ്പെടുന്നു.
- **വ്യക്തമായ.** `session.call_tool(..., allow_claimed=True)` അസംസ്കൃതമായ
  ഹാൻഡിൽ തിരികെ നൽകുന്നു. അത് സൂക്ഷിച്ചുവെച്ച്, പിന്നീട് അത് കൈമാറുക `TaskClient.wait`ഇതിന്; ഇത് പോൾ ചെയ്യുകയും മറുപടി നൽകുകയും ചെയ്യുന്നു
  ഓരോ ഇൻപുട്ട് അഭ്യർത്ഥനയ്ക്കും ഒരിക്കൽ, തുടർന്ന് അന്തിമ നില തിരികെ നൽകുന്നു.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` ഒരു അന്തിമ ടാസ്‌കിനെ അതേ രൂപത്തിലേക്ക് മാറ്റുന്നു `tools/call` ഉണ്ടാകുമായിരുന്നത്
തിരികെ നൽകിയിരുന്നത്. ഇത് ഉയർത്തുന്നത് `MCPError` നായി `failed` യും `TaskCancelledError` നായി
`cancelled`.

> [!NOTE]
> ഇൻപുട്ട് അഭ്യർത്ഥന demo സ്വയം അംഗീകരിക്കുന്നു, അതിനാൽ ഇത് നിങ്ങളില്ലാതെയും
> പ്രവർത്തിക്കും. യഥാർത്ഥ ഹോസ്റ്റിൽ, നേരിട്ടുള്ള
> അഭ്യർത്ഥനയെപ്പോലെ തന്നെ `elicitation/create` elicitation ഒരു വ്യക്തിക്ക് കാണിക്കുക. ടാസ്‌ക് കൂടുതൽ വിശ്വാസമുള്ള ചാനലല്ല.

## പ്രവർത്തനം പരിശോധിക്കുക

ഇതിൽ നിന്ന് [`solution/python`](solution/python/README.md)21 ടെസ്റ്റുകൾ പ്രവർത്തിപ്പിക്കുക
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

മിക്ക ടെസ്റ്റുകളും ഒരു നെഗറ്റീവ് കേസും പരിശോധിക്കുന്നു; അതിനാൽ
പ്രവർത്തനം തകരാറിലായാൽ അവ ശരിയായ കാരണത്താൽ പരാജയപ്പെടും.

| ടെസ്റ്റ് | ഇത് തെളിയിക്കുന്നത് |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | opt-in ഇല്ലാതെ, കോൾ പൂർണ്ണ ഫലം തിരികെ നൽകുകയും ടാസ്‌ക് സ്റ്റോർ ശൂന്യമായി തുടരുകയും ചെയ്യുന്നു. അതേ കോൾ opt-in സഹിതം നടത്തുമ്പോൾ ഒരു ടാസ്‌ക് സൃഷ്ടിക്കുന്നു. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, കൂടാതെ `tasks/cancel` പ്രഖ്യാപനം നടത്താത്ത ക്ലയന്റിൽ നിന്നുള്ളവ തിരികെ നൽകുന്നത് `-32021` ആണ്; കൂടാതെ വിപുലീകരണത്തിന്റെ പേര് പറയുന്നു. നിരസിച്ച റദ്ദാക്കലിന് ഫലമില്ല. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | ടാസ്‌കില്ലാതെ പ്രവർത്തിക്കാനാകാത്ത ഒരു കോൾ നിരസിക്കപ്പെടുന്നു; ടാസ്‌കൊന്നും സൃഷ്ടിക്കപ്പെടുന്നില്ല. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` വിപുലീകരണം 2026-07-28-ൽ പരസ്യപ്പെടുത്തുന്നു. പ്രിഫിക്സ് ഇല്ലാത്ത ഐഡന്റിഫയർ നിരസിക്കുന്നു. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | opt-in ചെയ്ത ക്ലയന്റിന് ഉടനടി ഫലം ലഭിക്കുന്നത് `word_count` ൽ നിന്നും, ടാസ്‌ക് ലഭിക്കുന്നത് `generate_report`ൽ നിന്നുമാണ്. അസാധുവായ ആർഗ്യുമെന്റുകൾ ടൂൾ പിശക് നൽകും, ടാസ്‌കല്ല. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` ഒരു ടാസ്‌കിന്റെ അന്തിമ ഫലം തിരികെ നൽകുന്നു. |
| `test_task_survives_client_and_server_restart` | ഒരേ SQLite ഫയലിലുള്ള പുതിയ സെർവറും പുതിയ ക്ലയന്റും സംരക്ഷിച്ച ഹാൻഡിൽ ഉപയോഗിച്ച് പുനരാരംഭിച്ച് പൂർത്തിയാക്കുന്നു. സംരക്ഷിച്ച ഹാൻഡിലിൽ ഉടമയെക്കുറിച്ചുള്ള വിവരമില്ല. ശൂന്യമായ സ്റ്റോർ "Task not found" തിരികെ നൽകുന്നു. |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | ജിറ്റർ ഓഫാക്കിയതും വ്യാജ ക്ലോക്കുമുള്ളപ്പോൾ, നിർദേശിച്ച ഇടവേളകൾ ക്ലയന്റ് കൃത്യമായി കാത്തിരിക്കുന്നു (ഇൻപുട്ടിനായി കാത്തിരിക്കുമ്പോൾ ആദ്യം 250 ms, തുടർന്ന് 1000 ms). എല്ലാ `tasks/*` അഭ്യർത്ഥനയിലും ടാസ്‌ക് ഐഡി ഉൾപ്പെടുന്നത് `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | പ്രായോഗിക രീതി: ജിറ്റർ സമയം മാത്രം കൂട്ടുകയും 10%-ൽ താഴെയായി തുടരുകയും ചെയ്യുന്നു. നിർദേശം ഇല്ലെങ്കിൽ, ഇടവേള 30 സെക്കൻഡ് വരെ ഇരട്ടിയാകുന്നു. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | തെറ്റായതോ ഇല്ലാത്തതോ ആയ `Mcp-Name` HTTP 400 തിരികെ നൽകുകയും `-32020`ചെയ്യുകയും ചെയ്യുന്നു. ശരിയായ ഹെഡർ ടാസ്‌ക് തിരികെ നൽകുന്നു. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` മറുപടി നൽകുന്നു `approval-1`, തുടർന്ന് ടാസ്‌ക് പുനരാരംഭിച്ച് പൂർത്തിയാകുന്നു. അറിയാത്തതും ആവർത്തിച്ചതുമായ കീകൾ അവഗണിക്കുന്നു. |
| `test_declined_input_completes_with_tool_error_not_failed` | നിരസിച്ച അംഗീകാരത്തിന്റെ അന്ത്യം `completed` ആയിട്ടാണ് `isError: true`, അല്ലാതെ `failed`. |
| `test_completed_task_carries_the_tool_result` | പൂർത്തിയായ ടാസ്‌കിൽ ടൂൾ ഫലം ഉണ്ടാകും. പ്രവർത്തിക്കുന്ന ടാസ്‌കിന് ഇതുവരെ ഫലമില്ല. |
| `test_failed_task_carries_the_json_rpc_error` | പരാജയപ്പെട്ട ടാസ്‌കിൽ ഉൾപ്പെടുന്നത് `-32603` യും ഒരു നിലാ സന്ദേശവുമാണ്. `final_result` അത് ഉയർത്തുന്നു. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | റദ്ദാക്കൽ അംഗീകരിച്ചശേഷവും, ടാസ്‌ക് തുടരുന്നത് `working`ആണ്. അത് `cancelled` അടുത്ത ഘട്ടത്തിന് ശേഷമേ റദ്ദാക്കപ്പെടൂ. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | പൂർത്തിയായ ടാസ്‌ക് റദ്ദാക്കുമ്പോൾ അത് `completed`ആയിത്തന്നെ തുടരും. ഇൻപുട്ടിനായി കാത്തിരിക്കുന്ന ടാസ്‌ക് ഉടൻ റദ്ദാക്കപ്പെടും. |
| `test_different_principal_is_denied_the_handle` | ശരിയായ ടാസ്‌ക് ഐഡി ഉള്ള മറ്റൊരു വിളിക്കുന്നയാൾക്ക് മൂന്ന് ടാസ്‌ക് രീതികളിൽ നിന്നും "Task not found" ലഭിക്കുന്നു. ഉടമയുടെ ടാസ്‌ക് ഇപ്പോഴും പൂർത്തിയാകുന്നു. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | അറിയാത്തതും കാലാവധി കഴിഞ്ഞതുമായ ടാസ്‌ക് ഐഡികൾ തിരികെ നൽകുന്നത് `-32602`ആണ്; കാലാവധി കഴിഞ്ഞ ടാസ്‌ക് ഇല്ലാതാക്കപ്പെടുകയും ചെയ്യുന്നു. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | കമ്മിറ്റ് ചെയ്ത ട്രേസിൽ ഓരോ അഭ്യർത്ഥനയിലും 2026-07-28 അയച്ചു. പതിപ്പ് താഴ്ത്തിയതോ `Mcp-Name` ഇല്ലാത്തതോ ആണെങ്കിൽ അത് കണ്ടെത്തുന്നു. |
| `test_fresh_capture_matches_the_committed_trace` | പുതിയ ക്യാപ്ചർ കമ്മിറ്റ് ചെയ്ത ട്രേസുമായി പൊരുത്തപ്പെടുന്നു. |
| `test_documented_client_resumes_in_new_processes` | `client.py` യഥാർത്ഥ subprocess-ുകളിൽ പ്രവർത്തിക്കുകയും, മുമ്പ് കാണിച്ച റിപ്പോർട്ട് പ്രിന്റ് ചെയ്യുകയും, അതിന്റെ സ്റ്റേറ്റ് ഡയറക്ടറി നീക്കം ചെയ്യുകയും ചെയ്യുന്നു. |

## പ്രശ്നപരിഹാരം

| ലക്ഷണം | കാരണം, പരിഹാരം |
| --- | --- |
| `-32021` "Client did not declare required extension" | അഭ്യർത്ഥന പ്രഖ്യാപിച്ചിട്ടില്ല `io.modelcontextprotocol/tasks`. കൈമാറുക `extensions=[TasksClientExtension()]` ലേക്ക് `Client`. പ്രഖ്യാപനം ഓരോ അഭ്യർത്ഥനയ്ക്കുമുള്ളതാണ്; അതിനാൽ ഓരോ ടാസ്‌ക് അഭ്യർത്ഥനയിലും അത് ഉൾപ്പെടുത്തണം. |
| `-32602` "Failed to retrieve task: Task not found" | ഐഡി തെറ്റാണ്, ടാസ്‌ക് മറ്റൊരു വിളിക്കുന്നയാളുടേതാണ്, അല്ലെങ്കിൽ സെർവർ ആരംഭിച്ചത് മറ്റൊരു `--db` ഫയൽ ഉപയോഗിച്ചാണ്. |
| `-32602` "Failed to retrieve task: Task has expired" | ടാസ്‌കിന്റെ 15 മിനിറ്റ് TTL കഴിഞ്ഞു. പുതിയ ടാസ്‌ക് ആരംഭിക്കുക. |
| ഇതോടുകൂടിയ HTTP 400 `-32020` | `Mcp-Name` പൊരുത്തപ്പെടുന്നില്ല `params.taskId`. നിങ്ങൾക്കായി ഹെഡർ സജ്ജമാക്കുന്ന `client.py`ൽ നിന്നുള്ള ടാസ്‌ക് അഭ്യർത്ഥനാ മോഡലുകൾ അയയ്ക്കുക. |
| `UnexpectedClaimedResult` | നിങ്ങൾ വിളിച്ചു `session.call_tool` ഇല്ലാത്ത ഒരു ടാസ്‌ക് ഫലത്തിൽ `allow_claimed=True`. ഉപയോഗിക്കുക `Client.call_tool`, അല്ലെങ്കിൽ കൈമാറുക `allow_claimed=True` ഹാൻഡിൽ സ്വയം കൈകാര്യം ചെയ്യുക. |
| `test_fresh_capture_matches_the_committed_trace` SDK അപ്‌ഗ്രേഡിന് ശേഷം പരാജയപ്പെടുന്നു | ട്രേസ് SDK-യുടെ ക്ലയന്റ് പേരും പതിപ്പും രേഖപ്പെടുത്തുന്നു. ഇത് വീണ്ടും സൃഷ്ടിക്കാൻ `python -W error wire_trace.py` ഉപയോഗിച്ച് മാറ്റങ്ങളുടെ വ്യത്യാസം പരിശോധിക്കുക. |

## ഇത് എന്തിനെ പകരം വയ്ക്കുന്നു

2025-11-25-ലെ സ്പെസിഫിക്കേഷനിൽ പരീക്ഷണാത്മകമായ ഒരു
[ടാസ്‌ക്‌സ് യൂട്ടിലിറ്റി](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
കോർ പ്രോട്ടോക്കോളിൽ ഉണ്ടായിരുന്നു. അത് ഒരു `task` അഭ്യർത്ഥനയിലെ പരാമീറ്ററും, ബ്ലോക്കിംഗ്
`tasks/result` മെതഡും ഉപയോഗിച്ചു; കൂടാതെ `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) മാറ്റി
ടാസ്‌കുകളെ ഈ എക്സ്റ്റൻഷനിലേക്ക് കൊണ്ടുവന്ന് രൂപകൽപ്പനയും മാറ്റി:

- ഓരോ അഭ്യർത്ഥനയ്ക്കും ടാസ്‌ക് തിരികെ നൽകണോ എന്ന് സെർവർ തീരുമാനിക്കുന്നു. ക്ലയന്റ് വെറും
  ഒന്ന് കൈകാര്യം ചെയ്യാൻ കഴിയുമെന്ന് അറിയിക്കുന്നു.
- `tasks/get` അന്തിമ ഫലം നേരിട്ട് തിരികെ നൽകുന്നതിനാൽ `tasks/result`.
- ഒന്നുമില്ല `tasks/list`അതിനാൽ ഒരു കോളർക്കും മറ്റൊരു കോളറുടെ
  ടാസ്‌കുകൾ കണ്ടെത്താനാവില്ല.
- നടന്നുകൊണ്ടിരിക്കുന്ന ഘട്ടത്തിലെ ഇൻപുട്ടിന് `inputRequests` യും `tasks/update`യും ഉപയോഗിക്കുന്നു; അവയുടെ രൂപങ്ങൾ
  ഒന്നിലധികം റൗണ്ട്-ട്രിപ്പ് അഭ്യർത്ഥനകളിലേതുപോലെയാണ്.

ഈ എക്സ്റ്റൻഷൻ പരീക്ഷണാത്മക പതിപ്പുമായി വയർ-അനുയോജ്യമല്ല. പഴയ
ഉദാഹരണങ്ങളോ `tasks/result` അല്ലെങ്കിൽ `tasks/list` നിലവിലെ ഇംപ്ലിമെന്റേഷനിലെ ഉദാഹരണങ്ങളോ
പകർത്തരുത്. ഈ ലാബിലെ സെർവർ രണ്ട് മെതഡുകൾക്കും `-32601` മെതഡ്
കണ്ടെത്തിയില്ല എന്ന് മറുപടി നൽകുന്നു.

ഇവിടെയുള്ള ലാബ്,
[വിപുലമായ പ്രോട്ടോക്കോൾ സവിശേഷതകൾ](../mcp-protocol-features/README.md#logging-and-extensions),
എന്നതിലെ ടാസ്‌ക്‌സ് ഖണ്ഡികയുടെ പ്രായോഗിക തുടർപാഠമാണ്. അതിൽ ടാസ്‌ക്‌സിനെ ഉദ്ദേശ്യപൂർവം പരാമർശിക്കുന്നില്ല. മറ്റ് ബീറ്റാ എക്സ്റ്റൻഷനുകൾക്കായി കാണുക:
[ബീറ്റാ എക്സ്റ്റൻഷനുകൾ](../mcp-beta-extensions/README.md).

## പരിമിതികൾ

ഈ ഭാഗങ്ങൾ പരീക്ഷിച്ചിട്ടില്ല. ഇവയെ **സ്ഥിരീകരിക്കാത്തത്**.

- മറ്റ് ഭാഷകൾ. ഇവിടെ പൈത്തൺ സൊല്യൂഷൻ മാത്രമാണ് രേഖപ്പെടുത്തിയിരിക്കുന്നത്.
- യഥാർത്ഥ OAuth, TLS, നെറ്റ്‌വർക്ക് ലിസണറുകൾ. HTTP ടെസ്റ്റുകൾ ഇൻ-മെമ്മറി
  ASGI ട്രാൻസ്‌പോർട്ടും നിശ്ചിത ഡെമോ ടോക്കണുകളും ഉപയോഗിക്കുന്നു.
- `notifications/tasks` വഴി `subscriptions/listen`ആയി. ഒരു സെർവർ **ചെയ്യാവുന്നതാണ്** പുഷ് ചെയ്യുക
  ഈ രീതിയിൽ ടാസ്‌കിന്റെ നില; എന്നാൽ ഈ ലാബ് പോളിംഗ് മാത്രമേ ചെയ്യുന്നുള്ളൂ.
- ഇതിലും വേഗത്തിൽ പോൾ ചെയ്യുന്ന ക്ലയന്റുകൾക്കുള്ള സെർവർ-വശത്തിലുള്ള നിരക്ക് നിയന്ത്രണം
  `pollIntervalMs`.
- ഉപയോഗിച്ച് റൂട്ടിംഗ് `Mcp-Name` ഒന്നിലധികം സെർവർ ഇൻസ്റ്റൻസുകളിലുടനീളം.
- ഇവയ്ക്കുള്ള `-32601` പ്രതികരണങ്ങളും `tasks/result` യും `tasks/list` പരിശോധിച്ചത്
  ഒരു ടെസ്റ്റ് വഴിയല്ല, മാനുവൽ അഭ്യർത്ഥന വഴിയാണ്.

## ഉറവിടത്തിന്റെ ഉത്ഭവം

- [ടാസ്‌ക്‌സ് എക്സ്റ്റൻഷന്റെ അവലോകനം](https://modelcontextprotocol.io/extensions/tasks/overview)
  യും [എക്സ്റ്റൻഷനുകളുടെ അവലോകനവും](https://modelcontextprotocol.io/extensions/overview),
  ബീറ്റാ ഘട്ടം വ്യക്തമാക്കുന്നു. ഘട്ടങ്ങൾ നിർവചിച്ചിരിക്കുന്നത്
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- ടാസ്‌ക്‌സ് സ്പെസിഫിക്കേഷനും സ്കീമയും, പിൻ ചെയ്തിരിക്കുന്നത് `modelcontextprotocol/ext-tasks`
  കമ്മിറ്റിലേക്ക് `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  കൂടാതെ
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: ടാസ്‌ക്‌സ് എക്സ്റ്റൻഷൻ](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  കൂടാതെ [SEP-2133: എക്സ്റ്റൻഷനുകൾ](https://modelcontextprotocol.io/seps/2133-extensions).
- കോർ 2026-07-28 പേജുകൾ:
  [എക്സ്റ്റൻഷൻ ചർച്ചാനിർണ്ണയം](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [പിശക് കോഡുകൾ](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  കൂടാതെ [Streamable HTTP സെർവർ സാധൂകരണം](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (ഇൻസ്റ്റാൾ ചെയ്ത വീൽ): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` കൈകാര്യം ചെയ്യൽ),
  `mcp/server/request_state.py` (`authenticated_principal`)കൂടാതെ
  `mcp_types/_types.py` (2025-11-25 പതിപ്പിൽ മാത്രമുള്ള ടാസ്‌ക് തരങ്ങൾ).

തിരികെ പോകുക: [മൊഡ്യൂൾ പഠനപാത](../README.md#lessons-and-sample-projects).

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