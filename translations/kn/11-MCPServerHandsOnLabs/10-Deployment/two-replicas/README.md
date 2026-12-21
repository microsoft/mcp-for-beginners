# ಅದೇ ಕರೆಯನ್ನು ಎರಡು ನೈಜ ಪ್ರತಿಕೃತಿಗಳಲ್ಲಿ ಚಲಾಯಿಸಿ

> ಈ ಪಾಠವು ಗುರಿಯಾಗಿಸಿಕೊಂಡಿರುವುದು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ಈ ಆಯ್ಕೈಚ್ಛಿಕ ಪಾಠವು ವಿಸ್ತರಿಸುವುದು [ಲ್ಯಾಬ್ 10, ನಿಯೋಜನಾ ತಂತ್ರಗಳು](../README.md). ನೀವು ಆರಂಭಿಸುವುದು
ಎರಡು MCP ಸರ್ವರ್‌ಗಳನ್ನು ಪ್ರತ್ಯೇಕ ಆಪರೇಟಿಂಗ್ ಸಿಸ್ಟಮ್ ಪ್ರಕ್ರಿಯೆಗಳಾಗಿ, ಅವುಗಳ ಮುಂದೆ ರೌಂಡ್-ರಾಬಿನ್ ಪ್ರಾಕ್ಸಿಯನ್ನು ಇರಿಸಿ
ಮತ್ತು ಅವುಗಳಿಗೆ ಒಂದೇ ಹಂಚಿಕೆಯ ಸ್ಟೋರ್ ಒದಗಿಸಿ. ನಂತರ ಅವುಗಳಲ್ಲಿ ಒಂದನ್ನು ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿ
ಕೆಡಿಸಿ, ನಿಮ್ಮ ಕ್ಲೈಂಟ್‌ಗೆ ಅದು ಗೊತ್ತಾಗುವುದಿಲ್ಲವೆಂದು ಪರಿಶೀಲಿಸಿ.

ಇಬ್ಬರು ಸಹಾಯಕರಿರುವ ಮತ್ತು ಒಂದೇ ಕೋಟ್‌ ರ್ಯಾಕ್ ಹೊಂದಿರುವ ಕೋಟ್‌ ಚೆಕ್‌ ಅನ್ನು ಊಹಿಸಿ. ನಿಮ್ಮ ಟಿಕೆಟ್ ಸಂಖ್ಯೆ
ಸಹಾಯಕರ ನೆನಪಿನಲ್ಲಿ ಅಲ್ಲ, ರ್ಯಾಕ್‌ನಲ್ಲಿದೆ; ಆದ್ದರಿಂದ ಯಾವುದೇ ಸಹಾಯಕ ನಿಮ್ಮ
ಕೋಟ್‌ ಅನ್ನು ತಂದುಕೊಡಬಹುದು. ಆದರೂ ಟಿಕೆಟ್ ನಿಮ್ಮದೇ ಎಂದು ಸಹಾಯಕ ಪರಿಶೀಲಿಸುತ್ತಾನೆ. ಒಬ್ಬ ಸಹಾಯಕ
ವಿರಾಮಕ್ಕೆ ಹೋದರೆ, ಮತ್ತೊಬ್ಬ ಅದೇ ರ್ಯಾಕ್‌ನಿಂದ ಕೆಲಸ ಮುಂದುವರಿಸುತ್ತಾನೆ.

ಸ್ಥಳೀಯ ಭಾಗಕ್ಕೆ 45–60 ನಿಮಿಷ ಮೀಸಲಿಡಿ. Azure ಭಾಗ ಐಚ್ಛಿಕವಾಗಿದೆ.

## ನೀವು ಕಲಿಯುವ ವಿಷಯಗಳು

- 2026-07-28 ಸರ್ವರ್‌ಗೆ ಸೆಷನ್ ಅಫಿನಿಟಿ ಏಕೆ ಅಗತ್ಯವಿಲ್ಲ ಮತ್ತು ಅದರ ಬದಲಿಗೆ ಏನು ಬಳಸಲಾಗುತ್ತದೆ.
- ಸರ್ವರ್ ನೀಡಿದ ಹ್ಯಾಂಡಲ್ ಅದನ್ನು ರಚಿಸಿದ ಕ್ಲೈಂಟ್‌ಗೆ ಹೇಗೆ ಬದ್ಧವಾಗಿರುತ್ತದೆ ಎಂಬುದು,
  ಪ್ರತಿ ಪ್ರತಿಕೃತಿಯಲ್ಲಿಯೂ.
- ಪ್ರತಿಕೃತಿ ಕಮಿಟ್ ಮಾಡಿದ ನಂತರ ಅದು ಸ್ಥಗಿತಗೊಂಡಾಗ ಸುರಕ್ಷಿತವಾಗಿ ಮರುಪ್ರಯತ್ನಿಸುವುದು ಹೇಗೆ: ಹೊಸ JSON-RPC
  `id`, ಅದೇ ಅಪ್ಲಿಕೇಶನ್ ಕಾರ್ಯಾಚರಣೆ ಕೀ, ಮತ್ತು ಯಾವುದೇ ನಕಲಿ ಸೈಡ್ ಎಫೆಕ್ಟ್ ಇಲ್ಲದೆ.
- W3C `traceparent` ನಲ್ಲಿ ಇರುವ `_meta` ವಿವಿಧ
  ಪ್ರತಿಕೃತಿಗಳ ಸ್ಪ್ಯಾನ್‌ಗಳನ್ನು ಜೋಡಿಸಲು ಹೇಗೆ ನೆರವಾಗುತ್ತದೆ.
- ಶೀತ ಮತ್ತು ಬೆಚ್ಚಗಿನ ಲೇಟೆನ್ಸಿ, ಪ್ರತಿ ಪ್ರತಿಕೃತಿಯ ಕರೆಗಳು ಮತ್ತು ಸ್ಟೋರ್
  ಕಾರ್ಯಾಚರಣೆಗಳನ್ನು ಅಳೆಯುವುದು, ನಂತರ ಆ ಎಣಿಕೆಗಳನ್ನು ವೆಚ್ಚದ *ಅಂದಾಜಾಗಿ*.
- ದೀರ್ಘ `subscriptions/listen` ಸ್ಟ್ರೀಮ್ ಮತ್ತು ಸರ್ವರ್‌ಲೆಸ್ ಸಮಯ ಮಿತಿಗಳು ಏಕೆ
  ಪರಸ್ಪರ ವಿರುದ್ಧ ದಿಕ್ಕಿನಲ್ಲಿ ಎಳೆಯುತ್ತವೆ.

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

- ಪೂರ್ಣಗೊಳಿಸಿ [ಸ್ಟೇಟ್‌ಲೆಸ್ ವಿನಂತಿಗಳು ಮತ್ತು ಸ್ಪಷ್ಟ ಹ್ಯಾಂಡಲ್‌ಗಳು](../../../03-GettingStarted/17-stateless-core/README.md).
  ಈ ಲ್ಯಾಬ್‌ನಲ್ಲಿನ ಇನ್-ಪ್ರೊಸೆಸ್ ಪ್ರತಿಕೃತಿಗಳನ್ನು ನೈಜ ಪ್ರಕ್ರಿಯೆಗಳಾಗಿ ಬದಲಾಯಿಸಲಾಗುತ್ತದೆ.
- ಓದಿ [ಚಂದಾದಾರಿಕೆಗಳು ಮತ್ತು ಬದಲಾವಣೆ ಈವೆಂಟ್‌ಗಳು](../../../03-GettingStarted/19-subscriptions/README.md)
  ಈ ಲ್ಯಾಬ್‌ನ ಮುಂದಿನ ಹೋಲಿಕೆ ಕೋಷ್ಟಕಕ್ಕಾಗಿ.
- CPython 3.13.17 (ಕೋರ್ಸ್‌ನ ಗುರಿ ಆವೃತ್ತಿ) ಮತ್ತು `mcp==2.3.0`. ದಾಖಲಿಸಲಾದ ಚಾಲನೆಗಳು
  ಕೆಳಗೆ Windows ನಲ್ಲಿ CPython 3.13.14 ಬಳಸಿ ನಡೆಸಲಾಗಿದೆ.
- ಸ್ಥಳೀಯ ಭಾಗಕ್ಕೆ Docker, ಕ್ಲೌಡ್ ಖಾತೆ, ಮಾದರಿ API ಅಥವಾ ರುಜುವಾತುಗಳು ಅಗತ್ಯವಿಲ್ಲ.

## ಈ ಫಿಕ್ಸ್ಚರ್ ಹೇಗೆ ಒಟ್ಟಿಗೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ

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

| ಫೈಲ್ | ಪಾತ್ರ |
| --- | --- |
| `server.py` | ಒಂದು ಪ್ರತಿಕೃತಿ. JSON ಪ್ರತಿಕ್ರಿಯೆಗಳಿರುವ ಸ್ಟೇಟ್‌ಲೆಸ್ Streamable HTTP `MCPServer` ಮೂಲಕ. ಪರಿಕರಗಳು `create_basket`, `add_item`, ಮತ್ತು `view_basket`. ಬೇಯರ್ ಟೋಕನ್ ಅನ್ನು ಪ್ರಿನ್ಸಿಪಲ್‌ಗೆ ಮ್ಯಾಪ್ ಮಾಡಿ, `x-replica` ಮತ್ತು `x-replica-pid` ಪ್ರತಿಕ್ರಿಯೆ ಹೆಡರ್‌ಗಳನ್ನು ಸೇರಿಸಿ, ಮತ್ತು `/healthz`. |
| `balancer.py` | ಚಿಕ್ಕ ರೌಂಡ್-ರಾಬಿನ್ ರಿವರ್ಸ್ ಪ್ರಾಕ್ಸಿ. ಇದು ಕ್ಲೈಂಟ್ ಅನ್ನು ಎಂದಿಗೂ ಒಂದೇ ಪ್ರತಿಕೃತಿಗೆ ಸೀಮಿತಗೊಳಿಸುವುದಿಲ್ಲ. ಸಂಪರ್ಕಿಸಲು ಆಗದಿದ್ದರೆ, ಮುಂದಿನ ಪ್ರತಿಕೃತಿಯನ್ನು ಪ್ರಯತ್ನಿಸುತ್ತದೆ. ವಿನಂತಿ ಕಳುಹಿಸಿದ ನಂತರ ಪ್ರತಿಕೃತಿ ಸ್ಥಗಿತಗೊಂಡರೆ, ಇದು ಹಿಂತಿರುಗಿಸುತ್ತದೆ `502` ಜೊತೆಗೆ `x-upstream-error: after-send`, ಏಕೆಂದರೆ ಪರಿಕರವು ಕಮಿಟ್ ಆಗಿದೆಯೇ ಎಂದು ಇದಕ್ಕೆ ತಿಳಿಯುವುದಿಲ್ಲ. |
| `fleet.py` | ಎರಡೂ ಪ್ರತಿಕೃತಿಗಳು ಮತ್ತು ಲೋಡ್ ಬ್ಯಾಲೆನ್ಸರ್ ಅನ್ನು ತಾತ್ಕಾಲಿಕ ಲೂಪ್‌ಬ್ಯಾಕ್ ಪೋರ್ಟ್‌ಗಳಲ್ಲಿ ಪ್ರಾರಂಭಿಸಿ, `/healthz` ಗಡುವಿನೊಳಗೆ ಬರುವುದನ್ನು ಕಾಯುತ್ತದೆ, ಮತ್ತು ಪ್ರತಿಕೃತಿಯನ್ನು ಸ್ಥಗಿತಗೊಳಿಸುತ್ತದೆ ಅಥವಾ ಮರುಪ್ರಾರಂಭಿಸುತ್ತದೆ. |
| `client.py` | ಸನ್ನಿವೇಶವನ್ನು ಚಲಾಯಿಸಿ, ಪ್ರತಿ ವಿನಂತಿಯನ್ನು ಯಾವ ಪ್ರತಿಕೃತಿ ಪೂರೈಸಿತು ಎಂದು ದಾಖಲಿಸಿ, ಸುರಕ್ಷಿತವಾಗಿ ಮರುಪ್ರಯತ್ನಿಸಿ, ಮತ್ತು ಅಳತೆಗಳನ್ನು ಮುದ್ರಿಸುತ್ತದೆ. |
| `cost_estimate.py` | ಅಳತೆ ಮಾಡಿದ ಎಣಿಕೆಗಳನ್ನು ಗುರುತುಸಹಿತ ವೆಚ್ಚದ ಅಂದಾಜಾಗಿ ಪರಿವರ್ತಿಸುತ್ತದೆ. |
| `test_two_replicas.py` | ಇನ್‌ವೇರಿಯಂಟ್‌ಗಳನ್ನು ಸಾಬೀತುಪಡಿಸುವ ಏಳು ಪರೀಕ್ಷೆಗಳು. |
| `Dockerfile`, `../infra/` | ಐಚ್ಛಿಕ Azure Container Apps ನಿಯೋಜನೆ. ಕೋರ್ಸ್‌ನ ಲೇಖಕರು ಇದನ್ನು ಚಲಾಯಿಸಿಲ್ಲ. |

ಬ್ಯಾಲೆನ್ಸರ್ ಕ್ಲೈಂಟ್-ಸೈಡ್ ರೌಂಡ್-ರಾಬಿನ್ ಬದಲಿಗೆ ಪ್ರತ್ಯೇಕ ಪ್ರಕ್ರಿಯೆಯಾಗಿದೆ. ಒಂದು
ಕ್ಲೈಂಟ್-ಸೈಡ್ ಲೂಪ್ ಸ್ವತಃ ಪ್ರತಿಕೃತಿಗಳನ್ನು ಆಯ್ಕೆ ಮಾಡಬಹುದು, ಆದರೆ ಆಗ ನಿಮ್ಮ ಕ್ಲೈಂಟ್‌ಗೆ
ಪ್ರತಿಕೃತಿಗಳ ಬಗ್ಗೆ ತಿಳಿದಿರುತ್ತದೆ; ನೈಜ ಲೋಡ್ ಬ್ಯಾಲೆನ್ಸರ್ ಮರೆಮಾಡುವುದೇ ಅದನ್ನು. ಪ್ರಾಕ್ಸಿ ಇದ್ದಾಗ,
Azure‌ನಲ್ಲಿರುವಂತೆಯೇ ಕ್ಲೈಂಟ್ ಒಂದೇ URL ಅನ್ನು ನೋಡುತ್ತದೆ.

## ಚಲಾಯಿಸಿ

ರಿಪೊಸಿಟರಿಯ ಮೂಲದಿಂದ:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

macOS ಅಥವಾ Linux ನಲ್ಲಿ, ಬಳಸಿ `python3` ನಿಮ್ಮ ಪಾತ್‌ನಲ್ಲಿ `python` ಇಲ್ಲದಿದ್ದರೆ.

### ನಿರೀಕ್ಷಿತ ಔಟ್‌ಪುಟ್

ಪ್ರಕ್ರಿಯೆ IDಗಳು, ಪೋರ್ಟ್‌ಗಳು, ಟ್ರೇಸ್ IDಗಳು ಮತ್ತು ಸಮಯಗಳು ಪ್ರತಿ ಚಾಲನೆಯಲ್ಲೂ ಬದಲಾಗುತ್ತವೆ. ಪ್ರತಿಕೃತಿಗಳ
ಕ್ರಮವು ಹೀಗೆ ಆರಂಭವಾಗಬಹುದು `B`. ಇದು ದಾಖಲಿಸಿದ ಚಾಲನೆಯಿಂದ ತೆಗೆದದ್ದು:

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

ಪ್ರತಿ `[A#9:502 -> B#10:200]` ಟ್ರೇಲ್‌ನಲ್ಲಿ ಪ್ರತಿಕೃತಿ, JSON-RPC `id`, ಮತ್ತು
ಪ್ರತಿ ಪ್ರಯತ್ನದ HTTP ಸ್ಥಿತಿ ಇರುತ್ತದೆ. ಸ್ಥಗಿತಗೊಳಿಸಿದ ಪ್ರಕ್ರಿಯೆಗೆ Windows ನೀಡುವ ಎಕ್ಸಿಟ್ ಕೋಡ್
`1`ಆಗಿದೆ. ಎಕ್ಸಿಟ್ ಕೋಡ್ `70` ಪ್ರತಿಕೃತಿ ಕಮಿಟ್ ಮಾಡಿದ ನಂತರ ಅದನ್ನು ಕ್ರ್ಯಾಶ್ ಮಾಡುವ ಪರೀಕ್ಷಾ ಹುಕ್‌ನಿಂದ
ಬರುತ್ತದೆ.

## ಸೆಷನ್ ಅಫಿನಿಟಿ ಏಕೆ ಅಗತ್ಯವಿಲ್ಲ

ವಿಶೇಷಣವು MCP ಅನ್ನು ಸ್ಟೇಟ್‌ಲೆಸ್ ಪ್ರೋಟೋಕಾಲ್ ಆಗಿ ನಿರ್ದಿಷ್ಟಪಡಿಸುತ್ತದೆ. ಇದರಲ್ಲಿ
[ಸ್ಟೇಟ್‌ಲೆಸ್‌ನೆಸ್](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
ಸರ್ವರ್‌ಗಳು **ಮಾಡಬಾರದು** ಕ್ಲೈಂಟ್ ಒಂದೇ ಸಂಪರ್ಕ ಅಥವಾ
ಪ್ರಕ್ರಿಯೆಯನ್ನು ಮರುಬಳಸಬೇಕೆಂದು, ಮತ್ತು ವಿನಂತಿಗಳನ್ನು ಮೀರಿದ ಸ್ಥಿತಿಯನ್ನು **ಕಡ್ಡಾಯವಾಗಿ** ಕ್ಲೈಂಟ್ ಪ್ರತಿ ವಿನಂತಿಯಲ್ಲೂ ಕಳುಹಿಸುವ ಸ್ಪಷ್ಟ
ಗುರುತಿನಿಂದ ಉಲ್ಲೇಖಿಸಬೇಕು. ಇದನ್ನು
[Streamable HTTP ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
ಪ್ರೋಟೋಕಾಲ್-ಮಟ್ಟದ ಸೆಷನ್‌ಗಳನ್ನು ತೆಗೆದುಹಾಕಿದೆ; ಆದ್ದರಿಂದ ರೂಟ್ ಮಾಡಲು `Mcp-Session-Id` ಯಾವುದೇ ಸೆಷನ್ ಇಲ್ಲ.

ಹೀಗಾಗಿ ನಿಮ್ಮ ಕೋಡ್‌ಗೆ ಎರಡು ಕೆಲಸಗಳಿವೆ:

1. **ಸ್ಥಿತಿಯನ್ನು ಪ್ರಕ್ರಿಯೆಯ ಹೊರಗೆ ಇರಿಸಿ.** ಎರಡೂ ಪ್ರತಿಕೃತಿಗಳು ಒಂದೇ SQLite ಫೈಲ್ ತೆರೆಯುತ್ತವೆ.
   ಪ್ರತಿ ಪರಿಕರ ಕರೆಯೂ ತನ್ನದೇ ಕಿರು ಟ್ರಾನ್ಸಾಕ್ಷನ್ ತೆರೆಯುತ್ತದೆ, ಮತ್ತು ಬರಹಗಳು
   `BEGIN IMMEDIATE`ಅನ್ನು ಬಳಸುವುದರಿಂದ, ಎರಡು ಪ್ರಕ್ರಿಯೆಗಳು ಒಂದೇ ಬರಹವನ್ನು ಅರ್ಧದಲ್ಲೇ ಬೆರೆಸುವುದಿಲ್ಲ.
2. **ಹ್ಯಾಂಡಲ್‌ನ ಪ್ರತಿಯೊಂದು ಬಳಕೆಯನ್ನೂ ಅಧಿಕೃತಗೊಳಿಸಿ.** `create_basket` ಒಂದು
   ಊಹಿಸಲಾಗದ `basket_id`ಅನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ, ಮತ್ತು ಸ್ಟೋರ್ ಅದರ ಮಾಲೀಕ ಪ್ರಿನ್ಸಿಪಲ್ ಅನ್ನು ದಾಖಲಿಸುತ್ತದೆ
   . `view_basket` ಮತ್ತು `add_item` ಬಾಸ್ಕೆಟ್ ಅನ್ನು ಹುಡುಕಿ *ಮತ್ತು* ಮಾಲೀಕರನ್ನು ಪರಿಶೀಲಿಸಿ. bob
   ಬೇರೆಯವರ ಬಾಸ್ಕೆಟ್‌ಗಾಗಿ ಅದೇ `Basket unavailable` ಉತ್ತರವನ್ನು ಪಡೆಯುತ್ತದೆ; ಅಸ್ತಿತ್ವದಲ್ಲಿಲ್ಲದ
   ಬಾಸ್ಕೆಟ್‌ಗಾಗಿ ಪಡೆಯುವ ಉತ್ತರದಂತೆಯೇ. ಹೀಗಾಗಿ ಹ್ಯಾಂಡಲ್
   ನಿಜವಾಗಿದೆಯೇ ಎಂಬುದನ್ನು ದೋಷ ಸಂದೇಶದಿಂದ ತಿಳಿಯಲಾಗುವುದಿಲ್ಲ.

ಎರಡೂ ಕೆಲಸಗಳು ಕೋಡ್ ಮತ್ತು ಡೇಟಾದಲ್ಲಿರುವುದರಿಂದ, Azure Container Apps‌ನ
[ಸೆಷನ್ ಅಫಿನಿಟಿ ಸೆಟ್ಟಿಂಗ್](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
ಅದರ ಡೀಫಾಲ್ಟ್‌ನಲ್ಲೇ ಉಳಿಯುತ್ತದೆ, `none`.

## ಪ್ರತಿಕೃತಿಯನ್ನು ಮರುಚಲಾಯಿಸಿ, ಸ್ಥಿತಿಯನ್ನು ಉಳಿಸಿಕೊಳ್ಳಿ

`fleet.kill("A")` ಪ್ರತಿಕೃತಿ A ಯ ಪ್ರಕ್ರಿಯೆಯನ್ನು ಕೊನೆಗೊಳಿಸುತ್ತದೆ. ಬ್ಯಾಲೆನ್ಸರ್‌ನ ಸಂಪರ್ಕ ಪ್ರಯತ್ನ
ವಿಫಲವಾಗುತ್ತದೆ; ಆದ್ದರಿಂದ ಅದು ವಿನಂತಿಯನ್ನು B ಗೆ ಕಳುಹಿಸುತ್ತದೆ. B ಸ್ಟೋರ್‌ನಿಂದ ಬಾಸ್ಕೆಟ್ ಓದುತ್ತದೆ.
`fleet.restart("A")` ಹೊಸ ಪ್ರಕ್ರಿಯೆ ID ಮತ್ತು ಹೊಸ
ಪೋರ್ಟ್‌ನೊಂದಿಗೆ ಹೊಸ ಪ್ರಕ್ರಿಯೆಯನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತದೆ; ನಂತರ ಬ್ಯಾಲೆನ್ಸರ್‌ಗೆ ಹೊಸ ವಿಳಾಸವನ್ನು ತಿಳಿಸಲಾಗುತ್ತದೆ. ಮರುಪ್ರಾರಂಭವಾದ A ನಂತರ ತಾನು ರಚನೆಯಾಗುವುದನ್ನು ನೋಡದ
ಬಾಸ್ಕೆಟ್ ಅನ್ನು ಪೂರೈಸುತ್ತದೆ. ಇದೇ ಸ್ಕೇಲ್-ಔಟ್ ಗುಣಲಕ್ಷಣ: ಯಾವುದೇ ಪ್ರತಿಕೃತಿ
ಯಾವುದಕ್ಕೂ ಮಾಲೀಕತ್ವ ಹೊಂದಿರುವುದಿಲ್ಲ.

## ನಕಲಿ ಸೈಡ್ ಎಫೆಕ್ಟ್ ಇಲ್ಲದೆ ಮರುಪ್ರಯತ್ನಿಸಿ

ಅಪಾಯಕಾರಿ ವೈಫಲ್ಯವೆಂದರೆ, ಪ್ರತಿಕೃತಿ ಕಮಿಟ್ ಮಾಡಿದ ಬಳಿಕ ಉತ್ತರಿಸುವ ಮೊದಲು
ಸ್ಥಗಿತಗೊಳ್ಳುವುದು. ಪರೀಕ್ಷಾ ಹುಕ್ ಇದನ್ನೇ `cheese` ಕರೆಗೆ ಮಾಡುತ್ತದೆ:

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

ಎರಡು ನಿಯಮಗಳು ಮರುಪ್ರಯತ್ನವನ್ನು ಸುರಕ್ಷಿತವಾಗಿಸುತ್ತವೆ:

- **ಪ್ರತಿ ಪ್ರಯತ್ನಕ್ಕೂ ಹೊಸ JSON-RPC `id` ವಿನಂತಿ.** ಇದು `id` ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಅದರ ವಿನಂತಿಯೊಂದಿಗೆ ಮಾತ್ರ ಜೋಡಿಸುತ್ತದೆ.
  ಕಳುಹಿಸುವವರು ಇನ್ನೂ ಉತ್ತರಕ್ಕಾಗಿ ಕಾಯುತ್ತಿರುವ ಯಾವುದೇ ವಿನಂತಿಗಿಂತ ಇದು ಭಿನ್ನವಾಗಿರಬೇಕು ಎಂದು ವಿಶೇಷಣ ಕಡ್ಡಾಯಗೊಳಿಸುತ್ತದೆ; ಆದರೆ ಕೆಲಸ
  ಈಗಾಗಲೇ ನಡೆದಿದೆಯೇ ಎಂಬುದರ ಬಗ್ಗೆ ಏನನ್ನೂ ಹೇಳುವುದಿಲ್ಲ. SDK ಪ್ರತಿ ಪ್ರಯತ್ನಕ್ಕೂ ಹೊಸ
  ಅನ್ನು ನೀಡುತ್ತದೆ; ಆದ್ದರಿಂದ `id` ನಕಲುಗಳನ್ನು ಪತ್ತೆಹಚ್ಚಲು
  ಅನ್ನು `id` ಬಳಸಬೇಡಿ.
- **ಒಂದೇ ಉದ್ದೇಶಕ್ಕೆ ಒಂದೇ ಕಾರ್ಯಾಚರಣೆ ಕೀ.** `add_item` ಅನ್ನು
  `create_basket` ಕಡ್ಡಾಯಗೊಳಿಸಿ `operation_key`. ಸ್ಟೋರ್ ಪ್ರತಿ ಪ್ರಿನ್ಸಿಪಲ್‌ಗೆ ಪ್ರತಿಯೊಂದು ಕೀಯನ್ನು, ಅದರ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳ ಫಿಂಗರ್‌ಪ್ರಿಂಟ್ ಮತ್ತು ಫಲಿತಾಂಶದೊಂದಿಗೆ, ಉಳಿಸುತ್ತದೆ
  —ಇವೆಲ್ಲವೂ ಬದಲಾವಣೆಯೊಂದಿಗಿನ ಅದೇ ಟ್ರಾನ್ಸಾಕ್ಷನ್‌ನಲ್ಲಿ ಉಳಿಯುತ್ತವೆ. ಅದೇ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳೊಂದಿಗೆ ಮರುಕಳಿಸಿದರೆ
  ಉಳಿಸಿದ ಫಲಿತಾಂಶವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ
  ಜೊತೆಗೆ `replayed: true`. *ಬೇರೆ* ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು ಹೊಂದಿರುವ ಮರುಕಳಿಕೆಯನ್ನು
  ನಿರಾಕರಿಸಲಾಗುತ್ತದೆ `Operation key already used for a different request`.

`client.py` ಮರುಪ್ರಯತ್ನಿಸುವುದು ಓದಲು ಮಾತ್ರ ಇರುವ ಪರಿಕರಗಳು ಅಥವಾ ಕಾರ್ಯಾಚರಣೆ ಕೀ ಹೊಂದಿರುವ ಕರೆಗಳಿಗೆ ಮಾತ್ರ.
ಕೀಗಳು ಮತ್ತು ಬಾಸ್ಕೆಟ್‌ಗಳ ಅವಧಿ ಮುಗಿಯುವುದರಿಂದ, ಸ್ಟೋರ್‌ನ ಗಾತ್ರ ಮಿತಿಯೊಳಗೆ ಇರುತ್ತದೆ.

## ಪ್ರತಿಕೃತಿಗಳಾದ್ಯಂತ ಟ್ರೇಸ್‌ಗಳನ್ನು ಪರಸ್ಪರ ಸಂಬಂಧಿಸಿ

ವಿಶೇಷಣವು `traceparent`, `tracestate`ಅನ್ನು, ಮತ್ತು `baggage` ಕೀಗಳನ್ನು
ನಲ್ಲಿ [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
W3C Trace Context ಗಾಗಿ ಕಾಯ್ದಿರಿಸುತ್ತದೆ. `client.py` ಇಡೀ `cheese`
ಕಾರ್ಯಾಚರಣೆಗೆ ಒಂದೇ ಟ್ರೇಸ್ ID ಮತ್ತು ಪ್ರತಿ ಪ್ರಯತ್ನಕ್ಕೆ ಹೊಸ ಸ್ಪ್ಯಾನ್ ID ಕಳುಹಿಸುತ್ತದೆ:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

ಬ್ಯಾಲೆನ್ಸರ್ ತಾನು ಫಾರ್ವರ್ಡ್ ಮಾಡಿದ ಟ್ರೇಸ್ ID ಅನ್ನು ಲಾಗ್ ಮಾಡುತ್ತದೆ; ಪ್ರತಿ ಪ್ರತಿಕೃತಿಯೂ
`tool_call` ಒಳಗೊಂಡಿರುವ `trace_id`, `parent_span_id`, `jsonrpc_id`, ಮತ್ತು
`operation_key`ಕ್ಷೇತ್ರಗಳಿರುವ JSON ಲಾಗ್ ಸಾಲನ್ನು ಬರೆಯುತ್ತದೆ. ನಿರೀಕ್ಷಿತ ಔಟ್‌ಪುಟ್‌ನಲ್ಲಿ, ಪ್ರತಿಕೃತಿ A ಕಮಿಟ್ ಮಾಡಿದ
ಪ್ರಯತ್ನವನ್ನು ಲಾಗ್ ಮಾಡಿತು; ಪ್ರತಿಕೃತಿ B ಮರುಪ್ಲೇ ಅನ್ನು ಲಾಗ್ ಮಾಡಿತು—ಎರಡೂ ಒಂದೇ ಟ್ರೇಸ್
`ba68082fee58d280957fa593d06a6a0d`ಅಡಿಯಲ್ಲಿ. ಆ ID ಹುಡುಕಿದರೆ ಎರಡೂ ಸ್ಪ್ಯಾನ್‌ಗಳು ಸಿಗುತ್ತವೆ.
ತಪ್ಪಾದ `traceparent` ಅನ್ನು ನಿರ್ಲಕ್ಷಿಸಲಾಗುತ್ತದೆ; ಪ್ರತಿಕೃತಿ ಹೊಸ ಟ್ರೇಸ್ ಆರಂಭಿಸುತ್ತದೆ.

ಈ ಲ್ಯಾಬ್ OpenTelemetry ಸ್ಪ್ಯಾನ್‌ಗಳನ್ನು ರಫ್ತು ಮಾಡುವ ಬದಲು ಲಾಗ್ ಸಾಲುಗಳನ್ನು ಬರೆಯುತ್ತದೆ; ಆದ್ದರಿಂದ ನೀವು
ಕಲೆಕ್ಟರ್ ಇಲ್ಲದೆಯೇ ಅವುಗಳನ್ನು ಓದಬಹುದು. ಕ್ಷೇತ್ರದ ಹೆಸರುಗಳು ರಫ್ತುದಾರನು
ಕಳುಹಿಸುವ ಹೆಸರುಗಳೊಂದಿಗೆ ಹೊಂದಿಕೆಯಾಗುತ್ತವೆ.

## ಲೇಟೆನ್ಸಿ, ಕರೆಗಳು ಮತ್ತು ಸ್ಟೋರ್ ಕಾರ್ಯಾಚರಣೆಗಳನ್ನು ಅಳೆಯಿರಿ

ಲೇಟೆನ್ಸಿ ಕೋಷ್ಟಕದಲ್ಲಿ ಪ್ರತಿ ಪ್ರತಿಕೃತಿ *ಪ್ರಕ್ರಿಯೆಗೆ ಒಂದೊಂದು ಸಾಲಿದೆ*, ಆದ್ದರಿಂದ ಮರುಪ್ರಾರಂಭಿಸಿದ ಪ್ರತಿಕೃತಿಗೆ
ಹೊಸ ಸಾಲು ದೊರೆಯುತ್ತದೆ:

- **ಆರಂಭಿಕ ಸಮಯ (ಮಿಲಿಸೆಕೆಂಡ್)**: ಪ್ರಕ್ರಿಯೆ ಆರಂಭಿಸಿದ ಕ್ಷಣದಿಂದ ಅದು ಆರೋಗ್ಯಕರವಾಗುವವರೆಗಿನ ಸಮಯ `/healthz`.
- **ಶೀತ ಸಮಯ (ಮಿಲಿಸೆಕೆಂಡ್)**: ಆ ಪ್ರಕ್ರಿಯೆ ಪೂರೈಸಿದ ಮೊದಲ MCP ವಿನಂತಿಯ ಸಮಯ.
- **ಬೆಚ್ಚಗಿನ p50 (ಮಿಲಿಸೆಕೆಂಡ್)**: ಉಳಿದವುಗಳ ಮಧ್ಯಕ.
- **ವಿನಂತಿಗಳು** ಮತ್ತು **ಸ್ಟೋರ್ ಕಾರ್ಯಾಚರಣೆಗಳು**: ಕ್ಲೈಂಟ್‌ನಿಂದ, ಪ್ರತಿ
  ಪ್ರತಿಕೃತಿಯ ರೂಟ್ ಮೂಲಕ, `/stats` ಮತ್ತು ಲಾಗ್ ಸಾಲುಗಳಿಂದ ಎಣಿಸಲ್ಪಡುತ್ತವೆ. ಪರೀಕ್ಷೆಗಳು ಈ
  ಮೂರು ಎಣಿಕೆಗಳು ಹೊಂದಿಕೆಯಾಗುತ್ತವೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸುತ್ತವೆ.

ಇವು ಒಂದೇ ಯಂತ್ರದಲ್ಲಿನ ಲೂಪ್‌ಬ್ಯಾಕ್ ಅಳತೆಗಳು. ಇಂಟರ್‌ಪ್ರಿಟರ್ ಆರಂಭದಂತಹ ಸಮಯ ಎಲ್ಲಿಗೆ ಹೋಗುತ್ತದೆ ಎಂಬುದನ್ನು ತೋರಿಸುತ್ತವೆ,
ಆದರೆ ಇವು ಕ್ಲೌಡ್ ಲೇಟೆನ್ಸಿಯಲ್ಲ. ಪರೀಕ್ಷೆಗಳು ಸಮಯದ ಮಿತಿಗಳನ್ನು ಅಲ್ಲ, ಇನ್‌ವೇರಿಯಂಟ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತವೆ: ಎರಡೂ ಪ್ರತಿಕೃತಿಗಳು ಸೇವೆ ನೀಡಿದವು ಮತ್ತು ಸ್ಥಿತಿ ಉಳಿಯಿತು.
—

## ಅಳತೆ ಮಾಡಿದ ಅಂಕಿಅಂಶಗಳಿಂದ ವೆಚ್ಚ ಅಂದಾಜಿಸಿ

`cost_estimate.py` ಒಂದು **ಅಂದಾಜು**, ಆಗಿದ್ದು, ಎಂಜಿನಿಯರಿಂಗ್ ಅಭ್ಯಾಸವೆಂದು ಗುರುತಿಸಲಾಗಿದೆ. ಇದು
ಬಿಲ್, ಬೆಲೆಪಟ್ಟಿ ಅಥವಾ ಪ್ರೋಟೋಕಾಲ್ ಅವಶ್ಯಕತೆಯಲ್ಲ:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

ಬೆಲೆಗಳು ಬದಲಾಗುತ್ತವೆ ಮತ್ತು ಪ್ರದೇಶ ಹಾಗೂ ಕರೆನ್ಸಿಯನ್ನು ಅವಲಂಬಿಸಿರುತ್ತವೆ; ಆದ್ದರಿಂದ ಕೋರ್ಸ್ ಅವುಗಳನ್ನು ಒದಗಿಸುವುದಿಲ್ಲ.
ನಕಲಿಸಿ `prices.example.json` ಇದಕ್ಕೆ `prices.json`ಯೂನಿಟ್ ಬೆಲೆಗಳನ್ನು ಲಿಂಕ್ ಮಾಡಿರುವ Azure ಬೆಲೆ ಪುಟಗಳಿಂದ ತುಂಬಿ, ನಂತರ ಚಲಾಯಿಸಿ:
—

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

ಈ ಅಂದಾಜು ಹೊಂದಿಕೆಯಾಗುವ vCPU ಮತ್ತು ಮೆಮೊರಿ ಗಾತ್ರಗಳನ್ನು ಬಳಸುತ್ತದೆ `infra/main.bicep`. ಇದು
ಮಾಸಿಕ ಉಚಿತ ಬಳಕೆಯ ಮಿತಿಯನ್ನು ಕಡಿತಗೊಳಿಸುವುದಿಲ್ಲ; ಏಕೆಂದರೆ ಆ ಮಿತಿಯನ್ನು ನಿಮ್ಮ ಚಂದಾದಾರಿಕೆಯಲ್ಲಿರುವ ಪ್ರತಿಯೊಂದು
ಅಪ್ಲಿಕೇಶನ್ ಹಂಚಿಕೊಳ್ಳುತ್ತದೆ. ಬ್ಯುಸಿ ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ರೇಖೀಯ ಸ್ಕೇಲಿಂಗ್ ಕಂಪ್ಯೂಟ್ ವೆಚ್ಚವನ್ನು ಹೆಚ್ಚಾಗಿ ಅಂದಾಜಿಸುತ್ತದೆ; ಮತ್ತು
ನಿಷ್ಕ್ರಿಯ ಪ್ರತಿಕೃತಿಗಳನ್ನು ಚಾಲನೆಯಲ್ಲೇ ಇಟ್ಟಾಗ `minReplicas` ಅದನ್ನು ಕಡಿಮೆ ಅಂದಾಜಿಸುತ್ತದೆ. ಆದ್ದರಿಂದ ನಿಯೋಜಿಸಿದರೆ ನೈಜ ಅಂಕಿಅಂಶಗಳೊಂದಿಗೆ ಹೋಲಿಸಿ.
—

## ದೀರ್ಘಕಾಲದ ಸ್ಟ್ರೀಮ್‌ಗಳು ಮತ್ತು ಹೋಸ್ಟಿಂಗ್ ಮಿತಿಗಳು

ಕಿರು ಪರಿಕರ ಕರೆಗಳು ಬಹುತೇಕ ಯಾವುದೇ ಹೋಸ್ಟ್‌ನಲ್ಲಿ ಹೊಂದಿಕೊಳ್ಳುತ್ತವೆ. ಒಂದು `subscriptions/listen` ಸ್ಟ್ರೀಮ್ ಮಾತ್ರ
ಭಿನ್ನವಾಗಿದೆ: ಅದರ ಪ್ರತಿಕ್ರಿಯೆ ತೆರೆದಿರುವ ಒಂದೇ ವಿನಂತಿ ಅದು.

| ಪ್ರಶ್ನೆ | `subscriptions/listen` (ಪ್ರೋಟೋಕಾಲ್) | Azure Container Apps | Azure Functions, HTTP ಟ್ರಿಗರ್ |
| --- | --- | --- | --- |
| ಒಂದೇ ವಿನಂತಿ ಎಷ್ಟು ಕಾಲ ಇರಬಹುದು? | ಪ್ರೋಟೋಕಾಲ್‌ನಲ್ಲಿ ಗರಿಷ್ಠ ಮಿತಿಯಿಲ್ಲ. ಕ್ಲೈಂಟ್ ರದ್ದುಪಡಿಸುವವರೆಗೆ, ಸರ್ವರ್ ಮುಗಿಸುವವರೆಗೆ ಅಥವಾ ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್ ಮುಚ್ಚುವವರೆಗೆ ಸ್ಟ್ರೀಮ್ ತೆರೆದಿರುತ್ತದೆ. | ಇನ್‌ಗ್ರೆಸ್ [ವಿನಂತಿಯ ಸಮಯ ಮಿತಿ 240 ಸೆಕೆಂಡುಗಳು](https://learn.microsoft.com/azure/container-apps/ingress-overview). ಬಿಲ್ ಮಾಡಲಾಗುವ ಮೀಸಲಾದ ವರ್ಕ್‌ಲೋಡ್ ಪ್ರೊಫೈಲ್‌ನಲ್ಲಿ ಕಾರ್ಯನಿರ್ವಹಿಸುವ ಪ್ರೀಮಿಯಂ ಇನ್‌ಗ್ರೆಸ್, [4–30 ನಿಮಿಷಗಳ ನಿಷ್ಕ್ರಿಯ ವಿನಂತಿ ಸಮಯ ಮಿತಿಯನ್ನು ಒದಗಿಸುತ್ತದೆ](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (ಡೀಫಾಲ್ಟ್ 4). | HTTP ಟ್ರಿಗರ್ ಹೊಂದಿರುವ ಫಂಕ್ಷನ್ ಪ್ರತಿಕ್ರಿಯಿಸಬೇಕಾದ ಸಮಯ [230 ಸೆಕೆಂಡುಗಳೊಳಗೆ](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) ಪ್ರತಿ ಯೋಜನೆಯಲ್ಲೂ. ನಂತರ ಕ್ಲೈಂಟ್‌ಗೆ `502` ದೋಷ ಸಿಗುತ್ತದೆ; ಆದರೆ ಫಂಕ್ಷನ್ ಚಾಲನೆಯಲ್ಲೇ ಇರುತ್ತದೆ. |
| ಪ್ರತ್ಯೇಕ ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆಯ ಮಿತಿ | ಯಾವುದೂ ಇಲ್ಲ. | ಇನ್‌ಗ್ರೆಸ್ ಹೊರತಾಗಿ ಪ್ರತಿ ವಿನಂತಿಗೂ ಮಿತಿಯಿಲ್ಲ. ಸ್ಕೇಲ್-ಇನ್ ಆಗುವವರೆಗೆ ಪ್ರತಿಕೃತಿಗಳು ಚಲಿಸುತ್ತವೆ. | ಫಂಕ್ಷನ್ ಸಮಯ ಮಿತಿ: Consumption ನಲ್ಲಿ ಡೀಫಾಲ್ಟ್ 5 ನಿಮಿಷ, ಗರಿಷ್ಠ 10. Flex Consumption, Premium ಮತ್ತು Dedicated ನಲ್ಲಿ: ಡೀಫಾಲ್ಟ್ 30 ನಿಮಿಷ. |
| ಸ್ಟ್ರೀಮ್ ಅನಿರೀಕ್ಷಿತವಾಗಿ ಕೊನೆಗೊಂಡರೆ ಏನಾಗುತ್ತದೆ? | ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್ [ಪೂರ್ಣಗೊಳಿಸುವ ಫಲಿತಾಂಶವಿಲ್ಲದೆ ಮುಚ್ಚುತ್ತದೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). ಕ್ಲೈಂಟ್ ಮರುಸಂಪರ್ಕಿಸಬಹುದು, ಮತ್ತೆ `subscriptions/listen` ಕಳುಹಿಸಬೇಕು, ಮತ್ತು ಪ್ರಸ್ತುತ ಸ್ಥಿತಿಯನ್ನು ಪಡೆಯಬೇಕು; ಏಕೆಂದರೆ ತಪ್ಪಿಹೋದ ಅಧಿಸೂಚನೆಗಳನ್ನು ಮರುಪ್ಲೇ ಮಾಡುವುದಿಲ್ಲ. | ಅದೇ ಪ್ರೋಟೋಕಾಲ್ ನಿಯಮಗಳು. ಸ್ಕೇಲ್-ಇನ್ ಅಥವಾ ಹೊಸ ರಿವಿಷನ್ ಕೂಡ ತೆರೆದಿರುವ ಸ್ಟ್ರೀಮ್‌ಗಳನ್ನು ಕೊನೆಗೊಳಿಸಬಹುದು. | ಅದೇ ಪ್ರೋಟೋಕಾಲ್ ನಿಯಮಗಳು, ಆದರೆ ಹೆಚ್ಚು ಬಾರಿ ಎದುರಾಗುತ್ತವೆ. |
| ಈ ಲ್ಯಾಬ್‌ಗೆ ಹೊಂದಾಣಿಕೆ | ಬಳಸಿಲ್ಲ. ಈ ಲ್ಯಾಬ್‌ನ ಪರಿಕರಗಳು ಕಿರು ಕರೆಗಳಾಗಿವೆ. | ಕಿರು ಕರೆಗಳಿಗೆ ಉತ್ತಮ ಹೊಂದಾಣಿಕೆ. ದೀರ್ಘ ಸ್ಟ್ರೀಮ್‌ಗಳಿಗೆ ಮರುಸಂಪರ್ಕಿಸಿ-ಮತ್ತೆಪಡೆಯುವ ಕ್ಲೈಂಟ್ ಅಗತ್ಯ. | ಕಿರು ಕರೆಗಳು ಹೊಂದಿಕೊಳ್ಳುತ್ತವೆ. ದೀರ್ಘಕಾಲ ತೆರೆದಿರುವ ಆಲಿಸುವ ಸ್ಟ್ರೀಮ್ HTTP ಮಿತಿಗೆ ಹೊಂದಿಕೆಯಾಗುವುದಿಲ್ಲ. |

ಹೋಸ್ಟಿಂಗ್ ಮಿತಿಗಳು ಪ್ಲಾಟ್‌ಫಾರ್ಮ್‌ನ ವಾಸ್ತವಾಂಶಗಳು. ಪದೇಪದೇ ಮರುಸಂಪರ್ಕಗಳನ್ನು ಒಪ್ಪಿಕೊಳ್ಳಬೇಕೇ ಎಂಬುದು
ಎಂಜಿನಿಯರಿಂಗ್ ಅಭ್ಯಾಸ; ಪ್ರೋಟೋಕಾಲ್ ಅವಶ್ಯಕತೆಯಲ್ಲ. 240-ಸೆಕೆಂಡಿನ
Container Apps ಮಿತಿಯು ಈವೆಂಟ್‌ಗಳನ್ನು ಕಳುಹಿಸುತ್ತಲೇ ಇರುವ ಸ್ಟ್ರೀಮ್ ಅನ್ನು ಕಡಿತಗೊಳಿಸುತ್ತದೆಯೇ ಎಂಬುದು ಇಲ್ಲಿ
ಪರಿಶೀಲಿಸಲಾಗಿಲ್ಲ. ಅದನ್ನು ಅವಲಂಬಿಸುವ ಮೊದಲು ನಿಮ್ಮದೇ ನಿಯೋಜನೆಯಲ್ಲಿ ಪರೀಕ್ಷಿಸಿ.

## ಐಚ್ಛಿಕ: ಕಡಿಮೆ ಬಜೆಟ್‌ನಲ್ಲಿ Azure Container Apps ಗೆ ನಿಯೋಜಿಸಿ

> [!IMPORTANT]
> **ಪರಿಶೀಲಿಸದ ನಿಯೋಜನೆ.** ಕೋರ್ಸ್‌ನ ಲೇಖಕರು Bicep CLI 0.49.2 ಬಳಸಿ ಕಂಪೈಲ್ ಮಾಡಿ ಲಿಂಟ್ ಮಾಡಿದ್ದಾರೆ, ಆದರೆ
> `infra/main.bicep` ಇದನ್ನು ಬಳಸಿ ಇಮೇಜ್ ನಿರ್ಮಿಸಿಲ್ಲ ಅಥವಾ
> ಇದನ್ನು ನಿಯೋಜಿಸಿ. ಈ ಹಂತಗಳು ಬಿಲ್ ಆಗುವ ಸಂಪನ್ಮೂಲಗಳನ್ನು ರಚಿಸುತ್ತವೆ: ಒಂದು Basic
> ಕಂಟೇನರ್ ರಿಜಿಸ್ಟ್ರಿ, ಒಂದು ಸಂಗ್ರಹ ಖಾತೆ, ಒಂದು Log Analytics ಕಾರ್ಯಸ್ಥಳ, ಮತ್ತು ಒಂದು
> ಕಂಟೇನರ್ ಆಪ್. ಬಜೆಟ್ ಎಚ್ಚರಿಕೆಗಳನ್ನು ಕಳುಹಿಸುತ್ತದೆ, ಆದರೆ ವೆಚ್ಚವನ್ನು ನಿಲ್ಲಿಸುವುದಿಲ್ಲ; ವೆಚ್ಚದ
> ಡೇಟಾ ಬರಲು 8–24 ಗಂಟೆಗಳ ವಿಳಂಬವಾಗಬಹುದು. ಮುಗಿಸಿದ ನಂತರ ಎಲ್ಲವನ್ನೂ ಅಳಿಸಿ.

`infra/main.bicep` ನಿಯೋಜನೆಯನ್ನು ಚಿಕ್ಕದಾಗಿರಿಸುತ್ತದೆ:

- `minReplicas: 0` ಪೂರ್ವನಿಯೋಜಿತವಾಗಿ, ಆದ್ದರಿಂದ ಆಪ್ [ಶೂನ್ಯಕ್ಕೆ ಇಳಿಯುತ್ತದೆ](https://learn.microsoft.com/azure/container-apps/scale-app)
  ಮತ್ತು ನಿಷ್ಕ್ರಿಯವಾಗಿರುವಾಗ ಬಳಕೆಯ ಶುಲ್ಕವಿರುವುದಿಲ್ಲ.
- `maxReplicas: 2`, ಟೆಂಪ್ಲೇಟ್ ಅನುಮತಿಸುವ ಗರಿಷ್ಠ ಮಿತಿ.
- ಸೆಷನ್ ಅಫಿನಿಟಿ `none`, ಏಕ ಪರಿಷ್ಕರಣೆ ಮೋಡ್, ಮತ್ತು ಪ್ರತಿ
  ಪ್ರತಿಕೃತಿಗೆ 0.25 vCPU ಮತ್ತು 0.5 GiB.
- Log Analytics ದೈನಂದಿನ ಇನ್‌ಜೆಶನ್ ಮಿತಿ ಮತ್ತು 30 ದಿನಗಳ ಧಾರಣಾವಧಿ.
- ನೈಜ ವೆಚ್ಚದ 50% ಮತ್ತು 90% ಹಾಗೂ ಮುನ್ಸೂಚನೆಯ ವೆಚ್ಚದ 100% ತಲುಪಿದಾಗ ಎಚ್ಚರಿಕೆ ನೀಡುವ ಮಾಸಿಕ ಬಜೆಟ್.
  ಮುನ್ಸೂಚನೆಯ ವೆಚ್ಚ.
- ನಿರ್ವಹಿತ ಗುರುತಿನ ಮೂಲಕ ಪಡೆಯಲಾದ ಇಮೇಜ್, ಮತ್ತು ರಹಸ್ಯವಾಗಿ ರವಾನಿಸಲಾದ ಯಾದೃಚ್ಛಿಕ ಬೇಯರ್ ಟೋಕನ್‌ಗಳು. ಸರ್ವರ್
  ಸಾರ್ವಜನಿಕ ಫಿಕ್ಸ್ಚರ್ ಟೋಕನ್‌ಗಳೊಂದಿಗೆ ಲೂಪ್‌ಬ್ಯಾಕ್ ವಿಳಾಸದ ಹೊರಗೆ ಪ್ರಾರಂಭಿಸಲು ನಿರಾಕರಿಸುತ್ತದೆ.
  ಟೋಕನ್‌ಗಳು.

> [!WARNING]
> ಟೆಂಪ್ಲೇಟ್ SQLite ಫೈಲ್ ಅನ್ನು Azure Files ಹಂಚಿಕೆಯಿಂದ ಮೌಂಟ್ ಮಾಡುತ್ತದೆ. ಇದರಿಂದ
> ಈ ಅಭ್ಯಾಸದಲ್ಲಿ ಬದಲಾಯಿಸುವ ಅಂಶ ಒಂದೇ ಇರುತ್ತದೆ, ಆದರೆ ನೆಟ್‌ವರ್ಕ್ ಫೈಲ್ ಸಿಸ್ಟಮ್‌ನಲ್ಲಿರುವ SQLite
> ಕಡಿಮೆ ಸಮಕಾಲೀನತೆ ಇದ್ದಾಗ ಮಾತ್ರ ಸುರಕ್ಷಿತ,
> [SQLite ನ ಸ್ವಂತ ಮಾರ್ಗದರ್ಶನ](https://www.sqlite.org/useovernet.html). ನೈಜ
> ಟ್ರಾಫಿಕ್‌ಗಾಗಿ, ಅದೇ ಸ್ಟೋರ್ ಒಪ್ಪಂದವನ್ನು ನಿರ್ವಹಿತ ಡೇಟಾಬೇಸ್‌ನಲ್ಲಿ ಬಳಸಿ.

PowerShell 7 ಮತ್ತು Azure CLI ಬಳಸಿ ನಿಯೋಜಿಸಿ. `az acr build` ಇಮೇಜ್ ಅನ್ನು
Azure ನಲ್ಲಿ ನಿರ್ಮಿಸುತ್ತದೆ, ಆದ್ದರಿಂದ ನಿಮಗೆ Docker ಅಗತ್ಯವಿಲ್ಲ:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

ಸ್ಕ್ರಿಪ್ಟ್ MCP URL ಅನ್ನು ಮುದ್ರಿಸುತ್ತದೆ ಮತ್ತು ಹೊಂದಿಸುತ್ತದೆ `TWO_REPLICAS_TOKEN` ಮತ್ತು
`TWO_REPLICAS_BOB_TOKEN` ಅವುಗಳನ್ನು ಮುದ್ರಿಸದೆ ನಿಮ್ಮ PowerShell ಸೆಷನ್‌ನಲ್ಲಿ.

ಎರಡು ಬೆಚ್ಚಗಿನ ಪ್ರತಿಕೃತಿಗಳನ್ನು ಅಳೆಯಲು, ಅಳೆಯುವಾಗ ಮಾತ್ರ ಕನಿಷ್ಠ ಮಿತಿಯನ್ನು ಹೆಚ್ಚಿಸಿ:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

ಶೀತ ಪ್ರಾರಂಭವನ್ನು ಅಳೆಯಲು, ಆಪ್ ಶೂನ್ಯಕ್ಕೆ ಇಳಿಯುವವರೆಗೆ ಕಾಯಿರಿ. ಸ್ಕೇಲ್-ಇನ್
ಕೂಲ್‌ಡೌನ್ ನಂತರ ನಡೆಯುತ್ತದೆ, ಆದ್ದರಿಂದ ಇದನ್ನು ಬಳಸಿ ಪರಿಶೀಲಿಸಿ
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
ನಂತರ ಕ್ಲೈಂಟ್ ಅನ್ನು ಮತ್ತೆ ಚಲಾಯಿಸಿ. ಅದರ ಮೊದಲ ವಿನಂತಿಯಲ್ಲಿ ಪ್ರತಿಕೃತಿಯ ಪ್ರಾರಂಭವೂ ಸೇರಿರುತ್ತದೆ.

ಪ್ರತಿಕೃತಿಗಳ ಹೆಸರುಗಳು ಈ `CONTAINER_APP_REPLICA_NAME` ಪರಿಸರ ಚರದಿಂದ ಬರುತ್ತವೆ.
ಸ್ಟೋರ್ ಕಾರ್ಯಾಚರಣೆಗಳು ಮತ್ತು ಟ್ರೇಸ್ ಸಂಬಂಧೀಕರಣವು
[Log Analytics‌ನ ಕನ್ಸೋಲ್ ಲಾಗ್‌ಗಳಿಂದ ಬರುತ್ತವೆ](https://learn.microsoft.com/azure/container-apps/log-monitoring):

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

Azure ಪೋರ್ಟಲ್‌ನಲ್ಲಿ ನೈಜ ವೆಚ್ಚವನ್ನು ಅಳೆಯಿರಿ: ಇದನ್ನು ತೆರೆಯಿರಿ **ವೆಚ್ಚ ನಿರ್ವಹಣೆ** > **ವೆಚ್ಚ
ವಿಶ್ಲೇಷಣೆ**, ವ್ಯಾಪ್ತಿಯನ್ನು ನಿಮ್ಮ ಸಂಪನ್ಮೂಲ ಗುಂಪಿಗೆ ಹೊಂದಿಸಿ, ಹೀಗೆ ಗುಂಪುಮಾಡಿ **ಮೀಟರ್**, ಮತ್ತು ಬಳಸಿ
ದೈನಂದಿನ ವಿವರಮಟ್ಟ. ಇದನ್ನು ನಿಮ್ಮ `cost_estimate.py` ಔಟ್‌ಪುಟ್‌ನೊಂದಿಗೆ ಹೋಲಿಸಿ ಮತ್ತು
ನಿಮ್ಮ ಅಂದಾಜುಗಳನ್ನು ಹೊಂದಿಸಿ. ಡೇಟಾ ಬರಲು ಒಂದು ದಿನ ಕಾಯಿರಿ.

ಎಲ್ಲವನ್ನೂ ಅಳಿಸಿ:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

ಎರಡನೇ ಆಜ್ಞೆಯು `false` ಅಳಿಸುವಿಕೆ ಪೂರ್ಣಗೊಂಡಾಗ ಮುದ್ರಿಸುತ್ತದೆ.

## ಪರಿಶೀಲಿಸಿ

ಪರೀಕ್ಷೆಗಳನ್ನು ಇಲ್ಲಿಂದ ಚಲಾಯಿಸಿ `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

ನಿರೀಕ್ಷಿತ ಫಲಿತಾಂಶ: `7 passed`. ಪ್ರತಿಯೊಂದು ಪರೀಕ್ಷೆಯೂ ತನ್ನದೇ ಆದ ಎರಡು ಪ್ರತಿಕೃತಿಗಳನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತದೆ, ಆದ್ದರಿಂದ
ಪರೀಕ್ಷಾ ಸಮೂಹಕ್ಕೆ ಒಂದು ಅಥವಾ ಎರಡು ನಿಮಿಷ ಬೇಕಾಗುತ್ತದೆ. ಇದನ್ನು ಸೇರಿಸಿ `-s` ವಿಳಂಬದ ಕೋಷ್ಟಕವನ್ನು ನೋಡಲು.

| ಮಾನದಂಡ | ಪರೀಕ್ಷೆ |
| --- | --- |
| ಕರೆಗಳು ಎರಡು ಪ್ರಕ್ರಿಯೆಗಳ ನಡುವೆ ಪರ್ಯಾಯವಾಗಿ ಸಾಗುತ್ತವೆ; ಒಂದು ಪ್ರತಿಕೃತಿಯಿಂದ ಪಡೆದ ಹ್ಯಾಂಡಲ್ ಮತ್ತೊಂದರಲ್ಲಿ ಸೆಷನ್ ಹೆಡರ್ ಇಲ್ಲದೆಯೇ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ | `test_calls_alternate_and_handle_works_on_both_replicas` |
| ಮತ್ತೊಂದು ಪ್ರಿನ್ಸಿಪಲ್‌ಗೆ ಎರಡೂ ಪ್ರತಿಕೃತಿಗಳಲ್ಲೂ ಪ್ರವೇಶ ನಿರಾಕರಿಸಲಾಗುತ್ತದೆ, ಮತ್ತು ಟೋಕನ್ ಇಲ್ಲದ ವಿನಂತಿಗೆ `401` | `test_other_principal_is_denied_on_either_replica` |
| ಹ್ಯಾಂಡಲ್ ರಚಿಸಿದ ಪ್ರತಿಕೃತಿಯನ್ನು ಸ್ಥಗಿತಗೊಳಿಸಿ, ಇನ್ನೊಂದರಲ್ಲಿ ಕೆಲಸ ಮುಂದುವರಿಸಿ, ಅದನ್ನು ಮರುಪ್ರಾರಂಭಿಸಿ, ಎರಡರಲ್ಲೂ ಅದೇ ಸ್ಥಿತಿಯನ್ನು ಓದಿ; bob ಗೆ ಇನ್ನೂ ಪ್ರವೇಶ ನಿರಾಕರಿಸಲಾಗುತ್ತದೆ | `test_recycling_a_replica_preserves_authorized_state` |
| ಕಮಿಟ್ ಆದ ನಂತರದ ಕ್ರ್ಯಾಶ್ ಅನ್ನು ಹೊಸ JSON-RPC ಮೂಲಕ ಮರುಪ್ರಯತ್ನಿಸಲಾಗುತ್ತದೆ `id` ಮತ್ತು ಅದೇ ಕಾರ್ಯಾಚರಣೆ ಕೀಲಿಯೊಂದಿಗೆ, ನಕಲಿ ಐಟಂ ರಚನೆಯಾಗುವುದಿಲ್ಲ; ಬೇರೆ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳಿಗಾಗಿ ಅದೇ ಕೀಲಿಯನ್ನು ಮರುಬಳಸಿದರೆ ನಿರಾಕರಿಸಲಾಗುತ್ತದೆ | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| ಒಂದು ಟ್ರೇಸ್ ID ಬ್ಯಾಲೆನ್ಸರ್ ಮತ್ತು ಎರಡೂ ಪ್ರತಿಕೃತಿಗಳನ್ನು ಸಂಪರ್ಕಿಸುತ್ತದೆ; ತಪ್ಪಾದ `traceparent` ಹೊಸ ಟ್ರೇಸ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತದೆ | `test_traceparent_correlates_spans_across_replicas` |
| ಶೀತ ಮತ್ತು ಬೆಚ್ಚಗಿನ ವಿಳಂಬ, ಪ್ರತಿ ಪ್ರತಿಕೃತಿಯ ವಿನಂತಿಗಳು, ಮತ್ತು ಸ್ಟೋರ್ ಕಾರ್ಯಾಚರಣೆಗಳನ್ನು ಅಳೆಯಲಾಗುತ್ತದೆ, ಮೂರು ರೀತಿಯಲ್ಲಿ ಎಣಿಸಲಾಗುತ್ತದೆ, ಹಾಗೂ ಲೇಬಲ್ ಮಾಡಿದ ಅಂದಾಜಿಗೆ ಬಳಸಲಾಗುತ್ತದೆ | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| ಲೂಪ್‌ಬ್ಯಾಕ್ ವಿಳಾಸದ ಹೊರಗೆ ಬದ್ಧವಾಗಿರುವ ಪ್ರತಿಕೃತಿಯು ಸಾರ್ವಜನಿಕ ಫಿಕ್ಸ್ಚರ್ ಟೋಕನ್‌ಗಳನ್ನು ನಿರಾಕರಿಸುತ್ತದೆ | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

ನಿಮ್ಮನ್ನು ನೀವೇ ಪರೀಕ್ಷಿಸಿಕೊಳ್ಳಿ:

- ಬ್ಯಾಲೆನ್ಸರ್ ಸಂಪರ್ಕ ದೋಷದ ಸಂದರ್ಭದಲ್ಲಿ ಫೇಲ್‌ಓವರ್ ಮಾಡಬಹುದು, ಆದರೆ ಅದು ಈಗಾಗಲೇ ವಿನಂತಿಯನ್ನು
  ಕಳುಹಿಸಿದ ನಂತರ ಏಕೆ ಮಾಡಲಾಗುವುದಿಲ್ಲ?
- ಮರುಪ್ರಯತ್ನದಲ್ಲಿ ಕಾರ್ಯಾಚರಣೆ ಕೀಲಿಯನ್ನು ಮರುಬಳಸಿ, ಆದರೆ ಐಟಂ ಅನ್ನು ಬದಲಿಸಿದರೆ ಏನು ತಪ್ಪಾಗಬಹುದು
  ಐಟಂ?
- ಕೋಷ್ಟಕದಲ್ಲಿನ ಯಾವ ಸಂಖ್ಯೆಗಳು Azure ನಲ್ಲಿ ಬದಲಾಗುತ್ತವೆ, ಮತ್ತು ಯಾವುವು
  ಅದೇ ಆಗಿರುತ್ತವೆ?

## ಮೂಲದ ವಿವರಗಳು

ನಿರ್ದಿಷ್ಟೀಕರಣ (2026-07-28):

- [ಸ್ಥಿತಿರಹಿತತೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  ಮತ್ತು [`_meta` ಟ್ರೇಸ್ ಸಂದರ್ಭ](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [ಸ್ಟ್ರೀಮೆಬಲ್ HTTP ಸಾರಿಗೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [ಚಂದಾದಾರಿಕೆಗಳು ಮತ್ತು ರದ್ದತಿ](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python SDK `mcp==2.3.0`
([ಬಿಡುಗಡೆ](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, ಮತ್ತು `streamable_http_app()` ಜೊತೆಗೆ
  `stateless_http=True` ಮತ್ತು `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` ಕ್ಲೈಂಟ್‌ನ `_meta`ಅನ್ನು ಹೊತ್ತುಕೊಂಡು ಹೋಗುತ್ತದೆ, ಇದರಲ್ಲಿ
  `traceparent`: `src/mcp/server/mcpserver/context.py` ಮತ್ತು
  `src/mcp/server/context.py`.
- ಹೊಸ JSON-RPC `id` ಪ್ರತಿ ವಿನಂತಿಗೆ: `src/mcp/shared/jsonrpc_dispatcher.py`.
- ಒಂದು `502` ಬ್ಯಾಲೆನ್ಸರ್‌ನಿಂದ ಬಂದಾಗ ಹೀಗೆ ಕಾಣಿಸುತ್ತದೆ `MCPError` ಕೋಡ್‌ನೊಂದಿಗೆ `-32603`:
  `src/mcp/client/streamable_http.py`.

Microsoft Learn‌ನಲ್ಲಿರುವ Azure ಕುರಿತು:

- [ಇನ್‌ಗ್ರೆಸ್ ಅವಲೋಕನ](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [ಸೆಷನ್ ಅಫಿನಿಟಿ](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  ಮತ್ತು [ಪರಿಸರದ ಇನ್‌ಗ್ರೆಸ್ ಸೆಟ್ಟಿಂಗ್‌ಗಳು](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [ಸ್ಕೇಲಿಂಗ್ ನಿಯಮಗಳು ಮತ್ತು ಪ್ರತಿಕೃತಿ ಮಿತಿಗಳು](https://learn.microsoft.com/azure/container-apps/scale-app),
  [ಆರೋಗ್ಯ ಪರಿಶೀಲನಾ ಪ್ರೋಬ್‌ಗಳು](https://learn.microsoft.com/azure/container-apps/health-probes),
  ಮತ್ತು [Azure Files ಸಂಗ್ರಹಣಾ ಮೌಂಟ್‌ಗಳು](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [ಬಿಲ್ಲಿಂಗ್ ಮತ್ತು ಉಚಿತ ಅನುದಾನ](https://learn.microsoft.com/azure/container-apps/billing)
  ಮತ್ತು [ಅಂತರ್ನಿರ್ಮಿತ ಪರಿಸರ ಚರಗಳು](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Azure Functions ಸಮಯ ಮಿತಿಗಳು](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  ಮತ್ತು [HTTP ಟ್ರಿಗರ್ ಮಿತಿಗಳು](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [ಬಜೆಟ್‌ಗಳನ್ನು ರಚಿಸಿ](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  ಮತ್ತು [Log Analytics ದೈನಂದಿನ ಮಿತಿ](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- ಬೆಲೆಗಳು: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), ಮತ್ತು
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

ಕೋರ್ಸ್‌ನ ಲೇಖಕರು ಇದನ್ನು ಸಂಗ್ರಹಿಸಿ ಲಿಂಟ್ ಮಾಡಿದ್ದಾರೆ `infra/main.bicep` (Bicep CLI 0.49.2,
ಯಾವುದೇ ಎಚ್ಚರಿಕೆಗಳಿಲ್ಲ) ಮತ್ತು ಪಾರ್ಸ್ ಮಾಡಿದ್ದಾರೆ `infra/deploy.ps1` ಯಾವುದೇ ದೋಷಗಳಿಲ್ಲದೆ. ಪರಿಶೀಲಿಸದವು: ಒಂದು
ಟೆಂಪ್ಲೇಟ್‌ನ ನಿಯೋಜನೆ, ಇಮೇಜ್ ನಿರ್ಮಾಣ, ನಿಯೋಜನಾ ಸ್ಕ್ರಿಪ್ಟ್‌ನ ಕಾರ್ಯಾಚರಣೆ,
Azure Files‌ನಲ್ಲಿನ SQLite ಲಾಕಿಂಗ್, ಬಜೆಟ್ ಅಳಿಸುವಿಕೆ, KQL ಪ್ರಶ್ನೆಗಳು, ನೈಜ ವೆಚ್ಚ,
ಮತ್ತು Container Apps ಅಥವಾ Functions ದೀರ್ಘವಾದ `subscriptions/listen`
ಸ್ಟ್ರೀಮ್ ಅನ್ನು ಹೇಗೆ ನಿರ್ವಹಿಸುತ್ತವೆ.

## ಮುಂದೇನು

ಹಿಂದಿರುಗಿ [ಲ್ಯಾಬ್ 10, ನಿಯೋಜನಾ ತಂತ್ರಗಳಿಗೆ](../README.md), ಅಥವಾ ಓದಿ
[ಉತ್ಪಾದನಾ ಮಾದರಿಗಳಿಗಾಗಿ ಸ್ಥಿತಿರಹಿತ MCP ಅಪ್ಲಿಕೇಶನ್ ಅನ್ನು ಅಳೆಯಿರಿ](../../../05-AdvancedTopics/mcp-scaling/README.md)
.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->