# രണ്ട് യഥാർത്ഥ റെപ്ലിക്കകളിൽ ഒരേ കോൾ പ്രവർത്തിപ്പിക്കുക

> ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ഈ ഐച്ഛിക പാഠം വിപുലീകരിക്കുന്നത് [lab 10, deployment strategies](../README.md). നിങ്ങൾ ആരംഭിക്കുന്നത്
രണ്ട് MCP സെർവറുകൾ വ്യത്യസ്ത ഓപ്പറേറ്റിങ് സിസ്റ്റം പ്രക്രിയകളായി, അവയ്ക്ക് മുന്നിൽ ഒരു റൗണ്ട്-റോബിൻ പ്രോക്സി സ്ഥാപിച്ച്
അവയ്ക്ക് ഒരൊറ്റ പങ്കിട്ട സ്റ്റോർ നൽകുന്നു. തുടർന്ന് അവയിലൊന്നിനെ ഉദ്ദേശ്യപൂർവം തകരാറിലാക്കി
നിങ്ങളുടെ ക്ലയന്റിന് അത് മനസ്സിലാകുന്നില്ലെന്ന് പരിശോധിക്കുന്നു.

രണ്ട് ജീവനക്കാരും ഒരു റാക്കും ഉള്ള കോട്ട് ചെക്കിനെക്കുറിച്ച് ചിന്തിക്കുക. നിങ്ങളുടെ ടിക്കറ്റ് നമ്പർ
ഒരു ജീവനക്കാരന്റെ ഓർമ്മയിലല്ല, റാക്കിലാണ്; അതിനാൽ ഏത് ജീവനക്കാരനും നിങ്ങളുടെ
കോട്ട് എടുത്തുതരാം. എന്നാലും ടിക്കറ്റ് നിങ്ങളുടേതാണെന്ന് ജീവനക്കാരൻ പരിശോധിക്കും. ഒരാൾ
വിശ്രമത്തിന് പോയാലും, മറ്റേയാൾ അതേ റാക്കിൽനിന്ന് ജോലി തുടരും.

പ്രാദേശിക ഭാഗത്തിന് 45–60 മിനിറ്റ് അനുവദിക്കുക. Azure ഭാഗം ഐച്ഛികമാണ്.

## നിങ്ങൾ പഠിക്കുന്നത്

- 2026-07-28-ലെ സെർവറിന് സെഷൻ അഫിനിറ്റി ആവശ്യമില്ലാത്തതെന്തുകൊണ്ടെന്നും അതിന് പകരം എന്താണുള്ളതെന്നും.
- ഒരു സെർവർ നൽകിയ ഹാൻഡിൽ അത് സൃഷ്ടിച്ച ക്ലയന്റുമായി എങ്ങനെ ബന്ധിതമായി നിലനിൽക്കുന്നു,
  ഓരോ റെപ്ലിക്കയിലും.
- ഒരു റെപ്ലിക്ക കമ്മിറ്റ് ചെയ്തതിന് ശേഷം തകരാറിലാകുമ്പോൾ സുരക്ഷിതമായി എങ്ങനെ വീണ്ടും ശ്രമിക്കാം: പുതിയ JSON-RPC
  `id`, അതേ ആപ്ലിക്കേഷൻ ഓപ്പറേഷൻ കീ, ഡ്യൂപ്ലിക്കേറ്റ് സൈഡ് ഇഫക്റ്റ് ഇല്ലാതെ.
- ഒരു W3C `traceparent` യിൽ `_meta` വ്യത്യസ്ത
  റെപ്ലിക്കകളിൽ നിന്നുള്ള സ്പാനുകൾ എങ്ങനെ ചേർക്കാമെന്ന്.
- കോൾഡ്, വോം ലാറ്റൻസി, ഓരോ റെപ്ലിക്കയിലെയും കോളുകൾ, സ്റ്റോർ
  ഓപ്പറേഷനുകൾ എന്നിവ അളന്ന്, ആ എണ്ണങ്ങളെ ചെലവ് *കണക്കാക്കി*.
- ദീർഘമായ `subscriptions/listen` സ്ട്രീമും സർവർലെസ് സമയപരിധികളും എങ്ങനെ
  വ്യത്യസ്ത ദിശകളിലേക്ക് വലിക്കുന്നുവെന്ന്.

## മുൻവ്യവസ്ഥകൾ

- പൂർത്തിയാക്കുക [സ്റ്റേറ്റ്ലെസ് അഭ്യർത്ഥനകളും വ്യക്തമായ ഹാൻഡിലുകളും](../../../03-GettingStarted/17-stateless-core/README.md).
  ഈ ലാബ് അതിലെ ഇൻ-പ്രോസസ് റെപ്ലിക്കകളെ യഥാർത്ഥ പ്രക്രിയകളിലേക്ക് മാറ്റുന്നു.
- വായിക്കുക [സബ്സ്ക്രിപ്ഷനുകളും മാറ്റ ഇവന്റുകളും](../../../03-GettingStarted/19-subscriptions/README.md)
  ഈ ലാബിലെ താരതമ്യ പട്ടികയ്ക്കായി.
- CPython 3.13.17 (കോഴ്‌സിന്റെ ലക്ഷ്യ പതിപ്പ്) കൂടാതെ `mcp==2.3.0`. രേഖപ്പെടുത്തിയ റൺകൾ
  താഴെ CPython 3.13.14-ഉം Windows-ഉം ഉപയോഗിച്ചു.
- പ്രാദേശിക ഭാഗത്തിന് Docker, ക്ലൗഡ് അക്കൗണ്ട്, മോഡൽ API, അല്ലെങ്കിൽ ക്രെഡൻഷ്യലുകൾ ആവശ്യമില്ല.

## ഫിക്‌ചർ എങ്ങനെ ഒത്തുചേരുന്നു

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

| ഫയൽ | പങ്ക് |
| --- | --- |
| `server.py` | ഒരു റെപ്ലിക്ക. JSON പ്രതികരണങ്ങളുള്ള സ്റ്റേറ്റ്ലെസ് Streamable HTTP `MCPServer` ഉപയോഗിച്ച്. ടൂളുകൾ `create_basket`, `add_item`, കൂടാതെ `view_basket`. ഒരു ബെയറർ ടോക്കണിനെ ഒരു പ്രിൻസിപ്പലുമായി ബന്ധിപ്പിച്ച്, ചേർക്കുന്നു `x-replica` യും `x-replica-pid` പ്രതികരണ ഹെഡറുകളും, കൂടാതെ ലഭ്യമാക്കുന്നു `/healthz`. |
| `balancer.py` | ഒരു ചെറിയ റൗണ്ട്-റോബിൻ റിവേഴ്‌സ് പ്രോക്സി. ഇത് ഒരു ക്ലയന്റിനെയും ഒരു റെപ്ലിക്കയുമായി പിൻചെയ്യുന്നില്ല. ബന്ധിപ്പിക്കാൻ കഴിയുന്നില്ലെങ്കിൽ അടുത്ത റെപ്ലിക്കയെ പരീക്ഷിക്കുന്നു. അഭ്യർത്ഥന അയച്ചതിനുശേഷം ഒരു റെപ്ലിക്ക തകരാറിലായാൽ, ഇത് നൽകുന്നത് `502` കൂടെ `x-upstream-error: after-send`കാരണം ടൂൾ കമ്മിറ്റ് ചെയ്തോ എന്ന് ഇതിന് അറിയാനാവില്ല. |
| `fleet.py` | രണ്ട് റെപ്ലിക്കകളും ബാലൻസറും താൽക്കാലിക loopback പോർട്ടുകളിൽ ആരംഭിച്ച്, കാത്തിരിക്കുന്നു `/healthz` ഒരു സമയപരിധിയോടെ, ഒരു റെപ്ലിക്കയെ നിർത്തുകയോ പുനരാരംഭിക്കുകയോ ചെയ്യുന്നു. |
| `client.py` | സാഹചര്യം പ്രവർത്തിപ്പിക്കുകയും, ഓരോ അഭ്യർത്ഥനയും കൈകാര്യം ചെയ്ത റെപ്ലിക്ക രേഖപ്പെടുത്തുകയും, സുരക്ഷിതമായി വീണ്ടും ശ്രമിക്കുകയും, അളവുകൾ പ്രിന്റ് ചെയ്യുകയും ചെയ്യുന്നു. |
| `cost_estimate.py` | അളന്ന എണ്ണങ്ങളെ ലേബൽ ചെയ്ത ചെലവ് കണക്കാക്കി മാറ്റുന്നു. |
| `test_two_replicas.py` | ഇൻവേറിയന്റുകൾ തെളിയിക്കുന്ന ഏഴ് ടെസ്റ്റുകൾ. |
| `Dockerfile`, `../infra/` | ഐച്ഛിക Azure Container Apps ഡിപ്ലോയ്‌മെന്റ്. കോഴ്‌സ് രചയിതാക്കൾ പ്രവർത്തിപ്പിച്ചിട്ടില്ല. |

ബാലൻസർ ക്ലയന്റ്-സൈഡ് റൗണ്ട്-റോബിനായല്ല, ഒരു പ്രത്യേക പ്രക്രിയയായാണ്. ഒരു
ക്ലയന്റ്-സൈഡ് ലൂപ്പിന് റെപ്ലിക്കകൾ സ്വയം തിരഞ്ഞെടുക്കാമെങ്കിലും, അപ്പോൾ നിങ്ങളുടെ ക്ലയന്റിന് റെപ്ലിക്കകളെക്കുറിച്ച് അറിയേണ്ടിവരും
—യഥാർത്ഥ ലോഡ് ബാലൻസർ മറച്ചുവയ്ക്കുന്നതും അതുതന്നെയാണ്. പ്രോക്സി ഉപയോഗിക്കുമ്പോൾ,
Azure-ൽ സംഭവിക്കുന്നതുപോലെ ക്ലയന്റിന് ഒരൊറ്റ URL മാത്രമേ കാണൂ.

## പ്രവർത്തിപ്പിക്കുക

റിപ്പോസിറ്ററിയുടെ റൂട്ട് ഡയറക്ടറിയിൽ നിന്ന്:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

macOS അല്ലെങ്കിൽ Linux-ൽ, ഉപയോഗിക്കുക `python3` ഇത് `python` നിങ്ങളുടെ പാത്തിൽ ഇല്ലെങ്കിൽ.

### പ്രതീക്ഷിക്കുന്ന ഔട്ട്പുട്ട്

പ്രോസസ് ID-കൾ, പോർട്ടുകൾ, ട്രേസ് ID-കൾ, സമയങ്ങൾ എന്നിവ ഓരോ റണ്ണിലും വ്യത്യസ്തമായിരിക്കും. റെപ്ലിക്ക
ക്രമം ഇതിൽ നിന്ന് ആരംഭിക്കാം `B`. രേഖപ്പെടുത്തിയ ഒരു റണ്ണിൽ നിന്നുള്ളത് ഇതാ:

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

ഓരോ `[A#9:502 -> B#10:200]` ട്രെയിലും റെപ്ലിക്ക, JSON-RPC `id`, കൂടാതെ
ഓരോ ശ്രമത്തിനുമുള്ള HTTP സ്റ്റാറ്റസ് എന്നിവ കാണിക്കുന്നു. നിർത്തിയ പ്രോസസിനുള്ള Windows എക്സിറ്റ് കോഡ്
`1`ആണ്. എക്സിറ്റ് കോഡ് `70` ഒരു റെപ്ലിക്ക
കമ്മിറ്റ് ചെയ്തതിനുശേഷം തകരാറിലാക്കുന്ന ടെസ്റ്റ് ഹുക്കിൽ നിന്നാണ് ലഭിക്കുന്നത്.

## സെഷൻ അഫിനിറ്റി ആവശ്യമില്ലാത്തതെന്തുകൊണ്ട്

MCP-യെ സ്റ്റേറ്റ്ലെസ് പ്രോട്ടോക്കോളായി സ്പെസിഫിക്കേഷൻ നിർവചിക്കുന്നു. ഇതിൽ
[സ്റ്റേറ്റ്ലെസ് സ്വഭാവം](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
സെർവറുകൾ **ചെയ്യരുത്** ഒരു ക്ലയന്റ് അതേ കണക്ഷനോ
പ്രക്രിയയോ വീണ്ടും ഉപയോഗിക്കണമെന്ന് ആവശ്യപ്പെടുക; അഭ്യർത്ഥനകൾക്കിടയിൽ നിലനിൽക്കുന്ന സ്റ്റേറ്റ് **നിർബന്ധമായും** ഓരോ അഭ്യർത്ഥനയിലും ക്ലയന്റ് കൈമാറുന്ന വ്യക്തമായ
ഐഡന്റിഫയർ ഉപയോഗിച്ച് പരാമർശിക്കപ്പെടണം. അതേസമയം
[Streamable HTTP ട്രാൻസ്‌പോർട്ട്](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
പ്രോട്ടോക്കോൾ-തല സെഷനുകൾ നീക്കംചെയ്തു; അതിനാൽ റൂട്ടുചെയ്യാൻ `Mcp-Session-Id` ഒന്നുമില്ല.

അതിനാൽ നിങ്ങളുടെ കോഡിന് രണ്ട് ജോലികളുണ്ട്:

1. **പ്രക്രിയയ്ക്ക് പുറത്തായി സ്റ്റേറ്റ് സൂക്ഷിക്കുക.** രണ്ട് റെപ്ലിക്കകളും ഒരേ SQLite ഫയൽ തുറക്കുന്നു.
   ഓരോ ടൂൾ കോളും സ്വന്തമായി ഒരു ഹ്രസ്വ ട്രാൻസാക്ഷൻ തുറക്കുന്നു; എഴുത്തുകൾ ഉപയോഗിക്കുന്നത്
   `BEGIN IMMEDIATE`ആയതിനാൽ രണ്ട് പ്രക്രിയകളും പകുതി എഴുത്തുകൾ പരസ്പരം ഇടകലർത്തില്ല.
2. **ഒരു ഹാൻഡിലിന്റെ ഓരോ ഉപയോഗവും അംഗീകരിക്കുക.** `create_basket` ഒരു
   പ്രവചിക്കാനാകാത്ത `basket_id`തിരികെ നൽകുന്നു; അതിന്റെ ഉടമയായ പ്രിൻസിപ്പലിനെ സ്റ്റോർ രേഖപ്പെടുത്തുന്നു
   അത്. `view_basket` യും `add_item` ബാസ്‌കറ്റ് കണ്ടെത്തുന്നു *യും* ഉടമയെയും. മറ്റൊരാളുടെ ബാസ്‌കറ്റിനായി bob
   അതേ `Basket unavailable` ഉത്തരം ലഭിക്കും; നിലവിലില്ലാത്ത
   ബാസ്‌കറ്റിനും അതേ മറുപടിയാണ് ലഭിക്കുക. അതിനാൽ ഒരു ഹാൻഡിൽ
   യഥാർത്ഥമാണെന്ന് പിശക് സ്ഥിരീകരിക്കുന്നില്ല.

രണ്ട് ജോലികളും കോഡിലും ഡാറ്റയിലുമുള്ളതിനാൽ, Azure Container Apps-ലെ
[സെഷൻ അഫിനിറ്റി](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
സ്ഥിരസ്ഥിതിയിൽ തന്നെ തുടരുന്നു, `none`.

## ഒരു റെപ്ലിക്ക പുനഃചംക്രമണം ചെയ്ത് സ്റ്റേറ്റ് നിലനിർത്തുക

`fleet.kill("A")` റെപ്ലിക്ക A-യുടെ പ്രക്രിയ അവസാനിപ്പിക്കുന്നു. ബാലൻസറിന്റെ കണക്ഷൻ ശ്രമം
പരാജയപ്പെടുന്നതിനാൽ, ഇത് അഭ്യർത്ഥന B-യിലേക്ക് അയയ്ക്കുന്നു; B സ്റ്റോറിൽനിന്ന് ബാസ്‌കറ്റ് വായിക്കുന്നു.
`fleet.restart("A")` പുതിയ പ്രോസസ് ID-യും പുതിയ
പോർട്ടും ഉള്ള ഒരു പുതിയ പ്രക്രിയ ആരംഭിക്കുന്നു; പുതിയ വിലാസം ബാലൻസറിനെ അറിയിക്കുന്നു. തുടർന്ന് പുനരാരംഭിച്ച A, താൻ സൃഷ്ടിക്കുന്നത് കണ്ടിട്ടില്ലാത്ത ഒരു
ബാസ്‌കറ്റ് നൽകുന്നു. ഇതാണ് സ്കെയിൽ-ഔട്ട് ഗുണം: ഒരു റെപ്ലിക്കയും
ഒന്നിന്റെയും ഉടമയല്ല.

## ഡ്യൂപ്ലിക്കേറ്റ് സൈഡ് ഇഫക്റ്റില്ലാതെ വീണ്ടും ശ്രമിക്കുക

കമ്മിറ്റ് ചെയ്തശേഷം മറുപടി നൽകുന്നതിന് മുമ്പ് തകരാറിലാകുന്ന റെപ്ലിക്കയാണ് അപകടകരമായ പരാജയം.
ടെസ്റ്റ് ഹുക്ക് ഇത് കൃത്യമായി ചെയ്യുന്നത് `cheese` കോളിനാണ്:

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

രണ്ട് നിയമങ്ങൾ വീണ്ടും ശ്രമിക്കുന്നത് സുരക്ഷിതമാക്കുന്നു:

- **ഓരോ ശ്രമത്തിനും പുതിയ JSON-RPC `id` ഉണ്ടാക്കുക.** ഇത് `id` ഒരു പ്രതികരണത്തെ
  അതിന്റെ അഭ്യർത്ഥനയുമായി മാത്രം ബന്ധിപ്പിക്കുന്നു. അയച്ചയാൾ ഇപ്പോഴും മറുപടിക്കായി കാത്തിരിക്കുന്ന ഏത് അഭ്യർത്ഥനയിൽനിന്നും ഇത് വ്യത്യസ്തമായിരിക്കണമെന്ന് സ്പെസിഫിക്കേഷൻ ആവശ്യപ്പെടുന്നു; ജോലി
  നേരത്തേ നടന്നിട്ടുണ്ടോ എന്നതിനെക്കുറിച്ച് ഇത് ഒന്നും പറയുന്നില്ല. SDK ഓരോ ശ്രമത്തിനും
  പുതിയ `id` ഒന്ന് നൽകുന്നു; അതിനാൽ ഡ്യൂപ്ലിക്കേറ്റുകൾ കണ്ടെത്താൻ
  ഇത് `id` ഉപയോഗിക്കരുത്.
- **അതേ ഉദ്ദേശ്യത്തിന് അതേ ഓപ്പറേഷൻ കീ ഉപയോഗിക്കുക.** `add_item` കൂടാതെ
  `create_basket` ഒരു `operation_key`ആവശ്യപ്പെടുക. സ്റ്റോർ ഓരോ പ്രിൻസിപ്പലിനും കീ, ആർഗ്യുമെന്റുകളുടെ ഫിംഗർപ്രിന്റ്, ഫലം എന്നിവ ഒരേ
  ട്രാൻസാക്ഷനിൽ മാറ്റത്തോടൊപ്പം സൂക്ഷിക്കുന്നു. അതേ ആർഗ്യുമെന്റുകളുള്ള ആവർത്തിച്ച അഭ്യർത്ഥന
  സംഭരിച്ച ഫലം തിരികെ നൽകുന്നു; അതിൽ
  ഉൾപ്പെടുന്നു `replayed: true`. ആവർത്തിച്ച അഭ്യർത്ഥനയിൽ *വ്യത്യസ്ത* ആർഗ്യുമെന്റുകളുണ്ടെങ്കിൽ, അത്
  ഉപയോഗിച്ച് നിരസിക്കുന്നു `Operation key already used for a different request`.

`client.py` റീഡ്-ഓൺലി ടൂളുകളിലോ ഓപ്പറേഷൻ കീ നൽകിയ കോളുകളിലോ മാത്രമേ വീണ്ടും ശ്രമിക്കൂ.
കീകളും ബാസ്‌കറ്റുകളും കാലഹരണപ്പെടുന്നതിനാൽ സ്റ്റോറിന്റെ വലുപ്പം നിയന്ത്രിതമായി തുടരും.

## റെപ്ലിക്കകൾക്കിടയിലെ ട്രേസുകൾ പരസ്പരം ബന്ധിപ്പിക്കുക

സ്പെസിഫിക്കേഷൻ സംവരണം ചെയ്യുന്നത് `traceparent`, `tracestate`, കൂടാതെ `baggage` കീകളാണ്
ഇതിൽ [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
W3C Trace Context-നായി. `client.py` ഒരു ഓപ്പറേഷൻ മുഴുവനും ഒരൊറ്റ ട്രേസ് ID-യും ഓരോ ശ്രമത്തിനും പുതിയ സ്പാൻ ID-യും അയയ്ക്കുന്നു: `cheese`
പ്രോക്സി കൈമാറിയ ട്രേസ് ID രേഖപ്പെടുത്തുന്നു; ഓരോ റെപ്ലിക്കയും ഒരു JSON

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

ലോഗ് വരി എഴുതുന്നു; അതിൽ
`tool_call` , കൂടാതെ `trace_id`, `parent_span_id`, `jsonrpc_id`ഉൾപ്പെടുന്നു
`operation_key`. പ്രതീക്ഷിക്കുന്ന ഔട്ട്പുട്ടിൽ, റെപ്ലിക്ക A കമ്മിറ്റ് ചെയ്ത
ശ്രമവും റെപ്ലിക്ക B റീപ്ലേയും രേഖപ്പെടുത്തി; രണ്ടിലും ഒരേ ട്രേസ്
`ba68082fee58d280957fa593d06a6a0d`ഉണ്ട്. ആ ID തിരഞ്ഞാൽ രണ്ട് സ്പാനുകളും ലഭിക്കും.
തെറ്റായ ഫോർമാറ്റിലുള്ള `traceparent` അവഗണിക്കപ്പെടുകയും റെപ്ലിക്ക പുതിയ ട്രേസ് ആരംഭിക്കുകയും ചെയ്യുന്നു.

ഈ ലാബ് OpenTelemetry സ്പാനുകൾ എക്സ്പോർട്ട് ചെയ്യുന്നതിനുപകരം ലോഗ് വരികളാണ് എഴുതുന്നത്; അതിനാൽ
ഒരു കളക്ടർ ഇല്ലാതെയും അവ വായിക്കാം. ഫീൽഡ് പേരുകൾ
ഒരു എക്സ്പോർട്ടർ അയയ്ക്കുന്ന പേരുകളുമായി പൊരുത്തപ്പെടുന്നു.

## ലാറ്റൻസി, കോളുകൾ, സ്റ്റോർ ഓപ്പറേഷനുകൾ എന്നിവ അളക്കുക

ലാറ്റൻസി പട്ടികയിൽ ഓരോ റെപ്ലിക്ക *പ്രക്രിയയ്ക്കും*, ഒരു വരിയുണ്ട്; അതിനാൽ പുനരാരംഭിച്ച റെപ്ലിക്കയ്ക്ക്
പുതിയ വരി ലഭിക്കും:

- **ആരംഭ സമയം (മി.സെ.)**: പ്രക്രിയ സൃഷ്ടിക്കുന്നതുമുതൽ ആരോഗ്യകരമായ `/healthz`.
- **കോൾഡ് സമയം (മി.സെ.)**: ആ പ്രക്രിയ കൈകാര്യം ചെയ്ത ആദ്യ MCP അഭ്യർത്ഥന.
- **വോം p50 സമയം (മി.സെ.)**: ബാക്കിയുള്ളവയുടെ മധ്യകമാണ്.
- **അഭ്യർത്ഥനകളും** സ്റ്റോർ ഓപ്പറേഷനുകളും **എണ്ണുന്നത്**: ക്ലയന്റും ഓരോ
  റെപ്ലിക്കയുടെ `/stats` റൂട്ടും ലോഗ് വരികളും ഉപയോഗിച്ചാണ്. ടെസ്റ്റുകൾ പരിശോധിക്കുന്നത്
  മൂന്നും ഒരേ എണ്ണമാണെന്നാണ്.

ഇവ ഒരു യന്ത്രത്തിലെ loopback അളവുകളാണ്. ഇന്റർപ്രെറ്റർ ആരംഭം പോലുള്ള സമയം എവിടേക്ക് പോകുന്നു എന്ന് ഇവ കാണിക്കുന്നു,
എന്നാൽ ഇവ ക്ലൗഡ് ലാറ്റൻസി അല്ല. ടെസ്റ്റുകൾ സമയപരിധികളല്ല, ഇൻവേറിയന്റുകളാണ് പരിശോധിക്കുന്നത്: രണ്ട് റെപ്ലിക്കകളും സേവനം നൽകി, സ്റ്റേറ്റ് നിലനിന്നു.
രണ്ടും റെപ്ലിക്കകളും സേവനം നൽകി, സ്റ്റേറ്റ് നിലനിന്നു.

## അളന്നതിന്റെ അടിസ്ഥാനത്തിൽ ചെലവ് കണക്കാക്കുക

`cost_estimate.py` ഒരു **കണക്കാണ്**, എഞ്ചിനീയറിങ് രീതിയെന്ന ലേബലോടെ. ഇത്
ബില്ലോ വിലപ്പട്ടികയോ പ്രോട്ടോക്കോൾ ആവശ്യകതയോ അല്ല:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

വിലകൾ മാറുകയും മേഖലയെയും കറൻസിയെയും ആശ്രയിക്കുകയും ചെയ്യുന്നതിനാൽ കോഴ്‌സ് അവ നൽകുന്നില്ല.
പകർത്തുക `prices.example.json` ലേക്ക് `prices.json`, യൂണിറ്റ് വിലകൾ പൂരിപ്പിക്കാൻ ലിങ്ക് ചെയ്ത Azure വിലനിർണ്ണയ പേജുകൾ ഉപയോഗിച്ച്, തുടർന്ന് പ്രവർത്തിപ്പിക്കുക:
കണക്ക് ഇതുമായി പൊരുത്തപ്പെടുന്ന vCPU, മെമ്മറി വലുപ്പങ്ങളാണ് ഉപയോഗിക്കുന്നത്

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

. ഇത് `infra/main.bicep`പ്രതിമാസ സൗജന്യ ആനുകൂല്യം കുറയ്ക്കുന്നില്ല, കാരണം ആ ആനുകൂല്യം നിങ്ങളുടെ സബ്സ്ക്രിപ്ഷനിലെ എല്ലാ
ആപ്പുകളും പങ്കിടുന്നതാണ്. തിരക്കുള്ള ആപ്പിന് ലീനിയർ സ്കെയിലിങ് കമ്പ്യൂട്ട് ചെലവ് കൂടുതലായി കണക്കാക്കും;
എന്നാൽ
നിഷ്‌ക്രിയ റെപ്ലിക്കകൾ പ്രവർത്തിപ്പിച്ചുകൊണ്ടിരിക്കുമ്പോൾ ചെലവ് കുറച്ചുകാണിക്കും. അതിനാൽ ഡിപ്ലോയ് ചെയ്താൽ `minReplicas` യഥാർത്ഥ കണക്കുകളുമായി താരതമ്യം ചെയ്യുക.
വ്യത്യസ്തമാണ്: പ്രതികരണം തുറന്നുതന്നെ തുടരുന്ന ഒരൊറ്റ അഭ്യർത്ഥനയാണത്.

## ദീർഘകാലം തുറന്നിരിക്കുന്ന സ്ട്രീമുകളും ഹോസ്റ്റിങ് പരിധികളും

ഹ്രസ്വ ടൂൾ കോളുകൾ മിക്കവാറും എല്ലാ ഹോസ്റ്റുകളിലും പ്രവർത്തിക്കും. ഒരു `subscriptions/listen` സ്ട്രീം
വ്യത്യസ്തമാണ്: പ്രതികരണം തുറന്നുതന്നെ തുടരുന്ന ഒരൊറ്റ അഭ്യർത്ഥനയാണത്.

| ചോദ്യം | `subscriptions/listen` (പ്രോട്ടോക്കോൾ) | Azure Container Apps | Azure Functions, HTTP ട്രിഗർ |
| --- | --- | --- | --- |
| ഒരു അഭ്യർത്ഥന എത്രനേരം നീണ്ടുനിൽക്കാം? | പ്രോട്ടോക്കോളിൽ പരമാവധി പരിധിയില്ല. ക്ലയന്റ് റദ്ദാക്കുന്നതുവരെ, സെർവർ അവസാനിപ്പിക്കുന്നതുവരെ, അല്ലെങ്കിൽ ട്രാൻസ്‌പോർട്ട് അടയുന്നതുവരെ സ്ട്രീം തുറന്നിരിക്കും. | ഇൻഗ്രസിലെ [അഭ്യർത്ഥന സമയപരിധി 240 സെക്കൻഡാണ്](https://learn.microsoft.com/azure/container-apps/ingress-overview). ബിൽ ഈടാക്കുന്ന സമർപ്പിത വർക്ക്‌ലോഡ് പ്രൊഫൈലിൽ പ്രവർത്തിക്കുന്ന പ്രീമിയം ഇൻഗ്രസ് നൽകുന്നത് [4–30 മിനിറ്റ് നിഷ്‌ക്രിയ അഭ്യർത്ഥന സമയപരിധിയാണ്](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (സ്ഥിരസ്ഥിതി 4 മിനിറ്റ്). | ഒരു HTTP-ട്രിഗർ ഫംഗ്ഷൻ മറുപടി നൽകേണ്ടത് [230 സെക്കൻഡിനുള്ളിലാണ്](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) എല്ലാ പ്ലാനുകളിലും. അതിനുശേഷം കോളറിന് ലഭിക്കുന്നത് `502` ആണ്; ഫംഗ്ഷൻ പ്രവർത്തിച്ചുകൊണ്ടിരിക്കും. |
| പ്രത്യേക നിർവഹണ പരിധി | ഒന്നുമില്ല. | ഇൻഗ്രസ് പരിധിക്കപ്പുറം ഓരോ അഭ്യർത്ഥനയ്ക്കും പരിധിയില്ല. സ്കെയിൽ-ഇൻ ചെയ്യുന്നതുവരെ റെപ്ലിക്കകൾ പ്രവർത്തിക്കും. | ഫംഗ്ഷൻ സമയപരിധി: Consumption-ൽ സ്ഥിരസ്ഥിതി 5 മിനിറ്റ്, പരമാവധി 10 മിനിറ്റ്. Flex Consumption, Premium, Dedicated എന്നിവയിൽ സ്ഥിരസ്ഥിതി 30 മിനിറ്റ്. |
| സ്ട്രീം അപ്രതീക്ഷിതമായി അവസാനിച്ചാൽ എന്ത് സംഭവിക്കും? | ട്രാൻസ്‌പോർട്ട് [പൂർത്തീകരണ ഫലമില്ലാതെ അടയുന്നു](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). ക്ലയന്റ് വീണ്ടും ബന്ധിപ്പിക്കാം, വീണ്ടും അയയ്ക്കണം `subscriptions/listen` , കൂടാതെ നിലവിലെ സ്റ്റേറ്റ് വീണ്ടും ലഭ്യമാക്കണം; алдсан അറിയിപ്പുകൾ വീണ്ടും അയയ്ക്കില്ല. | അതേ പ്രോട്ടോക്കോൾ നിയമങ്ങളാണ്. സ്കെയിൽ-ഇൻ അല്ലെങ്കിൽ പുതിയ റിവിഷനും തുറന്ന സ്ട്രീമുകൾ അവസാനിപ്പിക്കാം. | അതേ പ്രോട്ടോക്കോൾ നിയമങ്ങളാണ്; ഈ പ്രശ്നം കൂടുതലായി സംഭവിക്കും. |
| ഈ ലാബിന് അനുയോജ്യത | ഉപയോഗിച്ചിട്ടില്ല. ഈ ലാബിലെ ടൂളുകൾ ഹ്രസ്വ കോളുകളാണ്. | ഹ്രസ്വ കോളുകൾക്ക് യോജ്യം. ദീർഘ സ്ട്രീമുകൾക്കായി വീണ്ടും ബന്ധിപ്പിച്ച് ഡാറ്റ വീണ്ടും ലഭ്യമാക്കുന്ന ക്ലയന്റ് വേണം. | ഹ്രസ്വ കോളുകൾക്ക് യോജ്യം. ദീർഘകാലം തുറന്നിരിക്കുന്ന ലിസൻ സ്ട്രീം HTTP പരിധിക്ക് യോജിച്ചതല്ല. |

ഹോസ്റ്റിങ് പരിധികൾ പ്ലാറ്റ്‌ഫോമിനെക്കുറിച്ചുള്ള വസ്തുതകളാണ്. ഇടയ്ക്കിടെ വീണ്ടും കണക്റ്റ് ചെയ്യുന്നത് അംഗീകരിക്കണോ എന്നത്
എഞ്ചിനീയറിങ് രീതിയാണ്, പ്രോട്ടോക്കോൾ ആവശ്യകതയല്ല. 240 സെക്കൻഡ്
Container Apps പരിധി ഇവന്റുകൾ അയച്ചുകൊണ്ടിരിക്കുന്ന സ്ട്രീം മുറിക്കുന്നുണ്ടോ എന്ന് ഇവിടെ
പരിശോധിച്ചിട്ടില്ല. അതിനെ ആശ്രയിക്കുന്നതിന് മുമ്പ് നിങ്ങളുടെ സ്വന്തം ഡിപ്ലോയ്‌മെന്റിൽ പരീക്ഷിക്കുക.

## ഐച്ഛികം: കുറഞ്ഞ ചെലവിൽ Azure Container Apps-ലേക്ക് ഡിപ്ലോയ് ചെയ്യുക

> [!IMPORTANT]
> **സ്ഥിരീകരിക്കാത്ത ഡിപ്ലോയ്‌മെന്റ്.** കോഴ്‌സ് രചയിതാക്കൾ കംപൈൽ ചെയ്ത് ലിന്റ് ചെയ്തത്
> `infra/main.bicep` Bicep CLI 0.49.2 ഉപയോഗിച്ചാണ്; എന്നാൽ ഇമേജ് ബിൽഡ് ചെയ്യുകയോ
> ഇത് വിന്യസിക്കുക. ഈ ഘട്ടങ്ങൾ നിരക്കുകൾ ഈടാക്കുന്ന വിഭവങ്ങൾ സൃഷ്ടിക്കുന്നു: ഒരു Basic
> കണ്ടെയ്‌നർ രജിസ്ട്രി, ഒരു സ്റ്റോറേജ് അക്കൗണ്ട്, ഒരു Log Analytics വർക്ക്‌സ്‌പേസ്, ഒരു
> കണ്ടെയ്‌നർ ആപ്പ്. ബജറ്റ് മുന്നറിയിപ്പുകൾ അയയ്ക്കും, എന്നാൽ ചെലവ് തടയില്ല; ചെലവിന്റെ
> ഡാറ്റ വരാൻ 8–24 മണിക്കൂർ വരെ വൈകാം. പൂർത്തിയാകുമ്പോൾ എല്ലാം നീക്കം ചെയ്യുക.

`infra/main.bicep` വിന്യാസം ചെറുതായി നിലനിർത്തുന്നു:

- `minReplicas: 0` സ്ഥിരസ്ഥിതിയായി, അതിനാൽ ആപ്പ് [പൂജ്യത്തിലേക്ക് സ്കെയിൽ ചെയ്യുന്നു](https://learn.microsoft.com/azure/container-apps/scale-app)
  നിഷ്ക്രിയമായിരിക്കുമ്പോൾ ഉപയോഗ നിരക്കുകളൊന്നുമില്ല.
- `maxReplicas: 2`, ടെംപ്ലേറ്റ് അനുവദിക്കുന്ന പരമാവധി.
- സെഷൻ അഫിനിറ്റി `none`, സിംഗിൾ റിവിഷൻ മോഡ്, കൂടാതെ ഓരോ
  റെപ്ലിക്കയ്ക്കും 0.25 vCPUയും 0.5 GiBയും.
- Log Analytics-ൽ പ്രതിദിന ഇൻജഷൻ പരിധിയും 30 ദിവസത്തെ ഡാറ്റാ നിലനിർത്തലും.
- യഥാർത്ഥ ചെലവിന്റെ 50%, 90% എന്നിവയിലും പ്രവചിച്ച ചെലവിന്റെ
  100%ലും മുന്നറിയിപ്പുകൾ നൽകുന്ന പ്രതിമാസ ബജറ്റ്.
- മാനേജ് ചെയ്ത ഐഡന്റിറ്റി ഉപയോഗിച്ച് ഇമേജ് പിൻവലിക്കുകയും, ക്രമരഹിതമായ ബെയറർ ടോക്കണുകൾ
  സീക്രെറ്റായി കൈമാറുകയും ചെയ്യുന്നു. പബ്ലിക് ഫിക്‌ചർ ടോക്കണുകളുമായി ലൂപ്പ്ബാക്കിന് പുറത്തുനിന്ന്
  സെർവർ ആരംഭിക്കുന്നത് നിരസിക്കുന്നു.

> [!WARNING]
> ടെംപ്ലേറ്റ് SQLite ഫയൽ Azure Files ഷെയറിൽ മൗണ്ട് ചെയ്യുന്നു. ഇത്
> ഈ പരീക്ഷണത്തിൽ ചലിക്കുന്ന ഘടകങ്ങളെ ഒന്നായി പരിമിതപ്പെടുത്തുന്നു; എന്നാൽ നെറ്റ്‌വർക്ക് ഫയൽ സിസ്റ്റത്തിലെ SQLite
> കുറഞ്ഞ സമകാലിക അഭ്യർത്ഥനകൾക്കു മാത്രമേ സുരക്ഷിതമായിരിക്കൂ; കാണുക
> [SQLite-ന്റെ സ്വന്തം മാർഗ്ഗനിർദ്ദേശം](https://www.sqlite.org/useovernet.html). യഥാർത്ഥ
> ട്രാഫിക്കിനായി, ഇതേ സ്റ്റോർ കരാർ മാനേജ് ചെയ്ത ഡാറ്റാബേസിൽ ഉപയോഗിക്കുക.

PowerShell 7-ഉം Azure CLI-യും ഉപയോഗിച്ച് വിന്യസിക്കുക. `az acr build` ഇമേജ് നിർമ്മിക്കുന്നത്
Azure-ലാണ്, അതിനാൽ Docker ആവശ്യമില്ല:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

സ്ക്രിപ്റ്റ് MCP URL പ്രിന്റ് ചെയ്യുകയും `TWO_REPLICAS_TOKEN` യും
`TWO_REPLICAS_BOB_TOKEN` നിങ്ങളുടെ PowerShell സെഷനിൽ അവ പ്രിന്റ് ചെയ്യാതെ സജ്ജമാക്കുകയും ചെയ്യുന്നു.

ചൂടായ രണ്ട് റെപ്ലിക്കകൾ അളക്കാൻ, അളക്കുമ്പോൾ മാത്രം ഏറ്റവും കുറഞ്ഞ എണ്ണം ഉയർത്തുക:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

തണുത്ത തുടക്കം അളക്കാൻ, ആപ്പ് പൂജ്യത്തിലേക്ക് സ്കെയിൽ ചെയ്യുന്നതുവരെ കാത്തിരിക്കുക. സ്കെയിൽ-ഇൻ
കൂൾഡൗണിനു ശേഷമാണ് നടക്കുന്നത്; അതിനാൽ ഇത് ഉപയോഗിച്ച് പരിശോധിക്കുക
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
തുടർന്ന് ക്ലയന്റ് വീണ്ടും പ്രവർത്തിപ്പിക്കുക. ആദ്യ അഭ്യർത്ഥനയിൽ റെപ്ലിക്ക ആരംഭിക്കുന്നതും ഉൾപ്പെടും.

റെപ്ലിക്കയുടെ പേരുകൾ വരുന്നത് `CONTAINER_APP_REPLICA_NAME` എൻവയോൺമെന്റ് വേരിയബിളിൽ നിന്നാണ്.
സ്റ്റോർ പ്രവർത്തനങ്ങളും ട്രേസ് കോറിലേഷനും ലഭിക്കുന്നത്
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
analysis**, സ്കോപ്പ് നിങ്ങളുടെ റിസോഴ്‌സ് ഗ്രൂപ്പായി സജ്ജമാക്കി, ഗ്രൂപ്പുചെയ്യാൻ തിരഞ്ഞെടുക്കുക **Meter**, ഉപയോഗിക്കുക
ദൈനംദിന ഗ്രാനുലാരിറ്റി. ഇത് നിങ്ങളുടെ `cost_estimate.py` ഔട്ട്പുട്ടുമായി താരതമ്യം ചെയ്ത്
നിങ്ങളുടെ അനുമാനങ്ങൾ ക്രമീകരിക്കുക. ഡാറ്റ ലഭിക്കാൻ ഒരു ദിവസം അനുവദിക്കുക.

എല്ലാം നീക്കം ചെയ്യുക:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

രണ്ടാമത്തെ കമാൻഡ് പ്രിന്റ് ചെയ്യുന്നത് `false` ഇല്ലാതാക്കൽ പൂർത്തിയാകുമ്പോഴാണ്.

## പരിശോധിക്കുക

ടെസ്റ്റുകൾ പ്രവർത്തിപ്പിക്കുക: `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

പ്രതീക്ഷിക്കുന്ന ഫലം: `7 passed`. ഓരോ ടെസ്റ്റും സ്വന്തമായി ഒരു ജോടി റെപ്ലിക്കകൾ ആരംഭിക്കുന്നതിനാൽ
ടെസ്റ്റ് സ്യൂട്ടിന് ഒന്നോ രണ്ടോ മിനിറ്റ് എടുക്കും. ലേറ്റൻസി പട്ടിക കാണാൻ ചേർക്കുക `-s` .

| മാനദണ്ഡം | ടെസ്റ്റ് |
| --- | --- |
| കോൾകൾ രണ്ട് പ്രോസസുകൾക്കിടയിൽ മാറിമാറി പോകുന്നു; ഒരു റെപ്ലിക്കയിൽ നിന്നുള്ള ഹാൻഡിൽ സെഷൻ ഹെഡറില്ലാതെ മറ്റൊന്നിലും പ്രവർത്തിക്കുന്നു | `test_calls_alternate_and_handle_works_on_both_replicas` |
| മറ്റൊരു പ്രിൻസിപ്പലിന് രണ്ട് റെപ്ലിക്കകളിലും അനുമതി നിഷേധിക്കുന്നു; ടോക്കണില്ലാത്ത അഭ്യർത്ഥനയ്ക്കും `401` | `test_other_principal_is_denied_on_either_replica` |
| ഒരു ഹാൻഡിൽ സൃഷ്ടിച്ച റെപ്ലിക്കയെ നിർത്തി, മറ്റൊന്നിൽ പ്രവർത്തനം തുടരുക; അത് വീണ്ടും ആരംഭിച്ച് രണ്ടിലും അതേ നില വായിക്കുക; bob-ന് ഇപ്പോഴും അനുമതി നിഷേധിക്കപ്പെടുന്നു | `test_recycling_a_replica_preserves_authorized_state` |
| കമ്മിറ്റിന് ശേഷമുള്ള ക്രാഷ് വീണ്ടും ശ്രമിക്കുമ്പോൾ, പുതിയ JSON-RPC `id` യും അതേ പ്രവർത്തന കീയും ഉപയോഗിക്കുന്നു; ഇനം തനിപ്പകർപ്പാകില്ല; കീ വ്യത്യസ്ത ആർഗ്യുമെന്റുകളോടെ വീണ്ടും ഉപയോഗിച്ചാൽ നിരസിക്കുന്നു | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| ഒരു ട്രേസ് ID ബാലൻസറും രണ്ട് റെപ്ലിക്കകളും ബന്ധിപ്പിക്കുന്നു; തെറ്റായൊരു `traceparent` പുതിയ ട്രേസ് ആരംഭിക്കുന്നു | `test_traceparent_correlates_spans_across_replicas` |
| തണുത്തതും ചൂടായതുമായ ലേറ്റൻസി, ഓരോ റെപ്ലിക്കയിലെയും അഭ്യർത്ഥനകൾ, സ്റ്റോർ പ്രവർത്തനങ്ങൾ എന്നിവ അളന്ന്, മൂന്ന് രീതിയിൽ എണ്ണി, ലേബൽ ചെയ്ത കണക്കുകൂട്ടലിൽ ഉപയോഗിക്കുന്നു | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| ലൂപ്പ്ബാക്കിന് അപ്പുറത്തേക്ക് ബന്ധിപ്പിച്ച റെപ്ലിക്ക പബ്ലിക് ഫിക്‌ചർ ടോക്കണുകൾ നിരസിക്കുന്നു | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

സ്വയം പരിശോധിക്കുക:

- ഒരു കണക്ഷൻ പിശകുണ്ടായാൽ ബാലൻസറിന് ഫെയിൽഓവർ ചെയ്യാനാകുമെങ്കിലും, അഭ്യർത്ഥന
  അയച്ചുകഴിഞ്ഞാൽ അതിന് കഴിയാത്തത് എന്തുകൊണ്ട്?
- വീണ്ടും ശ്രമിക്കുമ്പോൾ പ്രവർത്തന കീ അതേപടി വെച്ചെങ്കിലും
  ഇനം മാറ്റിയാൽ എന്ത് പ്രശ്നമുണ്ടാകും?
- പട്ടികയിലെ ഏതെല്ലാം സംഖ്യകളാണ് Azure-ൽ മാറുക, ഏതെല്ലാം
  അതേപടി തുടരും?

## ഉറവിട വിവരങ്ങൾ

സ്പെസിഫിക്കേഷൻ (2026-07-28):

- [സ്റ്റേറ്റ്ലെസ്നസ്](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  കൂടാതെ [`_meta` ട്രേസ് കോൺടെക്സ്റ്റ്](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [സ്ട്രീമബിൾ HTTP ട്രാൻസ്‌പോർട്ട്](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [സബ്‌സ്‌ക്രിപ്ഷനുകളും റദ്ദാക്കലും](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python SDK `mcp==2.3.0`
([റിലീസ്](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, കൂടാതെ `streamable_http_app()` ഉപയോഗിച്ച്
  `stateless_http=True` കൂടാതെ `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` ക്ലയന്റിന്റെ `_meta`ഉൾപ്പെടെ
  `traceparent`: `src/mcp/server/mcpserver/context.py` യും
  `src/mcp/server/context.py`.
- ഓരോ അഭ്യർത്ഥനയ്ക്കും പുതിയ JSON-RPC `id` ഉപയോഗിക്കുന്നു: `src/mcp/shared/jsonrpc_dispatcher.py`.
- ഒരു `502` ബാലൻസറിൽ നിന്ന് പുറത്തുവരുന്നത് `MCPError` കോഡ് `-32603`:
  `src/mcp/client/streamable_http.py`.

Microsoft Learn-ലെ Azure വിവരങ്ങൾ:

- [ഇൻഗ്രസ് അവലോകനം](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [സെഷൻ അഫിനിറ്റി](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  കൂടാതെ [എൻവയോൺമെന്റിന്റെ ഇൻഗ്രസ് ക്രമീകരണങ്ങൾ](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [സ്കെയിലിംഗ് നിയമങ്ങളും റെപ്ലിക്ക പരിധികളും](https://learn.microsoft.com/azure/container-apps/scale-app),
  [ഹെൽത്ത് പ്രോബുകൾ](https://learn.microsoft.com/azure/container-apps/health-probes),
  കൂടാതെ [Azure Files സ്റ്റോറേജ് മൗണ്ടുകൾ](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [ബില്ലിംഗും സൗജന്യ ക്രെഡിറ്റും](https://learn.microsoft.com/azure/container-apps/billing)
  കൂടാതെ [അന്തർനിർമ്മിത എൻവയോൺമെന്റ് വേരിയബിളുകൾ](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Azure Functions ടൈംഔട്ടുകൾ](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  കൂടാതെ [HTTP ട്രിഗർ പരിധികൾ](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [ബജറ്റുകൾ സൃഷ്ടിക്കുക](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  കൂടാതെ [Log Analytics പ്രതിദിന പരിധി](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- വിലകൾ: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), കൂടാതെ
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

കോഴ്‌സ് രചയിതാക്കൾ കംപൈൽ ചെയ്യുകയും ലിന്റ് ചെയ്യുകയും ചെയ്തു `infra/main.bicep` (Bicep CLI 0.49.2 ഉപയോഗിച്ച്,
മുന്നറിയിപ്പുകളില്ലാതെ) പിശകുകളില്ലാതെ പാഴ്‌സ് ചെയ്തു. പരിശോധിച്ചിട്ടില്ലാത്തവ: `infra/deploy.ps1` ടെംപ്ലേറ്റിന്റെ വിന്യാസം, ഇമേജ് ബിൽഡ്, വിന്യാസ സ്ക്രിപ്റ്റ് പ്രവർത്തിപ്പിക്കൽ,
Azure Files-ലെ SQLite ലോക്കിംഗ്, ബജറ്റ് ഇല്ലാതാക്കൽ, KQL ക്വെറികൾ, യഥാർത്ഥ ചെലവ്,
കൂടാതെ Container Apps അല്ലെങ്കിൽ Functions ദൈർഘ്യമേറിയ
സ്ട്രീമിനെ എങ്ങനെ കൈകാര്യം ചെയ്യുന്നു എന്നതും. `subscriptions/listen`
യും

## അടുത്തത് എന്ത്

തിരികെ പോകുക [ലാബ് 10-ലേക്ക്, വിന്യാസ തന്ത്രങ്ങൾ](../README.md), അല്ലെങ്കിൽ വായിക്കുക
[ഒരു സ്റ്റേറ്റ്ലെസ് MCP ആപ്ലിക്കേഷൻ സ്കെയിൽ ചെയ്യുക](../../../05-AdvancedTopics/mcp-scaling/README.md)
—പ്രൊഡക്ഷൻ പാറ്റേണുകൾക്കായി.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->