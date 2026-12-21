# MCP വഴി തത്സമയ ഡാറ്റ പ്രോസസ് ചെയ്യുക

> ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP സ്പെസിഫിക്കേഷൻ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

പ്രവർത്തിപ്പിക്കാവുന്ന ഉദാഹരണങ്ങൾ Python ഉപയോഗിക്കുന്നു **3.13.17** ഒപ്പം `mcp` **2.3.0** ൽ നിന്നുള്ള
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**ഘട്ടം 5 · വിപുലമായത് · ഏകദേശ സമയം 60–120 മിനിറ്റ്**, സജ്ജീകരണം, ഡൗൺലോഡുകൾ,
ക്ലൗഡ് പ്രൊവിഷനിംഗ് എന്നിവ ഒഴികെ. പൂർത്തിയാക്കുക [മൊഡ്യൂൾ 09](../../09-CaseStudy/README.md)
കൂടാതെ തയ്യാറാക്കുക [പ്രാദേശിക പരീക്ഷണ പരിസ്ഥിതി](../README.md#run-and-validate).
ആപ്ലിക്കേഷനുകൾക്കിടയിൽ ഇവന്റുകൾ സ്വീകരിക്കുകയും വിതരണം ചെയ്യുകയും ചെയ്യുന്ന സേവനമാണ് ബ്രോക്കർ.
ഉപഭോക്താക്കൾ സന്ദേശങ്ങൾ എങ്ങനെ പങ്കിടുകയും അംഗീകരിക്കുകയും ചെയ്യുന്നു എന്ന് Pulsar സബ്സ്ക്രിപ്ഷൻ നിർവചിക്കുന്നു.
സെർവർ-സെന്റ് ഇവന്റുകൾ (SSE) HTTP വഴി സെർവറിന് ഇവന്റുകൾ അയക്കാനുള്ള ഒരു മാർഗമാണ്.

## പഠന ലക്ഷ്യങ്ങൾ

- ബ്രോക്കർ ഡാറ്റാ സ്ട്രീമിംഗും MCP പ്രതികരണ സ്ട്രീമിംഗും തമ്മിൽ വേർതിരിച്ചറിയുക.
- അഭ്യർത്ഥന-പരിധിയിലുള്ള പുരോഗതിയോടെ നിശ്ചിത ഇവന്റ് ബാച്ച് പ്രോസസ് ചെയ്യുക.
- ബാക്ക്‌പ്രഷർ, റദ്ദാക്കൽ, ക്രമം, റീപ്ലേ നയങ്ങൾ പ്രയോഗിക്കുക.
- ടാസ്‌ക് ഹാൻഡിൽ, സബ്സ്ക്രിപ്ഷൻ, അഭ്യർത്ഥന പുരോഗതി എന്നിവയിൽ ഒന്ന് തിരഞ്ഞെടുക്കുക, കൂടാതെ
  ഓരോന്നിന്റെയും പരാജയത്തിൽ നിന്ന് വീണ്ടെടുക്കുക.
- Kafka/ഇന്ററോപ്പറബിൾ MCP എൻഡ്‌പോയിന്റിന് പിന്നിൽ Pulsar ഇന്റഗ്രേഷൻ രൂപകൽപ്പന ചെയ്യുക.

## ഉദാഹരണം പ്രവർത്തിപ്പിക്കുക

ആരംഭിക്കുക `stream_observations` എന്നതിൽ
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). ഇത് 1-10
കൃത്രിമ നിരീക്ഷണങ്ങൾ പ്രോസസ് ചെയ്യുകയും ഓരോന്നിനുശേഷവും പുരോഗതി അറിയിക്കുകയും അന്തിമ
ഘടനാപരമായ ഫലം നൽകുകയും ചെയ്യുന്നു. കൃത്രിമ മൂല്യങ്ങൾ വ്യക്തമായി നിർവചിച്ച ടെസ്റ്റ് ഫിക്‌ചറുകളാണ്; ബ്രോക്കർ പരാജയപ്പെടുമ്പോഴുള്ള
പ്രൊഡക്ഷൻ ഫാൾബാക്കല്ല.

ഇതിൽ നിന്ന് `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

ഔദ്യോഗിക SDK വഴി ടെസ്റ്റ് കോൾ ചെയ്യുകയും നിരീക്ഷണങ്ങളുടെ ക്രമവും മൂന്ന്
പുരോഗതി അപ്‌ഡേറ്റുകളും പരിശോധിക്കുകയും അന്തിമ `resultType: "complete"`.
ക്ലയന്റ് ഔട്ട്‌പുട്ടിൽ, മൂന്ന് നിരീക്ഷണങ്ങളും
ക്രമ മൂല്യങ്ങളും `0`, `1`, കൂടാതെ `2`ഉൾക്കൊള്ളുന്ന ഫലം നോക്കുക. Python ഇറക്കുമതി പരാജയപ്പെടുകയാണെങ്കിൽ, സജീവമാക്കുക
പരിസ്ഥിതി [മൊഡ്യൂൾ സജ്ജീകരണത്തിൽ നിന്ന്](../README.md#run-and-validate).
ദി [ക്യൂ അഡാപ്റ്റർ](../../../../05-AdvancedTopics/samples/queue_transport.py) പരിമിതമായ
ഒരു-സന്ദേശ ക്യൂകളും നിർണിത ട്രാൻസ്‌പോർട്ട് ക്ലീൻഅപ്പും പ്രദർശിപ്പിക്കുന്നു.

## മൂന്ന് വ്യത്യസ്ത സ്ട്രീമുകൾ

| സ്ട്രീം | ഉദ്ദേശ്യം | ആയുസ്സ് |
| --- | --- | --- |
| ബ്രോക്കർ വിഷയം | സ്ഥിരമായ ഇവന്റുകളും ചെക്ക്‌പോയിന്റുകളും | MCP-യിൽ നിന്ന് സ്വതന്ത്രം |
| ടൂൾ പ്രതികരണ/പുരോഗതി | ഒരു പ്രവർത്തനത്തിനായുള്ള ജോലി റിപ്പോർട്ട് ചെയ്യുക | ആ അഭ്യർത്ഥന |
| `subscriptions/listen` | തിരഞ്ഞെടുത്ത മാറ്റ അറിയിപ്പുകൾ | ഒരു POST സ്ട്രീം |

MCP റിസോഴ്‌സ്-മാറ്റ അറിയിപ്പുകളായി യാദൃച്ഛിക ടെലിമെട്രി അയക്കരുത്; ഒരു ടൂൾ അഭ്യർത്ഥനയെ
പൊതുവായ ബ്രോക്കർ സബ്സ്ക്രിപ്ഷനായി അനന്തമായി തുറന്നുവെക്കുകയും അരുത്. പരിധിയുള്ള
അന്വേഷണങ്ങൾ, സ്നാപ്പ്ഷോട്ടുകൾ, അല്ലെങ്കിൽ സെർവർ സൃഷ്ടിച്ച കർസർ ഹാൻഡിലുകൾ എന്നിവ ആപ്ലിക്കേഷന് അനുയോജ്യമായി പുറത്തുകൊടുക്കുക.
ഹാൻഡിലുകൾ കാലഹരണപ്പെടുകയും റദ്ദാക്കാനാകുകയും വേണം; ഓരോ ഉപയോഗത്തിലും അനുമതി പരിശോധിക്കണം.

MCP-യിൽ കണക്ഷൻ മുഴുവനിലേക്കുള്ള ഇനിഷ്യലൈസേഷനോ പ്രോട്ടോക്കോൾ സെഷനോ ഇല്ല. തകരാറിലായ
പ്രതികരണ സ്ട്രീം അതിലെ പുരോഗമിച്ചുകൊണ്ടിരിക്കുന്ന അഭ്യർത്ഥന നഷ്ടപ്പെടുത്തും; നിലവിലെ Streamable HTTP
SSE ഇവന്റ് ഐഡികൾ വഴിയോ `Last-Event-ID`വഴിയോ പുനരാരംഭിക്കുന്നില്ല. ഒരു ആപ്ലിക്കേഷൻ കർസറിന്
മനഃപൂർവമായ റീപ്ലേ പിന്തുണയ്ക്കാനാകും; എന്നാൽ അത് ട്രാൻസ്‌പോർട്ട് പുനരാരംഭിക്കലല്ല.

## പിന്നീട് വീണ്ടും ചോദിക്കുക, മാറുമ്പോൾ അറിയിക്കുക, അല്ലെങ്കിൽ പുരോഗതി അറിയിക്കുക

ഒരു ക്ലയന്റിന് മറുപടിക്കായി കാത്തിരിക്കാനാകാത്തപ്പോൾ, അത് മൂന്ന്
ചോദ്യങ്ങളിൽ ഒന്നാണ് ചോദിക്കുന്നത്. MCP 2026-07-28 ഓരോന്നിനും വ്യത്യസ്ത സംവിധാനത്തിലൂടെ മറുപടി നൽകുന്നു; ഓരോന്നും
വ്യത്യസ്തമായാണ് പരാജയപ്പെടുന്നത്. നിങ്ങൾ ചോദിക്കുന്ന ചോദ്യത്തെ അടിസ്ഥാനമാക്കി തിരഞ്ഞെടുക്കുക;
“സ്ട്രീമിംഗ്” എന്ന വാക്കിനെ അടിസ്ഥാനമാക്കിയല്ല:

| രീതി | MCP സംവിധാനം | ഉപയോഗിക്കുന്ന സ്ട്രീം | ആരാണ് ആരംഭിക്കുന്നത് | പരാജയമുണ്ടായാൽ എന്ത് സംഭവിക്കുന്നു | ക്ലയന്റ് അടുത്തതായി എന്ത് ചെയ്യുന്നു | ലാബ് |
| --- | --- | --- | --- | --- | --- | --- |
| **പിന്നീട് വീണ്ടും ചോദിക്കുക** | Tasks എക്സ്റ്റൻഷൻ, `io.modelcontextprotocol/tasks`. ഇത് നിങ്ങൾ പ്രത്യേകം സ്വീകരിക്കേണ്ട ബീറ്റ എക്സ്റ്റൻഷനാണ്; കോർ പ്രോട്ടോക്കോളിന്റെ ഭാഗമല്ല. ഒരു കോൾ ടാസ്‌ക് ഹാൻഡിൽ നൽകും; തുടർന്ന് നിങ്ങൾ ഉപയോഗിക്കുന്നത് `tasks/get`, `tasks/update`, കൂടാതെ `tasks/cancel`. | തുറന്നുവെച്ച സ്ട്രീമൊന്നുമില്ല. ഓരോ പോളും സ്വന്തം പ്രതികരണമുള്ള ഹ്രസ്വ അഭ്യർത്ഥനയാണ്. | ക്ലയന്റ് എക്സ്റ്റൻഷൻ പ്രഖ്യാപിക്കുന്നു. ഓരോ അഭ്യർത്ഥനയ്ക്കും ഹാൻഡിൽ നൽകണമോ എന്ന് സെർവർ തീരുമാനിക്കുന്നു. | മറ്റൊരു കോളറുടെ `tasks/get` ആകുന്നു `-32602`. ഒരു `tasks/cancel` ടാസ്‌ക് ഇപ്പോഴും `working`. | ആയിരിക്കുമ്പോൾ അംഗീകരിക്കപ്പെടുന്നു. ടാസ്‌ക് ID സ്ഥിരമായ സംഭരണത്തിൽ സൂക്ഷിച്ച്, ടാസ്‌ക് അന്തിമ നിലയിലെത്തുന്നതുവരെ `pollIntervalMs` ഇടവേളകളിൽ പോൾ ചെയ്യുക. | [Tasks ലാബ്](../mcp-tasks/README.md#run-the-lab) |
| **കാറ്റലോഗ് മാറുമ്പോൾ അറിയിക്കുക** | കോർ `subscriptions/listen`, ഉദാഹരണത്തിന് `toolsListChanged` അല്ലെങ്കിൽ `resourceSubscriptions`പോലുള്ള ഫിൽട്ടറുകൾ, ഒരു അംഗീകാരം, സബ്സ്ക്രിപ്ഷൻ ID ചേർത്ത അറിയിപ്പുകൾ എന്നിവയോടെ. | ലിസൻ അഭ്യർത്ഥനയുടെ സ്വന്തം ദീർഘകാല പ്രതികരണ സ്ട്രീം. | ക്ലയന്റ്, ആവശ്യമായ അറിയിപ്പ് തരങ്ങൾ വ്യക്തമാക്കിക്കൊണ്ട്. | സ്ട്രീം അവസാനിക്കുന്നത് `subscriptions/listen` ഫലമില്ലാതെയാണ്. സ്ട്രീം നിലച്ചിരിക്കുമ്പോൾ ഉണ്ടായ മാറ്റം വീണ്ടും പ്ലേ ചെയ്യപ്പെടില്ല. | പുതിയ അഭ്യർത്ഥന ID ഉപയോഗിച്ച് വീണ്ടും ലിസൻ ചെയ്യുക; പുതിയ അംഗീകാരം കാത്ത ശേഷം ആശ്രയിക്കുന്ന ഡാറ്റ വീണ്ടും വായിക്കുക. | [സബ്സ്ക്രിപ്ഷൻസ് ലാബ്](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **ഈ അഭ്യർത്ഥനയുടെ പുരോഗതി അറിയിക്കുക** | കോർ `notifications/progress`, അഭ്യർത്ഥന അയച്ച `progressToken` ഉപയോഗിച്ച് പൊരുത്തപ്പെടുത്തിയത് `_meta`. | ആ ഒറ്റ അഭ്യർത്ഥനയുടെ പ്രതികരണ സ്ട്രീം. | ക്ലയന്റ്, ഒരു `progressToken`അയച്ചുകൊണ്ട്. റിപ്പോർട്ട് ചെയ്യണമോ എന്ന് സെർവർ തീരുമാനിക്കുന്നു. | 2-ൽ 2 പുരോഗതി എത്തിയശേഷം മറുപടി നഷ്ടപ്പെടുന്നു. സ്ട്രീം പുനരാരംഭിക്കാനോ മറുപടി വീണ്ടും കൈമാറാനോ ഒന്നുമില്ല. | ഫലം അറിയാൻ വീണ്ടും വായിക്കുക, അല്ലെങ്കിൽ പുതിയ അഭ്യർത്ഥന ID ഉപയോഗിച്ച് പുതിയ അഭ്യർത്ഥന അയക്കുക. എഴുത്ത് പ്രവർത്തനത്തിന് үйл ажиллагаാ കീ അയക്കുക. | [സബ്സ്ക്രിപ്ഷൻസ് ലാബ്, കോൾ സ്ട്രീം](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

ഇവയെ ഒരുമിച്ച് ഉപയോഗിക്കാം. സബ്സ്ക്രിപ്ഷൻസ് ലാബ് ലിസൻ സ്ട്രീം തുറന്നുവെക്കുമ്പോൾ
പുരോഗതി റിപ്പോർട്ട് ചെയ്യുന്ന ഒരു ടൂൾ വിളിക്കുന്നു; ക്ലയന്റ് ഇവ രണ്ടും
വേർതിരിക്കുന്നത് `subscriptionId` യും `progressToken`.

### ട്രേസുകൾ പകർത്തി പരിശോധിക്കുക

താഴെയുള്ള ഓരോ പരാജയ ട്രേസും ലാബുകളുടെ സ്വന്തം സെർവർ കോഡിന്റെ യഥാർത്ഥ പ്രവർത്തനത്തിൽ നിന്നുള്ളതാണ്;
കൈകൊണ്ട് എഴുതിയ ഉദാഹരണമല്ല. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) ഓടിക്കുന്നു
ഓരോ സാഹചര്യം വേറിട്ട Python പ്രോസസ്സിൽ, എല്ലാ സന്ദേശങ്ങളും രേഖപ്പെടുത്തുകയും ഒരു പരാജയം സൃഷ്ടിക്കുകയും ചെയ്യുന്നു. ഇതിൽ നിന്ന്
ഓടിക്കുക: `05-AdvancedTopics/mcp-realtimestreaming/traces`ഇത്

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` രണ്ട് ലാബുകളും വീണ്ടും പ്രവർത്തിപ്പിച്ച് പുതിയ ക്യാപ്ചർ സംരക്ഷിച്ച
ഫിക്‌ചറുകളുമായി താരതമ്യം ചെയ്യുന്നു. ഇത് പ്രിന്റ് ചെയ്യുന്നത് `Checked 3 fixtures: a fresh capture of each lab matches.`
സ്ക്രിപ്റ്റ് പ്രവർത്തിപ്പിക്കുമ്പോൾ `--check` ഉപയോഗിക്കാതിരിക്കുക; ലാബിൽ മാറ്റം വന്നാൽ ഫിക്‌ചറുകൾ പുനരെഴുതാൻ മാത്രം ഇത് ഉപയോഗിക്കുക.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) സംരക്ഷിച്ച ഫിക്‌ചറുകൾ മാത്രം വായിക്കുന്നു; അതിനാൽ
നെറ്റ്‌വർക്ക് ആവശ്യമില്ല. ഇത് അവസാനിക്കുന്നത് `Ran 19 tests` ഉം `OK`ഉം ഉപയോഗിച്ചാണ്; ഓരോ ടെസ്റ്റിനും
പരിശോധിക്കുന്ന അവകാശവാദത്തിന്റെ പേരാണ് നൽകിയിരിക്കുന്നത്, ഉദാഹരണത്തിന്
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

ഓരോ ഉദ്ധരണിയും ഓരോ സന്ദേശത്തിനും ഒരു വരിയായി ചുരുക്കിയിരിക്കുന്നു:

- `->` ക്ലയന്റിൽ നിന്ന് സെർവറിലേക്കുള്ളതാണ്, `<-` സെർവറിൽ നിന്ന് ക്ലയന്റിലേക്കുള്ളതാണ്, `XX` ടെസ്റ്റ് റിലേ ഉപേക്ഷിച്ച സെർവർ
  സന്ദേശമാണ്.
- `#` വരികൾ ക്ലയന്റ് ആപ്പ് കണ്ടതോ ലാബ് നടത്തിയ ഒരു ഘട്ടമോ കാണിക്കുന്നു.
- ഉദ്ധരണികളിൽ നിന്ന് ഒഴിവാക്കിയിരിക്കുന്നത് `jsonrpc`, ഓരോ അഭ്യർത്ഥനയുടെയും `_meta` (പ്രോട്ടോക്കോൾ പതിപ്പ്,
  ക്ലയന്റ് വിവരവും കഴിവുകളും), കാഷെ സൂചനകൾ, TTL-കൾ, ടാസ്‌ക് ടൈംസ്റ്റാമ്പുകൾ,
  `isError: false`, ഉള്ളടക്ക `type`, കൂടാതെ റിസോഴ്‌സിന്റെ `uri` യും `mimeType` യും
  വായനാ ഫലങ്ങളിൽ നിന്നുള്ളവയാണ്. അവ `server/discover` യും `tools/list`
  വിനിമയങ്ങളും ഒഴിവാക്കുന്നു. അവയിൽ നിലനിർത്തുന്നത് `progressToken` യും സബ്സ്ക്രിപ്ഷൻ ID-യുമാണ്. ഫിക്‌ചറുകളിൽ
  എല്ലാ സന്ദേശങ്ങളുമുണ്ട്; കൂടാതെ `test_readme_excerpts_come_from_the_fixtures`
  ഓരോ ഉദ്ധരണി വരിയും അവയുമായി പരിശോധിക്കുന്നു.

### പരാജയ ട്രേസ്: പിന്നീട് വീണ്ടും ചോദിക്കുക

ഉറവിടം: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
യിൽ നിന്ന് പകർത്തിയത് [Python Tasks ലാബ്](../mcp-tasks/solution/python/README.md)
മെമ്മറിയിലുള്ള Streamable HTTP വഴി. ഓരോ `->` യും `<-` ജോടിയും ഒരു POST-ഉം അതിന്റെ
HTTP പ്രതികരണവുമാണ്. Alice-ഉം Bob-ഉം വ്യത്യസ്ത ബെയറർ ടോക്കണുകളുള്ള വ്യത്യസ്ത ക്ലയന്റുകളാണ്; അതിനാൽ
ഓരോരുത്തരും അഭ്യർത്ഥന ID 1-ൽ തുടങ്ങുന്നു; `server/discover`. `<taskId>`
ക്രമരഹിത ടാസ്‌ക് ID മാറ്റിസ്ഥാപിക്കുന്നു; ഫിക്‌ചറിൽ ഒരിക്കലും രേഖപ്പെടുത്താത്തത് `Authorization`
ഹെഡറാണ്.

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

**ഇത് കാണിക്കുന്നത്:** ടാസ്‌ക് ഹാൻഡിൽ ഒരു ക്രെഡൻഷ്യലല്ല; റദ്ദാക്കൽ
അംഗീകാരം എന്നത് ജോലി അവസാനിച്ചു എന്നുമല്ല. Bob-നെ നിരസിക്കുന്നു; Alice-ന്റെ ടാസ്‌ക്
തുടരുന്നു `working` പിന്നീടുള്ള പോളിൽ `cancelled`.

ആകുന്നതായി കാണുന്നതുവരെ. ഒരു `tasks/get` മറുപടിയിൽ, `resultType: "complete"` മറുപടിയെ തന്നെയാണ് വിവരിക്കുന്നത്;
ഉം `status` ടാസ്‌കിനെ വിവരിക്കുന്നു. ഈ നിയമങ്ങൾ വരുന്നത്
[Tasks സ്പെസിഫിക്കേഷനിൽ നിന്നാണ്](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [ടാസ്‌ക് റദ്ദാക്കൽ](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  “വിജയകരമായാൽ, സെർവർ **MUST** ശൂന്യമായ
  ഫലത്തോടെ അഭ്യർത്ഥന അംഗീകരിക്കണം.” ടാസ്‌കിന്റെ ദൃശ്യമാകുന്ന നില "**MAY** ആയിത്തന്നെ തുടരാം `working` (അല്ലെങ്കിൽ മറ്റേതെങ്കിലും
  അന്തിമമല്ലാത്ത നിലയിൽ) അംഗീകാരത്തിനു ശേഷവും.” “റദ്ദാക്കൽ
  **സഹകരണപരമാണ്**: അഭ്യർത്ഥന ഉദ്ദേശ്യം അറിയിക്കുന്നു; അത് എപ്പോൾ, എങ്ങനെ അംഗീകരിക്കണമെന്ന് സെർവർ തീരുമാനിക്കുന്നു
  .”
- [സുരക്ഷാ പരിഗണനകൾ](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  “സെർവറുകൾ **MUST** ഓരോ ടാസ്‌ക്-ബന്ധപ്പെട്ട അഭ്യർത്ഥനയിലും ക്ലയന്റിന് ഒരു
  ടാസ്‌ക് ആക്‌സസ് ചെയ്യാനുള്ള അനുമതിയുണ്ടെന്ന് ഉറപ്പാക്കാൻ പ്രാമാണീകരണവും അനുമതി പരിശോധനകളും
  നടത്തണം.”
- [ടാസ്‌ക് പോളിംഗ്](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  “ക്ലയന്റുകൾ **SHOULD** ക്രാഷ് അല്ലെങ്കിൽ പുനരാരംഭിക്കൽ കഴിഞ്ഞും പോളിംഗ്
  തുടരാനാകുന്നതിന് ടാസ്‌ക് ID-കൾ സ്ഥിരമായ സംഭരണത്തിൽ സൂക്ഷിക്കണം.”

“അസാധുവായതോ നിലവിലില്ലാത്തതോ ആയ `taskId`” എന്നതിനായി, സ്പെസിഫിക്കേഷനിലെ
[പ്രോട്ടോക്കോൾ പിശകുകൾ](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
പറയുന്നത്: “സെർവറുകൾ **MUST** ഈ പിശക് മടക്കിനൽകണം `tasks/get`”, അതായത് `-32602`. മറ്റൊരു കോളറുടെ ടാസ്‌കിനായി പിശക് സ്പെസിഫിക്കേഷൻ നിർവചിക്കുന്നില്ല. അതേ
മടക്കിനൽകുന്നത് ലാബിന്റെ
`-32602` രീതിയാണ്
[; അതിനാൽ കോളറിന് മറ്റൊരാളുടെ ടാസ്‌ക് ഉണ്ടോ എന്ന്](../mcp-tasks/README.md#practice-in-this-lab)മനസ്സിലാക്കാനാകില്ല. കൂടാതെ, ക്ലയന്റ്
വിളിച്ചുകഴിഞ്ഞാൽ പോളിംഗ് നിർത്താമെന്നും സ്പെസിഫിക്കേഷൻ അനുവദിക്കുന്നു. ഫലം നിങ്ങൾക്ക് പ്രധാനമാണെങ്കിൽ,
വിളിച്ചശേഷവും `tasks/cancel`പോളിംഗ് തുടരുക: ജോലി
ആയി പൂർത്തിയായേക്കാം. `completed`.

### പരാജയ ട്രേസ്: കാറ്റലോഗ് മാറുമ്പോൾ അറിയിക്കുക

ഉറവിടം:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
ഇതിൽ നിന്ന് പകർത്തിയത് [subscriptions ലാബ്](../../03-GettingStarted/19-subscriptions/README.md)
ഔദ്യോഗിക SDK-യുടെ മെമ്മറിയിലുള്ള സ്ട്രീമുകളിലൂടെ; അവ
stdio-യിലെ അതേ സന്ദേശങ്ങളാണ് കൈമാറുന്നത്. `A`, `writer`, കൂടാതെ `B` ഒരേ സെർവറിലേക്കുള്ള മൂന്ന് ക്ലയന്റ് കണക്ഷനുകളും
ഒരു ബോർഡുമാണ്. അഭ്യർത്ഥന ID-കൾ SDK-യുടേതാണ്; ഒന്നും മറച്ചിട്ടില്ല.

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

**ഇത് കാണിക്കുന്നത്:** പുതിയ ലിസൻ സ്ട്രീമിന് പുതിയ ID-യും പുതിയ
അംഗീകാരവും ലഭിക്കുന്നു; എന്നാൽ നഷ്ടപ്പെട്ട മാറ്റം ലഭിക്കുന്നില്ല. ക്ലയന്റിന്
`Missed during disconnect` ബോർഡ് വീണ്ടും വായിച്ചാൽ മാത്രമേ അറിയാനാകൂ; അതിൽ
റിവിഷൻ 0-ൽ നിന്ന് റിവിഷൻ 1-ലേക്ക് മാറിയിരുന്നു.

ഈ നിയമങ്ങൾ വരുന്നത്
[Subscriptions](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
പേജിൽ നിന്നാണ്:

- [അംഗീകാരം](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  “സെർവർ **MUST** അയക്കണം `notifications/subscriptions/acknowledged` ആയി, സബ്സ്ക്രിപ്ഷന്റെ ID വഹിക്കുന്ന ആദ്യ സന്ദേശം
  ൽ `_meta` അയക്കണം
  `io.modelcontextprotocol/subscriptionId`".
- [സുഗമമായ അടച്ചുപൂട്ടൽ](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  പൂർത്തീകരണ ഫലമില്ലാതെ അടയുന്ന ട്രാൻസ്‌പോർട്ട് “ഒരു
  അപ്രതീക്ഷിത വിച്ഛേദത്തെ സൂചിപ്പിക്കുന്നു; ക്ലയന്റ് ഇത് **MAY** ഇങ്ങനെ കണക്കാക്കാം:
  വീണ്ടും കണക്റ്റ് ചെയ്യാനുള്ള പ്രേരകമായി.” stdio-യിൽ, “ക്ലയന്റ് **MUST** വീണ്ടും അയക്കണം `subscriptions/listen` ഇതിനായി
  സബ്സ്ക്രിപ്ഷനുകൾ പുനഃസ്ഥാപിക്കുക — പുനഃകണക്ഷനുകൾക്കിടയിൽ സെർവർ സബ്സ്ക്രിപ്ഷൻ നില സൂക്ഷിക്കുന്നില്ല
  .”

പുതിയ സ്ട്രീമിൽ നഷ്ടപ്പെട്ട മാറ്റം വീണ്ടും കൈമാറില്ല; അതിനാൽ
പുതിയ അംഗീകാരത്തിനുശേഷം വീണ്ടും വായിക്കുന്നതിലൂടെയാണ് ക്ലയന്റ് പുതുക്കുന്നത്. ലാബ് ഒരു
റിസോഴ്‌സിന്റെ അപ്‌ഡേറ്റുകളാണ് സബ്സ്ക്രൈബ് ചെയ്യുന്നത്. അതിന്റെ `toolsListChanged`, `promptsListChanged`യും
`resourcesListChanged` ഫിൽട്ടറുകളും അതേ ലിസൻ സ്ട്രീം, അംഗീകാരം,
വീണ്ടെടുക്കൽ എന്നിവ ഉപയോഗിക്കുന്നു; എന്നാൽ ഈ ട്രേസ് അവ പരിശോധിക്കുന്നില്ല.

### പരാജയ ട്രേസ്: ഈ അഭ്യർത്ഥനയുടെ പുരോഗതി അറിയിക്കുക

ഉറവിടം: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
ഇതിൽ നിന്ന് പകർത്തിയത് `import_tasks` യും `add_task` ടൂളുകളും ഉപയോഗിക്കുന്ന subscriptions ലാബിൽ നിന്ന്
അതേ മെമ്മറിയിലുള്ള സ്ട്രീമുകളിലൂടെ. കണക്ഷൻ `C` ഇതിനകം ലിസൻ സ്ട്രീം തുറന്നിട്ടുണ്ട്. റിലേ രണ്ട് മറുപടികൾ ഉപേക്ഷിക്കുന്നു:
`listen-1` ഫലം, `import_tasks` രണ്ട് പുരോഗതി അറിയിപ്പുകൾക്കുശേഷമുള്ളത്; കൂടാതെ കീ ചേർത്ത
ന്റെ മറുപടിയും. SDK-യുടെ `add_task`ഒരു-സെക്കൻഡ് സമയപരിധി
പിന്നീട് റിപ്പോർട്ട് ചെയ്യുന്നു `-32001`.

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

**ഇത് കാണിക്കുന്നത്:** പുരോഗതി 2-ൽ 2-ൽ എത്തിയെങ്കിലും മറുപടി എത്തിയില്ല; അതിനാൽ
പുരോഗതി അറിയിപ്പ് ക്ലയന്റിനോട് ജോലി നടക്കുകയാണെന്ന് പറഞ്ഞു; അത് എങ്ങനെ അവസാനിച്ചുവെന്ന് പറഞ്ഞില്ല. ക്ലയന്റ്
വായിച്ചാണ് ഇംപോർട്ടിന്റെ ഫലം അറിയുന്നത്; എഴുതൽ പുതിയൊരു അഭ്യർത്ഥനയായി വീണ്ടും ശ്രമിക്കുന്നു
(ID 3 അല്ല, ID 4) അതേ ഓപ്പറേഷൻ കീ ഉപയോഗിച്ച്; സെർവർ അത് പ്രയോഗിക്കില്ല
രണ്ടുതവണ.

ഈ നിയമങ്ങൾ സ്പെസിഫിക്കേഷനിൽ നിന്നുള്ളവയാണ്:

- [ചേഞ്ച്‌ലോഗ്, പ്രധാന മാറ്റം 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  “ഇതുപോലുള്ള അഭ്യർത്ഥന-പരിധിയിലുള്ള അറിയിപ്പുകൾ `notifications/progress` ഉം
  `notifications/message` യും ബന്ധപ്പെട്ട
  അഭ്യർത്ഥനയുടെ റെസ്പോൺസ് സ്ട്രീമിലൂടെയാണ് തുടർന്നും വരുന്നത്; അതിന്റെ `subscriptions/listen` സ്ട്രീമിലൂടെയല്ല.”
- [ചേഞ്ച്‌ലോഗ്, പ്രധാന മാറ്റം 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  “തകരാറിലായ റെസ്പോൺസ് സ്ട്രീം നടന്നു കൊണ്ടിരിക്കുന്ന അഭ്യർത്ഥന നഷ്ടപ്പെടുത്തും; ക്ലയന്റുകൾ **നിർബന്ധമായും**
  പുതിയൊരു അഭ്യർത്ഥന ID ഉപയോഗിച്ച് അത് പുതിയ അഭ്യർത്ഥനയായി വീണ്ടും അയയ്ക്കണം.”
- [പുരോഗതി](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  “പുരോഗതി അറിയിപ്പുകൾ **നിർബന്ധമായും** പൂർത്തിയായശേഷം നിർത്തണം.”
- [റദ്ദാക്കൽ](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  stdio-യിൽ, “ക്ലയന്റ് **നിർബന്ധമായും** ഒരു `notifications/cancelled`
  അഭ്യർത്ഥന ID-യെ പരാമർശിക്കുന്ന അറിയിപ്പ് അയയ്ക്കണം.” Streamable HTTP-യിൽ, “
  SSE റെസ്പോൺസ് സ്ട്രീം അടയ്ക്കുന്നതാണ് റദ്ദാക്കൽ സിഗ്നൽ.”

stdio-യിലെന്നപോലെ ഈ ഇൻ-മെമ്മറി സ്ട്രീമുകളിലും, ലിസൺ അപ്‌ഡേറ്റും പുരോഗതിയും
ഒരേ ചാനൽ പങ്കിടുന്നു; `subscriptionId` കൂടാതെ `progressToken` അവയെ വേർതിരിച്ച് സൂക്ഷിക്കുന്നു.
Streamable HTTP-യിൽ, പുരോഗതി `tools/call` POST-ന്റെ സ്വന്തം SSE
റെസ്പോൺസ് സ്ട്രീമിലൂടെയായിരിക്കും സഞ്ചരിക്കുക. `-32001` ഇത് Python SDK-യുടെ ടൈംഔട്ട് കോഡാണ്; സ്പെസിഫിക്കേഷനിലെ പിശകല്ല:
ചേഞ്ച്‌ലോഗ് `-32000` എന്നതിനെ `-32019` ഇംപ്ലിമെന്റേഷൻ നിർവചിക്കുന്നതായാണ് വിട്ടിരിക്കുന്നത്. ഈ
`operation_key` ആർഗ്യുമെന്റ് ലാബിന്റെ എൻജിനീയറിങ് രീതിയാണ്; പ്രോട്ടോക്കോൾ സവിശേഷതയല്ല
; കാണുക [വിശ്വാസ്യതാ സൈഡ്‌കാറുകൾ](../../08-BestPractices/reliability-sidecars/README.md).

## ഒരു ടൂളിന് പിന്നിൽ Kafka അല്ലെങ്കിൽ Pulsar ബന്ധിപ്പിക്കുക

സ്റ്റാൻഡേർഡ് MCP സെർവറിനെ പൊതു ഇന്റർഫേസായി നിലനിർത്തി, ഉള്ളിൽ ഒരു ബ്രോക്കർ
കൺസ്യൂമർ ഉപയോഗിക്കുക. Kafka-യ്ക്ക്, topic/partition authorization,
consumer-group ഉടമസ്ഥത, offset commits, duplicate കൈകാര്യം ചെയ്യൽ എന്നിവ നിർവചിക്കുക. Pulsar-യ്ക്ക്,
subscription തരം, acknowledgements, negative acknowledgements, redelivery നയം എന്നിവ
നിർവചിക്കുക. അനുവദനീയ പട്ടികയിൽ നിന്ന് രക്ഷപ്പെടാൻ മോഡൽ നൽകിയ topic അല്ലെങ്കിൽ subscription
ഉപയോഗിക്കരുത്.

ആന്തരിക ക്യൂകൾക്ക് പരിധി നിശ്ചയിച്ച്, പരിധിയില്ലാത്ത മെമ്മറി ഉപയോഗിക്കുന്നതിനുപകരം ബാക്ക്‌പ്രഷർ ഉപയോഗിക്കുക.
ഡെഡ്‌ലൈനുകളും റദ്ദാക്കലും കൈമാറി, ലൈഫ്‌സൈക്കിൾ
ക്ലീൻഅപ്പിൽ കൺസ്യൂമറുകൾ അടയ്ക്കുക. സന്ദേശം ലഭിച്ചതിന്റെ സ്ഥിരീകരണവും വിജയകരമായ പ്രോസസ്സിങ്ങിന്റെ സ്ഥിരീകരണവും വേർതിരിക്കുക.
നിങ്ങളുടെ ആപ്ലിക്കേഷന്റെ ഇൻവേറിയന്റ് പാലിച്ചതിനുശേഷം മാത്രം സുരക്ഷിതമായ ചെക്ക്‌പോയിന്റ് രേഖപ്പെടുത്തുക.
MCP-യോ ബ്രോക്കറോ സൈഡ് ഇഫക്റ്റ് സ്വയമേവ കൃത്യമായി ഒരിക്കൽ മാത്രം സംഭവിക്കുന്നതാക്കുന്നില്ല.

IoT-ക്കായി, ഇവന്റ് സമയം ഉപയോഗിക്കുകയും വൈകിയെത്തുന്ന റീഡിങ്ങുകൾ അനുവദിക്കുകയും ചെയ്യുക. സാമ്പത്തികമോ പ്രവർത്തനപരമോ ആയ
തീരുമാനങ്ങൾക്ക്, കുറഞ്ഞ ലേറ്റൻസിയെ കൃത്യതയായി കരുതരുത്; പഴകിയ ഡാറ്റയ്ക്കും
ക്രമം തെറ്റിയെത്തുന്ന ഡാറ്റയ്ക്കുമുള്ള നയങ്ങൾ നിർവചിക്കുക. അനലിറ്റിക്സിനായി, റീപ്ലേ/ബാക്ക്‌ഫിൽ ജോലികളെ
ഇന്ററാക്ടീവ് അഭ്യർത്ഥനകളിൽ നിന്ന് വേർതിരിച്ച്, പങ്കിട്ട ക്വാട്ടകൾ സംരക്ഷിക്കുക.

## പരിധികൾ പരിശോധിക്കുകയും തെളിവുകൾ ശേഖരിക്കുകയും ചെയ്യുക

പരിധിയുള്ള ടൂൾ ഇന്റർഫേസ് നിലനിർത്തിക്കൊണ്ട്, സിന്തറ്റിക് നിരീക്ഷണ പ്രൊഡ്യൂസറിന് പകരം നിങ്ങൾ നിയന്ത്രിക്കുന്ന ഒരു ബ്രോക്കർ ഉപയോഗിക്കുക.
ഡ്യൂപ്ലിക്കേറ്റ്, ക്രമം തെറ്റിയ ഇവന്റുകൾ, കൺസ്യൂമർ
പരാജയം, കാലാവധി കഴിഞ്ഞ കർസർ, റദ്ദാക്കൽ, നിറഞ്ഞ ആന്തരിക ക്യൂ എന്നിവ പരിശോധിക്കുക. അളക്കുക
അഭ്യർത്ഥന ലേറ്റൻസിയോടൊപ്പം എൻഡ്-ടു-എൻഡ് ഇവന്റ് പ്രായവും.

പ്രാദേശിക ഉദാഹരണം MCP അതിർത്തി പരിശോധിക്കുന്നു; ഇത് ലൈവ്
Kafka/Pulsar കണക്റ്റിവിറ്റി, സ്ഥിരമായ റീപ്ലേ, ക്ലൗഡ് ഡിപ്ലോയ്‌മെന്റ്, ത്രൂപുട്ട്, അല്ലെങ്കിൽ ഒരു
പൂർണ്ണ ഇവന്റ്-പ്രോസസ്സിങ് പ്ലാറ്റ്‌ഫോം എന്നിവ സ്ഥാപിക്കുന്നില്ല. പ്രൊവിഷൻ ചെയ്ത ബ്രോക്കറുകൾ ഉപയോഗിച്ച് അവ പരിശോധിക്കുക.

പരാജയ ട്രേസുകൾ ഇൻ-മെമ്മറി ട്രാൻസ്‌പോർട്ടുകളും ഒരു വ്യാജ ക്ലോക്കും ഉപയോഗിക്കുന്നു. അവ കാണിക്കുന്നത്
യഥാർത്ഥ നെറ്റ്‌വർക്ക് വിച്ഛേദമോ, പുരോഗതിക്കിടെ Streamable HTTP റെസ്പോൺസ് സ്ട്രീം
മധ്യേ തകരുന്നതോ, C# Tasks ലാബോ അല്ല.

## പരിശോധനയും പുനരവലോകനവും

ഒരു ടൂൾ കോൾ നൽകുന്ന പുരോഗതി സ്ട്രീം സ്ഥിരമായ ബ്രോക്കർ സബ്‌സ്‌ക്രിപ്ഷനാണോ?
അല്ല. അത് ആ അഭ്യർത്ഥനയുടേതാണ്; സ്ഥിരമായ റീപ്ലേയും ചെക്ക്‌പോയിന്റുകളും വേറിട്ട
ആപ്ലിക്കേഷൻ, ബ്രോക്കർ വിഷയങ്ങളാണ്. പ്രാദേശിക ഉദാഹരണം പരിമിതമായ
സിന്തറ്റിക് ബാച്ച് പ്രോസസ്സ് ചെയ്യുന്നതാണ്; ലൈവ് ഇവന്റുകളല്ല.

ഒരു സെർവർ നിങ്ങളുടെ `tasks/cancel`. ജോലി നിർത്തിയോ?
അങ്ങനെ ആവണമെന്നില്ല. റദ്ദാക്കൽ സഹകരണപരമായതിനാൽ, ഫലം
പ്രധാനമാണെങ്കിൽ പോളിങ് തുടരുക. നിങ്ങളുടെ ലിസൺ സ്ട്രീം വിച്ഛേദിക്കപ്പെട്ടാൽ, വീണ്ടും ലിസൺ ചെയ്ത് വീണ്ടും വായിക്കുക: പുതിയ
സ്ട്രീം നിങ്ങൾക്ക് നഷ്ടമായത് വീണ്ടും പ്ലേ ചെയ്യില്ല.

## അടുത്തത്

**മുൻപത്തേത്:** [വെബ് തിരയൽ](../web-search-mcp/README.md) ·
**അടുത്തത്:** [തത്സമയ വെബ് തിരയൽ](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->