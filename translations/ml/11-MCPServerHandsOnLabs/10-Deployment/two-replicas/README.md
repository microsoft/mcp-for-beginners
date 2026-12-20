# രണ്ട് യഥാർത്ഥ റെപ്ലിക്കകളിൽ ഒരേ കോൾ നടത്തുക

> ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ഈ ഐച്ഛിക പാഠം വിപുലീകരിക്കുന്നത് [ലാബ് 10, വിന്യാസ തന്ത്രങ്ങൾ](../README.md). നിങ്ങൾ ആരംഭിക്കുന്നത്
രണ്ട് MCP സെർവറുകളെ വേറിട്ട ഓപ്പറേറ്റിങ് സിസ്റ്റം പ്രോസസ്സുകളായി പ്രവർത്തിപ്പിച്ച്, അവയ്ക്കു മുന്നിൽ ഒരു റൗണ്ട്-റോബിൻ പ്രോക്സി സ്ഥാപിക്കുകയും അവയ്ക്ക് ഒരേ സ്റ്റോർ നൽകുകയും ചെയ്തുകൊണ്ടാണ്. തുടർന്ന് അവയിൽ ഒന്നിനെ
മനപ്പൂർവം തകരാറിലാക്കി
നിങ്ങളുടെ ക്ലയന്റിന് അതറിയാൻ കഴിയുന്നില്ലെന്ന് പരിശോധിക്കുക.

രണ്ട് അറ്റൻഡന്റുകളും ഒരു റാക്കുമുള്ള കോട്ട് ചെക്ക് സംവിധാനമായി ഇതിനെ കരുതുക. നിങ്ങളുടെ ടിക്കറ്റ് നമ്പർ
അറ്റൻഡന്റിന്റെ ഓർമ്മയിലല്ല, റാക്കിലാണ് ഉള്ളത്; അതിനാൽ ഏതൊരു അറ്റൻഡന്റിനും നിങ്ങളുടെ
കോട്ട് എടുത്തുതരാം. എന്നിരുന്നാലും ടിക്കറ്റ് നിങ്ങളുടേതാണെന്ന് അറ്റൻഡന്റ് പരിശോധിക്കും. ഒരു അറ്റൻഡന്റ്
വിശ്രമത്തിനു പോയാൽ, മറ്റേ അറ്റൻഡന്റ് അതേ റാക്കിൽ നിന്ന് ജോലി തുടരും.

ലോക്കൽ ഭാഗത്തിന് 45–60 മിനിറ്റ് അനുവദിക്കുക. Azure ഭാഗം ഐച്ഛികമാണ്.

## നിങ്ങൾ പഠിക്കുന്നത്

- 2026-07-28 സെർവറിന് സെഷൻ അഫിനിറ്റി ആവശ്യമില്ലാത്തതെന്തുകൊണ്ടെന്നും അതിന് പകരം എന്താണ് വരുന്നതെന്നും.
- ഒരു സെർവർ നൽകുന്ന ഹാൻഡിൽ അത് സൃഷ്ടിച്ച ക്ലയന്റുമായി എങ്ങനെ ബന്ധിപ്പിക്കപ്പെടുന്നു,
  ഓരോ റെപ്ലിക്കയിലും.
- ഒരു റെപ്ലിക്ക കമ്മിറ്റ് ചെയ്ത ശേഷം തകരുമ്പോൾ എങ്ങനെ സുരക്ഷിതമായി വീണ്ടും ശ്രമിക്കാം: ഒരു പുതിയ JSON-RPC
  `id`, അതേ ആപ്ലിക്കേഷൻ ഓപ്പറേഷൻ കീ, ഡ്യൂപ്ലിക്കേറ്റ് സൈഡ് എഫക്റ്റ് ഇല്ലാതെ.
- വ്യത്യസ്ത `traceparent` ലുള്ള ഒരു W3C `_meta` ട്രേസ്
  റെപ്ലിക്കകളിലെ സ്പാനുകൾ കൂട്ടിച്ചേർക്കാൻ സഹായിക്കുന്നു.
- കോൾഡ്, വോം ലാറ്റൻസി, ഓരോ റെപ്ലിക്കയിലെയും കോളുകൾ, സ്റ്റോർ
  ഓപ്പറേഷനുകൾ എന്നിവ അളന്ന്, ആ എണ്ണങ്ങളെ ചെലവ് *കണക്കാക്കി*.
- ദൈർഘ്യമേറിയ `subscriptions/listen` സ്ട്രീമും സെർവർലെസ് സമയപരിധികളും തമ്മിൽ
  വിരുദ്ധ ദിശകളിലേക്ക് വലിക്കുന്നതെന്തുകൊണ്ടെന്ന്.

## മുൻവ്യവസ്ഥകൾ

- പൂർത്തിയാക്കുക [സ്റ്റേറ്റ്ലെസ് അഭ്യർത്ഥനകളും വ്യക്തമായ ഹാൻഡിലുകളും](../../../03-GettingStarted/17-stateless-core/README.md).
  ഈ ലാബിൽ ഇൻ-പ്രോസസ് റെപ്ലിക്കകളെ യഥാർത്ഥ പ്രോസസ്സുകളിലേക്ക് മാറ്റുന്നു.
- വായിക്കുക [സബ്സ്ക്രിപ്ഷനുകളും മാറ്റ ഇവന്റുകളും](../../../03-GettingStarted/19-subscriptions/README.md)
  ഈ ലാബിലെ താരതമ്യ പട്ടികയ്ക്കായി.
- CPython 3.13.17 (കോഴ്‌സിന്റെ ലക്ഷ്യ പതിപ്പ്) കൂടാതെ `mcp==2.3.0`. രേഖപ്പെടുത്തിയ റണ്ണുകളിൽ
  Windows-ൽ CPython 3.13.14 ഉപയോഗിച്ചു.
- ലോക്കൽ ഭാഗത്തിന് Docker, ക്ലൗഡ് അക്കൗണ്ട്, മോഡൽ API, അല്ലെങ്കിൽ ക്രെഡൻഷ്യലുകൾ ആവശ്യമില്ല.

## ഫിക്സ്ചർ എങ്ങനെ ഒത്തുചേരുന്നു

```mermaid
flowchart LR
    alice["client.py<br/>alice and bob"] -->|"POST /mcp<br/>Bearer token"| lb["balancer.py<br/>round robin, no affinity"]
    lb --> a["server.py replica A<br/>OS process"]
    lb --> b["server.py replica B<br/>OS process"]
    a --> store[("baskets.sqlite3<br/>shared store")]
    b --> store
    fleet["fleet.py<br/>start, kill, restart"] -.-> a
    fleet -.-> b
```

| ഫയൽ | ചുമതല |
| --- | --- |
| `server.py` | ഒരു റെപ്ലിക്ക. JSON പ്രതികരണങ്ങളോടുകൂടിയ സ്റ്റേറ്റ്ലെസ് Streamable HTTP. ടൂളുകൾ `MCPServer` ഉം `create_basket`, `add_item`ഉം. ബെയറർ ടോക്കണിനെ ഒരു പ്രിൻസിപ്പലുമായി ബന്ധിപ്പിക്കുന്നു, `view_basket`ചേർക്കുന്നു `x-replica` ഉം `x-replica-pid` റെസ്പോൺസ് ഹെഡറുകൾ, കൂടാതെ `/healthz`. |
| `balancer.py` | ഒരു ചെറിയ റൗണ്ട്-റോബിൻ റിവേഴ്സ് പ്രോക്സി. ഇത് ഒരു ക്ലയന്റിനെയും ഒരു റെപ്ലിക്കയോട് മാത്രം ബന്ധിപ്പിക്കുന്നില്ല. കണക്റ്റ് ചെയ്യാൻ കഴിയുന്നില്ലെങ്കിൽ, അടുത്ത റെപ്ലിക്കയെ ശ്രമിക്കുന്നു. അഭ്യർത്ഥന അയച്ചശേഷം ഒരു റെപ്ലിക്ക തകരുകയാണെങ്കിൽ, ഇത് `502` യും `x-upstream-error: after-send`യും സഹിതം തിരികെ നൽകുന്നു; ടൂൾ കമ്മിറ്റ് ചെയ്തോ എന്ന് ഇതിന് അറിയാൻ കഴിയില്ല. |
| `fleet.py` | രണ്ട് റെപ്ലിക്കകളും ബാലൻസറും താൽക്കാലിക loopback പോർട്ടുകളിൽ ആരംഭിക്കുന്നു, സമയപരിധിയോടെ `/healthz` വേണ്ടി കാത്തിരിക്കുന്നു, തുടർന്ന് ഒരു റെപ്ലിക്കയെ അവസാനിപ്പിക്കുകയോ പുനരാരംഭിക്കുകയോ ചെയ്യുന്നു. |
| `client.py` | സാഹചര്യം പ്രവർത്തിപ്പിക്കുന്നു, ഓരോ അഭ്യർത്ഥനയും കൈകാര്യം ചെയ്ത റെപ്ലിക്ക രേഖപ്പെടുത്തുന്നു, സുരക്ഷിതമായി വീണ്ടും ശ്രമിക്കുന്നു, അളവുകൾ പ്രിന്റ് ചെയ്യുന്നു. |
| `cost_estimate.py` | അളന്ന എണ്ണങ്ങളെ ലേബൽ ചെയ്ത ചെലവ് കണക്കാക്കി മാറ്റുന്നു. |
| `test_two_replicas.py` | ഇൻവേറിയന്റുകൾ തെളിയിക്കുന്ന ഏഴ് ടെസ്റ്റുകൾ. |
| `Dockerfile`, `../infra/` | ഐച്ഛിക Azure Container Apps വിന്യാസം. കോഴ്‌സ് രചയിതാക്കൾ ഇത് പ്രവർത്തിപ്പിച്ചിട്ടില്ല. |

ക്ലയന്റ്-സൈഡ് റൗണ്ട്-റോബിന് പകരം ബാലൻസർ വേറൊരു പ്രോസസ്സാണ്. ഒരു
ക്ലയന്റ്-സൈഡ് ലൂപ്പിന് റെപ്ലിക്കകൾ സ്വയം തിരഞ്ഞെടുക്കാം; എന്നാൽ അങ്ങനെ ചെയ്താൽ നിങ്ങളുടെ ക്ലയന്റിന് റെപ്ലിക്കകളെക്കുറിച്ച് അറിവുണ്ടാകും, യഥാർത്ഥ ലോഡ് ബാലൻസർ മറച്ചുവയ്ക്കുന്നതും അതുതന്നെയാണ്. ഒരു പ്രോക്സിയോടൊപ്പം,
Azure-ൽ ആയിരിക്കുന്നതുപോലെ
ക്ലയന്റിന് ഒരൊറ്റ URL മാത്രമേ കാണൂ.

## ഇത് പ്രവർത്തിപ്പിക്കുക

റിപ്പോസിറ്ററിയുടെ റൂട്ടിൽ നിന്ന്:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

macOS അല്ലെങ്കിൽ Linux-ൽ, ഉപയോഗിക്കുക `python3` എങ്കിൽ `python` നിങ്ങളുടെ പാത്തിൽ ഇല്ല.

### പ്രതീക്ഷിക്കുന്ന ഔട്ട്പുട്ട്

ഓരോ റണ്ണിലും പ്രോസസ് ID-കൾ, പോർട്ടുകൾ, ട്രേസ് ID-കൾ, സമയങ്ങൾ എന്നിവ വ്യത്യാസപ്പെടും. റെപ്ലിക്ക
ആയി ആരംഭിക്കാം `B`. രേഖപ്പെടുത്തിയ ഒരു റണ്ണിൽ നിന്നുള്ളതാണ് ഇത്:

```text
Started replicas A (pid 26416) and B (pid 175632) sharing baskets.sqlite3; balancer at http://127.0.0.1:61606/mcp
alice create_basket                ok          [A#3:200] items=[]
alice add apple                    ok          [B#4:200] items=['apple']
bob view alice's basket            denied      [A#3:200] Error executing tool view_basket: Basket unavailable
bob view alice's basket            denied      [B#4:200] Error executing tool view_basket: Basket unavailable
Recycled A: killed pid 26416 (exit 1)
alice add bread while A is down    ok          [B#5:200] items=['apple', 'bread']
alice add milk while A is down     ok          [B#6:200] items=['apple', 'bread', 'milk']
Restarted A as pid 216096 on a new port
alice view after restart           ok          [A#7:200] items=['apple', 'bread', 'milk']
alice view after restart           ok          [B#8:200] items=['apple', 'bread', 'milk']
alice add cheese (crash, retry)    ok replayed [A#9:502 -> B#10:200] items=['apple', 'bread', 'milk', 'cheese']
Replica A exited with code 70 after committing; the retry was replayed by B
Trace ba68082fee58d280957fa593d06a6a0d in replica logs: [('A', '9', '9b1919ba2d5d9396', 'ok'), ('B', '10', 'bd3d586b22bc2e4e', 'replayed')]
Final items: ['apple', 'bread', 'milk', 'cheese']

Per replica process (local loopback measurement, not a cloud latency):
replica      pid requests startup ms  cold ms warm p50 ms  cold request
A          26416        4       5800     42.5        27.4  server/discover
B         175632       18       5232      5.8         6.9  tools/list
A         216096        1       3707      7.2           -  tools/call
A         211564       11       2864     93.0         6.5  tools/call
MCP requests per replica (both callers): {'A': 16, 'B': 18}
Store operations per replica: {'A': {'tool_calls': 15, 'read_tx': 13, 'write_tx': 2, 'statements': 40}, 'B': {'tool_calls': 16, 'read_tx': 12, 'write_tx': 4, 'statements': 52}}

COST ESTIMATE (x1 of the measured run; not a bill)
meter                                        quantity   unit price         cost
Container Apps vCPU-seconds                   9.15944      not set            -
Container Apps GiB-seconds                    18.3189      not set            -
Container Apps requests (millions)            3.5e-05      not set            -
Store transactions (SQL)                           31      not set            -
Log ingestion (GB)                          1.252e-05      not set            -
total: prices not supplied for Container Apps vCPU-seconds, ...
```

ഓരോ `[A#9:502 -> B#10:200]` ട്രെയിലും റെപ്ലിക്ക, JSON-RPC `id`യും
ഓരോ ശ്രമത്തിന്റെയും HTTP സ്റ്റാറ്റസും പട്ടികപ്പെടുത്തുന്നു. അവസാനിപ്പിച്ച പ്രോസസ്സിന്റെ Windows എക്സിറ്റ് കോഡ്
`1`ആണ്. എക്സിറ്റ് കോഡ് `70` റെപ്ലിക്ക
കമ്മിറ്റ് ചെയ്ത ശേഷം തകരുന്ന ടെസ്റ്റ് ഹുക്കിൽ നിന്നാണ് വരുന്നത്.

## സെഷൻ അഫിനിറ്റി ആവശ്യമില്ലാത്തതെന്തുകൊണ്ട്

സ്പെസിഫിക്കേഷൻ MCP-യെ സ്റ്റേറ്റ്ലെസ് പ്രോട്ടോക്കോളാക്കുന്നു. ഇതിൽ
[സ്റ്റേറ്റ്ലെസ്‌നെസ്](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
സെർവറുകൾ **ചെയ്യരുത്** ക്ലയന്റ് അതേ കണക്ഷനോ
പ്രോസസ്സോ വീണ്ടും ഉപയോഗിക്കണമെന്ന് നിർബന്ധിക്കരുത്; അഭ്യർത്ഥനകൾക്കിടയിൽ നിലനിൽക്കുന്ന സ്റ്റേറ്റ് **നിർബന്ധമായും** ഓരോ അഭ്യർത്ഥനയിലും ക്ലയന്റ് കൈമാറുന്ന വ്യക്തമായ
ഐഡന്റിഫയർ ഉപയോഗിച്ച് പരാമർശിക്കണം. ഇതിൽ
[Streamable HTTP ട്രാൻസ്പോർട്ട്](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
പ്രോട്ടോക്കോൾ-തല സെഷനുകൾ നീക്കം ചെയ്തതിനാൽ, റൂട്ടിംഗ് ചെയ്യാൻ `Mcp-Session-Id` ഒന്നുമില്ല.

അതിനാൽ നിങ്ങളുടെ കോഡിന് രണ്ട് ചുമതലകളുണ്ട്:

1. **പ്രോസസ്സിന് പുറത്തായി സ്റ്റേറ്റ് സൂക്ഷിക്കുക.** രണ്ട് റെപ്ലിക്കകളും ഒരേ SQLite ഫയൽ തുറക്കുന്നു.
   ഓരോ ടൂൾ കോളും അതിന്റേതായ ചെറിയ ട്രാൻസാക്ഷൻ തുറക്കുന്നു; എഴുതലുകൾക്ക്
   `BEGIN IMMEDIATE`ഉപയോഗിക്കുന്നതിനാൽ രണ്ട് പ്രോസസ്സുകളും ഒരേ സമയം അപൂർണ്ണമായ എഴുത്തുകൾ നടത്തില്ല.
2. **ഒരു ഹാൻഡിലിന്റെ ഓരോ ഉപയോഗവും അംഗീകരിക്കുക.** `create_basket` ഒരു
   പ്രവചിക്കാനാകാത്ത `basket_id`നൽകുന്നു; അതിന്റെ ഉടമയായ പ്രിൻസിപ്പലിനെ സ്റ്റോർ രേഖപ്പെടുത്തുന്നു
   . `view_basket` ഉം `add_item` ബാസ്കറ്റ് കണ്ടെത്തുക *ഉം* എന്നിവയുടെ ഉടമയെയും. മറ്റൊരാളുടെ ബാസ്കറ്റിനെക്കുറിച്ച് ചോദിക്കുമ്പോൾ bob-ന് ലഭിക്കുന്നത്
   അതേ `Basket unavailable` ഉത്തരമാണ്; നിലവിലില്ലാത്ത
   ബാസ്കറ്റിനെക്കുറിച്ച് ചോദിച്ചാലും അതേ മറുപടി ലഭിക്കും. അതിനാൽ ഹാൻഡിൽ
   യഥാർത്ഥമാണെന്ന് ഈ പിശക് സ്ഥിരീകരിക്കുന്നില്ല.

രണ്ട് ചുമതലകളും കോഡിലും ഡാറ്റയിലുമാണ് കൈകാര്യം ചെയ്യുന്നത്. അതിനാൽ Azure Container Apps-ൽ
[സെഷൻ അഫിനിറ്റി](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
അതിന്റെ ഡിഫോൾട്ട് നിലയിൽ തുടരുന്നു, `none`.

## ഒരു റെപ്ലിക്ക പുനഃചംക്രമണം ചെയ്ത് സ്റ്റേറ്റ് നിലനിർത്തുക

`fleet.kill("A")` റെപ്ലിക്ക A-യുടെ പ്രോസസ് അവസാനിപ്പിക്കുന്നു. ബാലൻസറിന്റെ കണക്ഷൻ ശ്രമം
പരാജയപ്പെടുന്നതിനാൽ, അത് അഭ്യർത്ഥന B-യിലേക്ക് അയയ്ക്കുന്നു; B സ്റ്റോറിൽ നിന്ന് ബാസ്കറ്റ് വായിക്കുന്നു.
`fleet.restart("A")` ഒരു പുതിയ പ്രോസസ് ID-യും പുതിയ
പോർട്ടുമായി പുതിയ പ്രോസസ് ആരംഭിക്കുന്നു; ബാലൻസറിനെ പുതിയ വിലാസം അറിയിക്കുന്നു. തുടർന്ന് പുനരാരംഭിച്ച A, സൃഷ്ടിക്കപ്പെടുന്നത് ഒരിക്കലും കണ്ടിട്ടില്ലാത്ത ഒരു
ബാസ്കറ്റ് നൽകുന്നു. ഇതാണ് സ്കെയിൽ-ഔട്ട് ഗുണം: ഒരു റെപ്ലിക്കയ്ക്കും
ഒന്നിന്റെയും ഉടമസ്ഥതയില്ല.

## ഡ്യൂപ്ലിക്കേറ്റ് സൈഡ് എഫക്റ്റ് ഇല്ലാതെ വീണ്ടും ശ്രമിക്കുക

ഒരു റെപ്ലിക്ക കമ്മിറ്റ് ചെയ്തശേഷം മറുപടി നൽകുന്നതിനുമുമ്പ് തകരുന്നതാണ് അപകടകരമായ പരാജയം. ടെസ്റ്റ് ഹുക്ക് കൃത്യമായി ഇതാണ് ചെയ്യുന്നത്
കോൾക്കായി: `cheese` ഇതിനായി

```mermaid
sequenceDiagram
    participant C as client.py
    participant L as balancer.py
    participant A as replica A
    participant B as replica B
    participant S as shared store
    C->>L: tools/call add_item (id 9, key K)
    L->>A: forward
    A->>S: insert item, remember key K
    A--xL: process exits before replying
    L-->>C: 502, x-upstream-error: after-send
    C->>L: tools/call add_item (id 10, same key K)
    L->>B: forward
    B->>S: key K already used for this request
    B-->>C: stored result, replayed: true
```

രണ്ട് നിയമങ്ങൾ റീട്രൈ സുരക്ഷിതമാക്കുന്നു:

- **ഒരു പുതിയ JSON-RPC `id` ഓരോ ശ്രമത്തിനും.** ഈ `id` മറുപടിയെ അതിന്റെ അഭ്യർത്ഥനയുമായി മാത്രമേ ബന്ധിപ്പിക്കൂ
  . അയച്ചയാൾ ഇപ്പോഴും മറുപടിക്കായി കാത്തിരിക്കുന്ന ഏതൊരു അഭ്യർത്ഥനയിൽ നിന്നും ഇത് വ്യത്യസ്തമായിരിക്കണമെന്ന് സ്പെസിഫിക്കേഷൻ ആവശ്യപ്പെടുന്നു; എന്നാൽ പ്രവർത്തനം
  ഇതിനകം നടന്നോ എന്ന് ഇതൊന്നും പറയുന്നില്ല. SDK ഓരോ ശ്രമത്തിനും പുതിയ
  വിനിയോഗിക്കുന്നു; അതിനാൽ `id` ഡ്യൂപ്ലിക്കേറ്റുകൾ കണ്ടെത്താൻ
  ഇത് `id` ഉപയോഗിക്കരുത്.
- **അതേ ഉദ്ദേശ്യത്തിന് അതേ ഓപ്പറേഷൻ കീ.** `add_item` ഉം
  `create_basket` ഒരു `operation_key`ആവശ്യമാണ്. ഓരോ പ്രിൻസിപ്പലിനും കീകൾ, ആർഗ്യുമെന്റുകളുടെ ഫിംഗർപ്രിന്റും ഫലവും സഹിതം സ്റ്റോർ സൂക്ഷിക്കുന്നു
  ; ഈ മാറ്റം നടത്തുന്ന അതേ ട്രാൻസാക്ഷനിലാണ് അവ രേഖപ്പെടുത്തുന്നത്. അതേ ആർഗ്യുമെന്റുകളോടെ വീണ്ടും വന്നാൽ
  സംഭരിച്ച ഫലം
  സഹിതം തിരികെ നൽകുന്നു `replayed: true`. *വ്യത്യസ്ത* ആർഗ്യുമെന്റുകളോടെ വീണ്ടും വന്നാൽ
  ഉപയോഗിച്ച് നിരസിക്കുന്നു `Operation key already used for a different request`.

`client.py` റീട്രൈ ചെയ്യുന്നത് വായന-മാത്രം ടൂളുകളെയോ ഓപ്പറേഷൻ കീ ഉള്ള കോളുകളെയോ മാത്രമാണ്.
കീകൾക്കും ബാസ്കറ്റുകൾക്കും കാലാവധി തീരുന്നതിനാൽ സ്റ്റോറിന്റെ വലുപ്പം നിയന്ത്രിതമായി തുടരുന്നു.

## റെപ്ലിക്കകൾക്കിടയിലെ ട്രേസുകൾ ബന്ധിപ്പിക്കുക

സ്പെസിഫിക്കേഷൻ `traceparent`, `tracestate`വും `baggage` കീകളും
ൽ [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
W3C Trace Context-നായി സംവരണം ചെയ്തിരിക്കുന്നു. `client.py` ഒരു മുഴുവൻ ഓപ്പറേഷനായി ഒരൊറ്റ ട്രേസ് ID-യും ഓരോ ശ്രമത്തിനും പുതിയ സ്പാൻ ID-യും നൽകുന്നു: `cheese`
ഇത്

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

ബാലൻസർ കൈമാറിയ ട്രേസ് ID രേഖപ്പെടുത്തുന്നു; ഓരോ റെപ്ലിക്കയും
`tool_call` ഉള്ള ഒരു JSON `trace_id`, `parent_span_id`, `jsonrpc_id`ലോഗ് വരിയും
`operation_key`എഴുതുന്നു. പ്രതീക്ഷിക്കുന്ന ഔട്ട്പുട്ടിൽ, റെപ്ലിക്ക A കമ്മിറ്റ് ചെയ്ത
ശ്രമവും റെപ്ലിക്ക B റീപ്ലേയും രേഖപ്പെടുത്തി; രണ്ടും ഒരേ ട്രേസിന് കീഴിലാണ്
`ba68082fee58d280957fa593d06a6a0d`. ആ ID തിരഞ്ഞാൽ രണ്ട് സ്പാനുകളും ലഭിക്കും.
തെറ്റായ `traceparent` അവഗണിക്കുകയും റെപ്ലിക്ക പുതിയ ട്രേസ് ആരംഭിക്കുകയും ചെയ്യുന്നു.

ഈ ലാബ് OpenTelemetry സ്പാനുകൾ എക്സ്പോർട്ട് ചെയ്യുന്നതിനുപകരം ലോഗ് വരികളാണ് എഴുതുന്നത്; അതിനാൽ അവ
കളക്ടറില്ലാതെ തന്നെ വായിക്കാം. ഫീൽഡ് പേരുകൾ ഒരു
എക്സ്പോർട്ടർ അയയ്ക്കുന്ന പേരുകളുമായി പൊരുത്തപ്പെടുന്നു.

## ലാറ്റൻസി, കോളുകൾ, സ്റ്റോർ ഓപ്പറേഷനുകൾ എന്നിവ അളക്കുക

ലാറ്റൻസി പട്ടികയിൽ ഓരോ റെപ്ലിക്ക *പ്രോസസ്സിനും*, ഓരോന്നായി ഒരു വരിയുണ്ട്; അതിനാൽ പുനരാരംഭിച്ച റെപ്ലിക്കയ്ക്ക്
പുതിയ വരി ലഭിക്കും:

- **ആരംഭ സമയം (മില്ലിസെക്കൻഡ്)**: പ്രോസസ് ആരംഭിക്കുന്നതുമുതൽ ആരോഗ്യകരമായ `/healthz`.
- **കോൾഡ് സമയം (മില്ലിസെക്കൻഡ്)**: ആ പ്രോസസ് കൈകാര്യം ചെയ്ത ആദ്യ MCP അഭ്യർത്ഥന.
- **വോം p50 സമയം (മില്ലിസെക്കൻഡ്)**: ബാക്കിയുള്ളവയുടെ മധ്യകമാണ്.
- **അഭ്യർത്ഥനകളും** സ്റ്റോർ **ഓപ്പറേഷനുകളും**: ക്ലയന്റും ഓരോ
  റെപ്ലിക്കയുടെ `/stats` റൂട്ടും ലോഗ് വരികളും എണ്ണുന്നു. ഈ മൂന്ന് കണക്കുകളും
  പൊരുത്തപ്പെടുന്നുവെന്ന് ടെസ്റ്റുകൾ പരിശോധിക്കുന്നു.

ഇവ ഒരൊറ്റ യന്ത്രത്തിലെ loopback അളവുകളാണ്. ഇന്റർപ്രെട്ടർ സ്റ്റാർട്ടപ്പ് പോലുള്ള ഘടകങ്ങൾക്കായി സമയം എവിടെയാണ് ചെലവാകുന്നതെന്ന് ഇവ കാണിക്കുന്നു,
എന്നാൽ ഇവ ക്ലൗഡ് ലാറ്റൻസിയല്ല. ടെസ്റ്റുകൾ സമയപരിധികളല്ല, ഇൻവേറിയന്റുകളാണ് പരിശോധിക്കുന്നത്: രണ്ട് റെപ്ലിക്കകളും സേവനം നൽകി, സ്റ്റേറ്റ് നിലനിന്നു.
അത്

## നിങ്ങൾ അളന്നതിൽ നിന്ന് ചെലവ് കണക്കാക്കുക

`cost_estimate.py` ഒരു **കണക്കാണ്**, എന്നാൽ ഇത് എഞ്ചിനീയറിങ് പ്രയോഗമെന്ന നിലയിൽ ലേബൽ ചെയ്തിരിക്കുന്നു.
ഇത് ബില്ലോ വിലപ്പട്ടികയോ പ്രോട്ടോക്കോൾ നിബന്ധനയോ അല്ല:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

വിലകൾ മാറുകയും മേഖലയെയും കറൻസിയെയും ആശ്രയിക്കുകയും ചെയ്യുന്നതിനാൽ കോഴ്‌സിൽ വിലകൾ ഉൾപ്പെടുത്തിയിട്ടില്ല. പകർത്തുക
അത് `prices.example.json` ലേക്ക് `prices.json`, ലിങ്ക് ചെയ്ത Azure വിലനിർണ്ണയ പേജുകളിൽ നിന്ന് യൂണിറ്റ്
വിലകൾ പൂരിപ്പിച്ച് പ്രവർത്തിപ്പിക്കുക:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

കണക്കിൽ ഉപയോഗിക്കുന്ന vCPU, മെമ്മറി വലുപ്പങ്ങൾ `infra/main.bicep`നോട് പൊരുത്തപ്പെടുന്നു.
മാസത്തിലെ സൗജന്യ ആനുകൂല്യം ഇതിൽ നിന്ന് കുറയ്ക്കുന്നില്ല; കാരണം ആ ആനുകൂല്യം നിങ്ങളുടെ സബ്സ്ക്രിപ്ഷനിലെ എല്ലാ
ആപ്പുകളും പങ്കിടുന്നു. തിരക്കേറിയ ആപ്പിന് ലീനിയർ സ്കെയിലിങ് കംപ്യൂട്ട് ചെലവ് കൂടുതലായി കണക്കാക്കും;
സജീവമല്ലാത്ത റെപ്ലിക്കകൾ പ്രവർത്തിപ്പിക്കുന്നത് `minReplicas` ചെലവ് കുറച്ച് കണക്കാക്കും. അതിനാൽ വിന്യസിച്ചാൽ
യഥാർത്ഥ കണക്കുകളുമായി താരതമ്യം ചെയ്യുക.

## ദീർഘകാല സ്ട്രീമുകളും ഹോസ്റ്റിങ് പരിധികളും

ഹ്രസ്വ ടൂൾ കോളുകൾ മിക്ക ഹോസ്റ്റുകളിലും പ്രവർത്തിക്കും. എന്നാൽ ഒരു `subscriptions/listen` സ്ട്രീം
വ്യത്യസ്തമാണ്: പ്രതികരണം തുറന്നുതന്നെ തുടരുന്ന ഒരൊറ്റ അഭ്യർത്ഥനയാണത്.

| ചോദ്യം | `subscriptions/listen` (പ്രോട്ടോക്കോൾ) | Azure Container Apps | Azure Functions, HTTP trigger |
| --- | --- | --- | --- |
| ഒരു അഭ്യർത്ഥന എത്രനേരം നീണ്ടുനിൽക്കാം? | പ്രോട്ടോക്കോളിൽ പരമാവധി സമയപരിധിയില്ല. ക്ലയന്റ് റദ്ദാക്കുന്നതോ സെർവർ അവസാനിപ്പിക്കുന്നതോ ട്രാൻസ്പോർട്ട് അടയ്ക്കുന്നതോ വരെ സ്ട്രീം തുറന്നിരിക്കും. | ഇൻഗ്രസ് [അഭ്യർത്ഥനയുടെ സമയപരിധി 240 സെക്കൻഡാണ്](https://learn.microsoft.com/azure/container-apps/ingress-overview). ബിൽ ഈടാക്കുന്ന പ്രത്യേക വർക്ക്‌ലോഡ് പ്രൊഫൈലിൽ പ്രവർത്തിക്കുന്ന പ്രീമിയം ഇൻഗ്രസ്, ഇതിന് [4–30 മിനിറ്റ് നിഷ്ക്രിയ അഭ്യർത്ഥന സമയപരിധി](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (ചേർക്കുന്നു (ഡിഫോൾട്ട് 4 മിനിറ്റ്)). | HTTP ട്രിഗറുള്ള ഫംഗ്ഷൻ ഇതിനകം തന്നെ മറുപടി നൽകണം [230 സെക്കൻഡിനുള്ളിൽ](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) എല്ലാ പ്ലാനുകളിലും. അതിനു ശേഷം വിളിക്കുന്നയാൾക്ക് `502` ലഭിക്കും; ഫംഗ്ഷൻ പ്രവർത്തിച്ചുകൊണ്ടിരിക്കും. |
| പ്രത്യേക എക്സിക്യൂഷൻ പരിധി | ഒന്നുമില്ല. | ഇൻഗ്രസ് പരിധിക്കപ്പുറം ഓരോ അഭ്യർത്ഥനയ്ക്കും പ്രത്യേക പരിധിയില്ല. സ്കെയിൽ-ഇൻ ചെയ്യുന്നതുവരെ റെപ്ലിക്കകൾ പ്രവർത്തിക്കും. | ഫംഗ്ഷൻ സമയപരിധി: Consumption-ൽ ഡിഫോൾട്ടായി 5 മിനിറ്റ്, പരമാവധി 10 മിനിറ്റ്. Flex Consumption, Premium, Dedicated എന്നിവയിൽ ഡിഫോൾട്ടായി 30 മിനിറ്റ്. |
| സ്ട്രീം അപ്രതീക്ഷിതമായി അവസാനിച്ചാൽ എന്ത് സംഭവിക്കും? | ട്രാൻസ്പോർട്ട് [പൂർത്തീകരണ ഫലമില്ലാതെ അടയുന്നു](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). ക്ലയന്റ് വീണ്ടും കണക്റ്റ് ചെയ്യാം; വീണ്ടും `subscriptions/listen` അയയ്ക്കുകയും നിലവിലെ സ്റ്റേറ്റ് വീണ്ടെടുക്കുകയും വേണം, കാരണം നഷ്ടമായ അറിയിപ്പുകൾ വീണ്ടും അയയ്ക്കില്ല. | അതേ പ്രോട്ടോക്കോൾ നിയമങ്ങളാണ്. സ്കെയിൽ-ഇൻ അല്ലെങ്കിൽ പുതിയ റിവിഷനും തുറന്ന സ്ട്രീമുകൾ അവസാനിപ്പിക്കാം. | അതേ പ്രോട്ടോക്കോൾ നിയമങ്ങൾ; എന്നാൽ ഇത് കൂടുതലായി സംഭവിക്കും. |
| ഈ ലാബിന് യോജിച്ചത് | ഉപയോഗിക്കുന്നില്ല. ഈ ലാബിലെ ടൂളുകൾ ഹ്രസ്വ കോളുകളാണ്. | ഹ്രസ്വ കോളുകൾക്ക് യോജ്യം. ദീർഘ സ്ട്രീമുകൾക്ക് വീണ്ടും കണക്റ്റ് ചെയ്ത് ഡാറ്റ വീണ്ടെടുക്കുന്ന ക്ലയന്റ് ആവശ്യമാണ്. | ഹ്രസ്വ കോളുകൾക്ക് യോജ്യം. ദീർഘകാല ലിസൻ സ്ട്രീം HTTP പരിധിക്കുള്ളിൽ ഒതുങ്ങില്ല. |

ഹോസ്റ്റിങ് പരിധികൾ പ്ലാറ്റ്ഫോമിന്റെ വസ്തുതകളാണ്. പതിവായി വീണ്ടും കണക്റ്റ് ചെയ്യുന്നത് അംഗീകരിക്കണോ എന്നത്
എഞ്ചിനീയറിങ് പ്രയോഗമാണ്; പ്രോട്ടോക്കോൾ നിബന്ധനയല്ല. 240 സെക്കൻഡ്
Container Apps പരിധി, ഇവന്റുകൾ തുടർച്ചയായി അയയ്ക്കുന്ന സ്ട്രീമിനെ മുറിക്കുമോ എന്ന് ഇവിടെ
സ്ഥിരീകരിച്ചിട്ടില്ല. അതിനെ ആശ്രയിക്കുന്നതിന് മുമ്പ് നിങ്ങളുടെ സ്വന്തം വിന്യാസത്തിൽ പരീക്ഷിക്കുക.

## ഐച്ഛികം: കുറഞ്ഞ ചെലവിൽ Azure Container Apps-ലേക്ക് വിന്യസിക്കുക

> [!IMPORTANT]
> **പരിശോധിച്ചുറപ്പിക്കാത്ത വിന്യാസം.** കോഴ്‌സ് രചയിതാക്കൾ കംപൈൽ ചെയ്യുകയും ലിന്റ് ചെയ്യുകയും ചെയ്തു
> `infra/main.bicep` Bicep CLI 0.49.2 ഉപയോഗിച്ച്; എന്നാൽ ഇമേജ് നിർമ്മിക്കുകയോ
> അത് വിന്യസിക്കുക. ഈ ഘട്ടങ്ങൾ ബിൽ ചെയ്യാവുന്ന ഉറവിടങ്ങൾ സൃഷ്ടിക്കുന്നു: ഒരു Basic
> കണ്ടെയ്‌നർ രജിസ്ട്രി, ഒരു സ്റ്റോറേജ് അക്കൗണ്ട്, ഒരു Log Analytics വർക്ക്‌സ്‌പേസ്, ഒരു
> കണ്ടെയ്‌നർ ആപ്പ്. ബജറ്റ് അലേർട്ടുകൾ അയയ്ക്കും, പക്ഷേ ചെലവ് നിർത്തില്ല; ചെലവ്
> ഡാറ്റയ്ക്ക് 8–24 മണിക്കൂർ വരെ വൈകാം. പൂർത്തിയാക്കിയാൽ എല്ലാം നീക്കം ചെയ്യുക.

`infra/main.bicep` വിന്യാസം ചെറുതായി നിലനിർത്തുന്നു:

- `minReplicas: 0` സ്ഥിരസ്ഥിതിയായി, അതിനാൽ ആപ്പ് [പൂജ്യത്തിലേക്ക് സ്കെയിൽ ചെയ്യുന്നു](https://learn.microsoft.com/azure/container-apps/scale-app)
  നിഷ്‌ക്രിയമായിരിക്കുമ്പോൾ ഉപയോഗച്ചെലവുകളൊന്നുമില്ല.
- `maxReplicas: 2`, ടെംപ്ലേറ്റ് അനുവദിക്കുന്ന പരമാവധി.
- സെഷൻ അഫിനിറ്റി `none`, സിംഗിൾ റിവിഷൻ മോഡ്, ഓരോ
  റെപ്ലിക്കയ്ക്കും 0.25 vCPUയും 0.5 GiBയും.
- Log Analytics-ന്റെ പ്രതിദിന ഇൻജഷൻ പരിധിയും 30 ദിവസത്തെ നിലനിർത്തലും.
- യഥാർത്ഥ ചെലവിന്റെ 50%, 90% നിരക്കുകളിലും
  പ്രവചിച്ച ചെലവിന്റെ 100% നിരക്കിലും അലേർട്ടുകളുള്ള പ്രതിമാസ ബജറ്റ്.
- മാനേജ്‌ഡ് ഐഡന്റിറ്റി ഉപയോഗിച്ച് ഇമേജ് പുൾ ചെയ്യുകയും, റാൻഡം ബെയറർ ടോക്കണുകൾ
  സീക്രട്ട് ആയി നൽകുകയും ചെയ്യുന്നു. പബ്ലിക് ഫിക്‌ചർ
  ടോക്കണുകൾ ഉപയോഗിച്ച് loopback-ന് പുറത്തുനിന്ന് സെർവർ ആരംഭിക്കാൻ വിസമ്മതിക്കുന്നു.

> [!WARNING]
> ടെംപ്ലേറ്റ് SQLite ഫയൽ Azure Files ഷെയറിൽ മൗണ്ട് ചെയ്യുന്നു. ഇത്
> ഈ പരീക്ഷണത്തെ ഒരു ചലിക്കുന്ന ഘടകത്തിൽ ഒതുക്കുന്നു; എന്നാൽ നെറ്റ്‌വർക്ക് ഫയൽ സിസ്റ്റത്തിലൂടെയുള്ള SQLite
> കുറഞ്ഞ concurrency-യിൽ മാത്രമേ സുരക്ഷിതമാകൂ;
> [SQLite-യുടെ സ്വന്തം മാർഗ്ഗനിർദ്ദേശം](https://www.sqlite.org/useovernet.html). യഥാർത്ഥ
> ട്രാഫിക്കിനായി, അതേ സ്റ്റോർ കരാർ ഒരു മാനേജ്‌ഡ് ഡാറ്റാബേസിൽ ഉപയോഗിക്കുക.

PowerShell 7-ഉം Azure CLI-യും ഉപയോഗിച്ച് വിന്യസിക്കുക. `az acr build` ഇമേജ് നിർമ്മിക്കുന്നത്
Azure-ലാണ്, അതിനാൽ Docker ആവശ്യമില്ല:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

സ്ക്രിപ്റ്റ് MCP URL പ്രിന്റ് ചെയ്യുകയും `TWO_REPLICAS_TOKEN` യും
`TWO_REPLICAS_BOB_TOKEN` PowerShell സെഷനിൽ പ്രിന്റ് ചെയ്യാതെ സജ്ജമാക്കുകയും ചെയ്യുന്നു.

രണ്ട് വാം റെപ്ലിക്കകൾ അളക്കാൻ, അളക്കുന്ന സമയത്ത് മാത്രം കുറഞ്ഞ പരിധി ഉയർത്തുക:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

കോൾഡ് സ്റ്റാർട്ട് അളക്കാൻ, ആപ്പ് പൂജ്യത്തിലേക്ക് സ്കെയിൽ ആകുന്നതുവരെ കാത്തിരിക്കുക. സ്കെയിൽ-ഇൻ
കൂൾഡൗണിന് ശേഷമാണ് സംഭവിക്കുന്നത്; അതിനാൽ ഇതുപയോഗിച്ച് പരിശോധിക്കുക
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
തുടർന്ന് ക്ലയന്റ് വീണ്ടും പ്രവർത്തിപ്പിക്കുക. അതിന്റെ ആദ്യ അഭ്യർത്ഥനയിൽ റെപ്ലിക്ക ആരംഭിക്കുന്നതും ഉൾപ്പെടുന്നു.

റെപ്ലിക്കയുടെ പേരുകൾ വരുന്നത് `CONTAINER_APP_REPLICA_NAME` എൻവയോൺമെന്റ് വേരിയബിളിൽ നിന്നാണ്.
സ്റ്റോർ പ്രവർത്തനങ്ങളും ട്രേസ് കോറിലേഷനും വരുന്നത്
[Log Analytics-ലെ കൺസോൾ ലോഗുകളിൽ നിന്നാണ്](https://learn.microsoft.com/azure/container-apps/log-monitoring):

```kusto
ContainerAppConsoleLogs_CL
| where ContainerAppName_s == "two-replicas"
| extend e = parse_json(Log_s)
| where tostring(e.event) == "tool_call"
| summarize calls = count(), read_tx = sum(toint(e.store_read_tx)),
    write_tx = sum(toint(e.store_write_tx)) by replica = tostring(e.replica)
```

```kusto
ContainerAppConsoleLogs_CL
| extend e = parse_json(Log_s)
| where tostring(e.trace_id) == "<trace-id>"
| project TimeGenerated, replica = tostring(e.replica), jsonrpc_id = tostring(e.jsonrpc_id),
    parent_span_id = tostring(e.parent_span_id), outcome = tostring(e.outcome)
```

Azure പോർട്ടലിൽ യഥാർത്ഥ ചെലവ് അളക്കുക: തുറക്കുക **Cost Management** > **Cost
analysis**, സ്കോപ്പ് നിങ്ങളുടെ റിസോഴ്‌സ് ഗ്രൂപ്പായി സജ്ജമാക്കുക, ഇതനുസരിച്ച് ഗ്രൂപ്പുചെയ്യുക **Meter**, ഉപയോഗിക്കുക
പ്രതിദിന ഗ്രാനുലാരിറ്റി. അതിനെ നിങ്ങളുടെ `cost_estimate.py` ഔട്ട്പുട്ടുമായി താരതമ്യം ചെയ്ത് ക്രമീകരിക്കുക
നിങ്ങളുടെ അനുമാനങ്ങൾ. ഡാറ്റ എത്താൻ ഒരു ദിവസം അനുവദിക്കുക.

എല്ലാം നീക്കം ചെയ്യുക:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

രണ്ടാമത്തെ കമാൻഡ് പ്രിന്റ് ചെയ്യുന്നത് `false` നീക്കംചെയ്യൽ പൂർത്തിയാകുമ്പോഴാണ്.

## പരിശോധിക്കുക

ടെസ്റ്റുകൾ പ്രവർത്തിപ്പിക്കുക `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

പ്രതീക്ഷിക്കുന്ന ഫലം: `7 passed`. ഓരോ ടെസ്റ്റും സ്വന്തം ജോടി റെപ്ലിക്കകൾ ആരംഭിക്കുന്നതിനാൽ,
ടെസ്റ്റ് സ്യൂട്ടിന് ഒന്നോ രണ്ടോ മിനിറ്റ് വേണ്ടിവരും. ചേർക്കുക `-s` ലാറ്റൻസി പട്ടിക കാണാൻ.

| മാനദണ്ഡം | പരിശോധന |
| --- | --- |
| കോളുകൾ രണ്ട് പ്രോസസ്സുകൾക്കിടയിൽ മാറിമാറി പോകുന്നു; ഒരു റെപ്ലിക്കയിൽ നിന്നുള്ള ഹാൻഡിൽ മറ്റൊന്നിൽ സെഷൻ ഹെഡറില്ലാതെ പ്രവർത്തിക്കുന്നു | `test_calls_alternate_and_handle_works_on_both_replicas` |
| മറ്റൊരു പ്രിൻസിപ്പലിന് രണ്ട് റെപ്ലിക്കകളിലും അനുമതി നിഷേധിക്കുന്നു; ടോക്കണില്ലാത്ത അഭ്യർത്ഥനയ്ക്ക് ലഭിക്കുന്നത് `401` | `test_other_principal_is_denied_on_either_replica` |
| ഒരു ഹാൻഡിൽ സൃഷ്ടിച്ച റെപ്ലിക്കയെ നിർത്തുക, മറ്റൊന്നിൽ പ്രവർത്തനം തുടരുക, അത് പുനരാരംഭിക്കുക, തുടർന്ന് രണ്ട് റെപ്ലിക്കകളിലും അതേ നില വായിക്കുക; bob-ന് ഇപ്പോഴും അനുമതി നിഷേധിക്കുന്നു | `test_recycling_a_replica_preserves_authorized_state` |
| കമ്മിറ്റിന് ശേഷമുള്ള ക്രാഷ് പുതിയ JSON-RPC ഉപയോഗിച്ച് വീണ്ടും ശ്രമിക്കുന്നു `id` അതേ ഓപ്പറേഷൻ കീ ഉപയോഗിച്ച്, ഇനം തനിപ്പകർപ്പാകാതെ; വ്യത്യസ്ത ആർഗ്യുമെന്റുകൾക്കായി അതേ കീ വീണ്ടും ഉപയോഗിക്കുന്നത് നിരസിക്കുന്നു | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| ഒരു ട്രേസ് ID ബാലൻസറിനെയും രണ്ട് റെപ്ലിക്കകളെയും ബന്ധിപ്പിക്കുന്നു; തെറ്റായ ഫോർമാറ്റിലുള്ള `traceparent` ഒരു പുതിയ ട്രേസ് ആരംഭിക്കുന്നു | `test_traceparent_correlates_spans_across_replicas` |
| കോൾഡ്, വാം ലാറ്റൻസി, ഓരോ റെപ്ലിക്കയിലുമുള്ള അഭ്യർത്ഥനകൾ, സ്റ്റോർ പ്രവർത്തനങ്ങൾ എന്നിവ അളക്കുകയും, മൂന്ന് രീതിയിൽ എണ്ണുകയും, ലേബൽ ചെയ്ത കണക്കിലേക്ക് നൽകുകയും ചെയ്യുന്നു | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| loopback-ന് പുറത്തായി ബന്ധിപ്പിച്ച റെപ്ലിക്ക പബ്ലിക് ഫിക്‌ചർ ടോക്കണുകൾ നിരസിക്കുന്നു | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

സ്വയം പരിശോധിക്കുക:

- കണക്ഷൻ പിശകുണ്ടായാൽ ബാലൻസറിന് ഫെയിൽഓവർ ചെയ്യാനാകുന്നതും, അഭ്യർത്ഥന അയച്ച
  ശേഷം അതിന് കഴിയാത്തതും എന്തുകൊണ്ട്?
- വീണ്ടും ശ്രമിക്കുമ്പോൾ ഓപ്പറേഷൻ കീ അതേപടി നിലനിർത്തുകയും ഇനം മാറ്റുകയും ചെയ്താൽ എന്ത്
  പ്രശ്നമുണ്ടാകും?
- പട്ടികയിലെ ഏത് സംഖ്യകളാണ് Azure-ൽ മാറുക, ഏതൊക്കെയാണ്
  അതേപടി തുടരുക?

## ഉറവിടങ്ങളുടെ ഉത്ഭവം

സ്പെസിഫിക്കേഷൻ (2026-07-28):

- [സ്റ്റേറ്റ്ലെസ്നെസ്](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  ഒപ്പം [`_meta` ട്രേസ് കോൺടെക്സ്റ്റ്](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Streamable HTTP ട്രാൻസ്‌പോർട്ട്](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [സബ്‌സ്‌ക്രിപ്ഷനുകളും റദ്ദാക്കലും](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python SDK `mcp==2.3.0`
([റിലീസ്](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, കൂടാതെ `streamable_http_app()` ഉപയോഗിച്ച്
  `stateless_http=True` ഒപ്പം `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` ക്ലയന്റിന്റെ `_meta`ഉൾപ്പെടെ,
  `traceparent`: `src/mcp/server/mcpserver/context.py` ഒപ്പം
  `src/mcp/server/context.py`.
- ഓരോ അഭ്യർത്ഥനയ്ക്കും ഒരു പുതിയ JSON-RPC `id` ഓരോ അഭ്യർത്ഥനയ്ക്കും: `src/mcp/shared/jsonrpc_dispatcher.py`.
- ഒരു `502` ബാലൻസറിൽ നിന്ന് പുറത്തുവരുന്നത് `MCPError` കോഡ് ഉപയോഗിച്ച് `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure-നെക്കുറിച്ച് Microsoft Learn-ൽ:

- [ഇൻഗ്രസ് അവലോകനം](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [സെഷൻ അഫിനിറ്റി](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  ഒപ്പം [എൻവയോൺമെന്റ് ഇൻഗ്രസ് ക്രമീകരണങ്ങൾ](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [സ്കെയിലിംഗ് നിയമങ്ങളും റെപ്ലിക്ക പരിധികളും](https://learn.microsoft.com/azure/container-apps/scale-app),
  [ഹെൽത്ത് പ്രോബുകൾ](https://learn.microsoft.com/azure/container-apps/health-probes),
  ഒപ്പം [Azure Files സ്റ്റോറേജ് മൗണ്ടുകൾ](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [ബില്ലിംഗും സൗജന്യ ക്രെഡിറ്റും](https://learn.microsoft.com/azure/container-apps/billing)
  ഒപ്പം [ബിൽറ്റ്-ഇൻ എൻവയോൺമെന്റ് വേരിയബിളുകളും](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Azure Functions ടൈംഔട്ടുകൾ](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  ഒപ്പം [HTTP ട്രിഗർ പരിധികൾ](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [ബജറ്റുകൾ സൃഷ്ടിക്കുക](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  ഒപ്പം [Log Analytics പ്രതിദിന പരിധി](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- വിലകൾ: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), ഒപ്പം
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

കോഴ്‌സ് രചയിതാക്കൾ കംപൈൽ ചെയ്യുകയും lint പരിശോധന നടത്തുകയും ചെയ്തു `infra/main.bicep` (Bicep CLI 0.49.2,
മുന്നറിയിപ്പുകളൊന്നുമില്ല) പിശകുകളില്ലാതെ പാഴ്‌സ് ചെയ്തു. പരിശോധിക്കാത്തവ: ഒരു `infra/deploy.ps1` ടെംപ്ലേറ്റിന്റെ വിന്യാസം, ഇമേജ് ബിൽഡ്, വിന്യാസ സ്ക്രിപ്റ്റിന്റെ പ്രവർത്തനം,
Azure Files-ലെ SQLite ലോക്കിംഗ്, ബജറ്റ് നീക്കംചെയ്യൽ, KQL ക്വെറികൾ, യഥാർത്ഥ ചെലവ്,
Container Apps അല്ലെങ്കിൽ Functions ദൈർഘ്യമേറിയ
സ്ട്രീമിനെ എങ്ങനെ കൈകാര്യം ചെയ്യുന്നു എന്നതും. `subscriptions/listen`
സ്ട്രീം.

## അടുത്തത് എന്ത്

തിരികെ പോകുക [ലാബ് 10-ലേക്ക്, വിന്യാസ തന്ത്രങ്ങൾ](../README.md), അല്ലെങ്കിൽ വായിക്കുക
[സ്റ്റേറ്റ്ലെസ് MCP ആപ്ലിക്കേഷൻ സ്കെയിൽ ചെയ്യുക](../../../05-AdvancedTopics/mcp-scaling/README.md)
പ്രൊഡക്ഷൻ പാറ്റേണുകൾക്കായി.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->