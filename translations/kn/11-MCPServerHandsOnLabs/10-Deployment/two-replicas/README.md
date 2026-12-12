# ಅದೇ ಕರೆಯನ್ನು ಎರಡು ನೈಜ ಪ್ರತಿರೂಪಗಳಲ್ಲಿ ಚಲಾಯಿಸಿ

> ಈ ಪಾಠದ ಗುರಿ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ಈ ಐಚ್ಛಿಕ ಪಾಠವು ವಿಸ್ತರಿಸುವುದು [ಲ್ಯಾಬ್ 10, ನಿಯೋಜನಾ ತಂತ್ರಗಳು](../README.md). ನೀವು ಪ್ರಾರಂಭಿಸುವುದು
ಎರಡು MCP ಸರ್ವರ್‌ಗಳನ್ನು ಪ್ರತ್ಯೇಕ ಆಪರೇಟಿಂಗ್ ಸಿಸ್ಟಂ ಪ್ರಕ್ರಿಯೆಗಳಾಗಿ ಚಲಾಯಿಸಿ, ಅವುಗಳ ಮುಂದೆ ರೌಂಡ್-ರಾಬಿನ್ ಪ್ರಾಕ್ಸಿಯನ್ನು ಇರಿಸಿ
ಮತ್ತು ಅವುಗಳಿಗೆ ಒಂದೇ ಹಂಚಿಕೆಯ ಸ್ಟೋರ್ ಒದಗಿಸಿ. ನಂತರ ಅವುಗಳಲ್ಲಿ ಒಂದನ್ನು ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿ ನಿಲ್ಲಿಸಿ
ನಿಮ್ಮ ಕರೆ ಮಾಡುವ ವ್ಯವಸ್ಥೆಗೆ ಅದು ತಿಳಿಯುವುದಿಲ್ಲ ಎಂಬುದನ್ನು ಪರಿಶೀಲಿಸಿ.

ಇದನ್ನು ಇಬ್ಬರು ಸಹಾಯಕರಿರುವ ಮತ್ತು ಒಂದೇ ರ್ಯಾಕ್ ಹೊಂದಿರುವ ಕೋಟ್ ಚೆಕ್‌ನಂತೆ ಕಲ್ಪಿಸಿಕೊಳ್ಳಿ. ನಿಮ್ಮ ಟಿಕೆಟ್ ಸಂಖ್ಯೆ
ಸಹಾಯಕರ ನೆನಪಿನಲ್ಲಿ ಅಲ್ಲ, ರ್ಯಾಕ್‌ನಲ್ಲಿರುತ್ತದೆ; ಆದ್ದರಿಂದ ಯಾವುದೇ ಸಹಾಯಕ ನಿಮ್ಮ
ಕೋಟ್ ಅನ್ನು ತಂದುಕೊಡಬಹುದು. ಆದರೂ ಟಿಕೆಟ್ ನಿಮ್ಮದೇ ಎಂದು ಸಹಾಯಕ ಪರಿಶೀಲಿಸುತ್ತಾನೆ. ಒಬ್ಬ ಸಹಾಯಕ
ವಿರಾಮಕ್ಕೆ ಹೋದರೂ, ಇನ್ನೊಬ್ಬ ಅದೇ ರ್ಯಾಕ್‌ನಿಂದ ಕೆಲಸ ಮುಂದುವರಿಸುತ್ತಾನೆ.

ಸ್ಥಳೀಯ ಭಾಗಕ್ಕೆ 45–60 ನಿಮಿಷಗಳನ್ನು ಮೀಸಲಿಡಿ. Azure ಭಾಗ ಐಚ್ಛಿಕವಾಗಿದೆ.

## ನೀವು ಕಲಿಯುವ ವಿಷಯಗಳು

- 2026-07-28 ಸರ್ವರ್‌ಗೆ ಸೆಷನ್ ಅಫಿನಿಟಿ ಏಕೆ ಅಗತ್ಯವಿಲ್ಲ ಮತ್ತು ಅದರ ಬದಲಿಗೆ ಏನು ಬಳಸಲಾಗುತ್ತದೆ.
- ಸರ್ವರ್ ನೀಡಿದ ಹ್ಯಾಂಡಲ್ ಅನ್ನು ರಚಿಸಿದ ಕರೆ ಮಾಡುವವರಿಗೇ ಹೇಗೆ ಬದ್ಧವಾಗಿಡಲಾಗುತ್ತದೆ ಎಂಬುದು
  ಪ್ರತಿಯೊಂದು ಪ್ರತಿರೂಪದಲ್ಲಿಯೂ.
- ಪ್ರತಿರೂಪವು ಕಮಿಟ್ ಮಾಡಿದ ನಂತರ ಸತ್ತಾಗ ಸುರಕ್ಷಿತವಾಗಿ ಮರುಪ್ರಯತ್ನಿಸುವುದು ಹೇಗೆ: ಹೊಸ JSON-RPC
  `id`, ಅದೇ ಅಪ್ಲಿಕೇಶನ್ ಕಾರ್ಯಾಚರಣೆ ಕೀ, ಮತ್ತು ಯಾವುದೇ ನಕಲಿ ಅಡ್ಡಪರಿಣಾಮವಿಲ್ಲದೆ.
- W3C `traceparent` ನಲ್ಲಿ `_meta` ವಿಭಿನ್ನ ಪ್ರತಿರೂಪಗಳ ಸ್ಪ್ಯಾನ್‌ಗಳನ್ನು ಜೋಡಿಸಲು ಹೇಗೆ ಸಹಾಯ ಮಾಡುತ್ತದೆ
  .
- ಕೋಲ್ಡ್ ಮತ್ತು ವಾರ್ಮ್ ಲೇಟೆನ್ಸಿ, ಪ್ರತಿ ಪ್ರತಿರೂಪದ ಕರೆಗಳು ಮತ್ತು ಸ್ಟೋರ್
  ಕಾರ್ಯಾಚರಣೆಗಳನ್ನು ಅಳೆಯುವುದು, ನಂತರ ಆ ಎಣಿಕೆಗಳನ್ನು ವೆಚ್ಚದ *ಅಂದಾಜಾಗಿ*.
- ದೀರ್ಘ `subscriptions/listen` ಸ್ಟ್ರೀಮ್ ಮತ್ತು ಸರ್ವರ್‌ಲೆಸ್ ಸಮಯ ಮಿತಿಗಳು ಏಕೆ
  ವಿಭಿನ್ನ ದಿಕ್ಕುಗಳಲ್ಲಿ ಎಳೆಯುತ್ತವೆ ಎಂಬುದು.

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

- ಪೂರ್ಣಗೊಳಿಸಿ [ಸ್ಟೇಟ್‌ಲೆಸ್ ವಿನಂತಿಗಳು ಮತ್ತು ಸ್ಪಷ್ಟ ಹ್ಯಾಂಡಲ್‌ಗಳು](../../../03-GettingStarted/17-stateless-core/README.md).
  ಈ ಲ್ಯಾಬ್ ತನ್ನ ಇನ್-ಪ್ರೊಸೆಸ್ ಪ್ರತಿರೂಪಗಳನ್ನು ನೈಜ ಪ್ರಕ್ರಿಯೆಗಳಿಗೆ ಸ್ಥಳಾಂತರಿಸುತ್ತದೆ.
- ಓದಿ [ಚಂದಾದಾರಿಕೆಗಳು ಮತ್ತು ಬದಲಾವಣೆ ಈವೆಂಟ್‌ಗಳು](../../../03-GettingStarted/19-subscriptions/README.md)
  ಈ ಲ್ಯಾಬ್‌ನ ನಂತರದ ಹೋಲಿಕೆ ಕೋಷ್ಟಕಕ್ಕಾಗಿ.
- CPython 3.13.17 (ಕೋರ್ಸ್‌ನ ಗುರಿ ಆವೃತ್ತಿ) ಮತ್ತು `mcp==2.3.0`. ದಾಖಲಿಸಿದ ರನ್‌ಗಳು
  ಕೆಳಗೆ Windows‌ನಲ್ಲಿ CPython 3.13.14 ಬಳಸಿ ನಡೆಸಲಾಗಿದೆ.
- ಸ್ಥಳೀಯ ಭಾಗಕ್ಕೆ Docker, ಕ್ಲೌಡ್ ಖಾತೆ, ಮಾದರಿ API ಅಥವಾ ರುಜುವಾತುಗಳು ಅಗತ್ಯವಿಲ್ಲ.

## ಫಿಕ್ಸ್ಚರ್ ಹೇಗೆ ಒಟ್ಟಿಗೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ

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
| `server.py` | ಒಂದು ಪ್ರತಿರೂಪ. JSON ಪ್ರತಿಕ್ರಿಯೆಗಳಿರುವ ಸ್ಟೇಟ್‌ಲೆಸ್ Streamable HTTP. ಟೂಲ್‌ಗಳು `MCPServer` , ಮತ್ತು `create_basket`, `add_item`. ಬೇರರ್ ಟೋಕನ್ ಅನ್ನು ಪ್ರಿನ್ಸಿಪಲ್‌ಗೆ ಮ್ಯಾಪ್ ಮಾಡುತ್ತದೆ, `view_basket`ಮತ್ತು `x-replica` ಪ್ರತಿಕ್ರಿಯೆ ಹೆಡರ್‌ಗಳನ್ನು ಸೇರಿಸಿ, `x-replica-pid` ಅನ್ನು ಒದಗಿಸುತ್ತದೆ. `/healthz`. |
| `balancer.py` | ಸಣ್ಣ ರೌಂಡ್-ರಾಬಿನ್ ರಿವರ್ಸ್ ಪ್ರಾಕ್ಸಿ. ಅದು ಕರೆ ಮಾಡುವವರನ್ನು ಯಾವುದೇ ಪ್ರತಿರೂಪಕ್ಕೆ ಸ್ಥಿರವಾಗಿ ಜೋಡಿಸುವುದಿಲ್ಲ. ಸಂಪರ್ಕಿಸಲು ಸಾಧ್ಯವಾಗದಿದ್ದರೆ, ಅದು ಮುಂದಿನ ಪ್ರತಿರೂಪವನ್ನು ಪ್ರಯತ್ನಿಸುತ್ತದೆ. ವಿನಂತಿ ಕಳುಹಿಸಿದ ನಂತರ ಪ್ರತಿರೂಪ ಸತ್ತರೆ, ಅದು ಹಿಂತಿರುಗಿಸುತ್ತದೆ `502` ಜೊತೆಗೆ `x-upstream-error: after-send`, ಏಕೆಂದರೆ ಟೂಲ್ ಕಮಿಟ್ ಆಗಿದೆಯೇ ಎಂದು ಅದಕ್ಕೆ ತಿಳಿಯಲು ಸಾಧ್ಯವಿಲ್ಲ. |
| `fleet.py` | ಎರಡೂ ಪ್ರತಿರೂಪಗಳು ಮತ್ತು ಲೋಡ್ ಬ್ಯಾಲೆನ್ಸರ್ ಅನ್ನು ತಾತ್ಕಾಲಿಕ ಲೂಪ್‌ಬ್ಯಾಕ್ ಪೋರ್ಟ್‌ಗಳಲ್ಲಿ ಪ್ರಾರಂಭಿಸಿ, `/healthz` ಗೆ ಗಡುವಿನೊಂದಿಗೆ ಕಾಯುತ್ತದೆ, ಮತ್ತು ಪ್ರತಿರೂಪವನ್ನು ಕೊಲ್ಲುತ್ತದೆ ಅಥವಾ ಮರುಪ್ರಾರಂಭಿಸುತ್ತದೆ. |
| `client.py` | ಸನ್ನಿವೇಶವನ್ನು ಚಲಾಯಿಸುತ್ತದೆ, ಪ್ರತಿ ವಿನಂತಿಗೆ ಯಾವ ಪ್ರತಿರೂಪ ಸೇವೆ ನೀಡಿತು ಎಂಬುದನ್ನು ದಾಖಲಿಸುತ್ತದೆ, ಸುರಕ್ಷಿತವಾಗಿ ಮರುಪ್ರಯತ್ನಿಸುತ್ತದೆ ಮತ್ತು ಅಳತೆಗಳನ್ನು ಮುದ್ರಿಸುತ್ತದೆ. |
| `cost_estimate.py` | ಅಳತೆ ಮಾಡಿದ ಎಣಿಕೆಗಳನ್ನು ಲೇಬಲ್ ಮಾಡಲಾದ ವೆಚ್ಚದ ಅಂದಾಜಾಗಿ ಪರಿವರ್ತಿಸುತ್ತದೆ. |
| `test_two_replicas.py` | ಇನ್ವೇರಿಯಂಟ್‌ಗಳನ್ನು ಸಾಬೀತುಪಡಿಸುವ ಏಳು ಪರೀಕ್ಷೆಗಳು. |
| `Dockerfile`, `../infra/` | ಐಚ್ಛಿಕ Azure Container Apps ನಿಯೋಜನೆ. ಕೋರ್ಸ್ ಲೇಖಕರು ಇದನ್ನು ಚಲಾಯಿಸಿಲ್ಲ. |

ಬ್ಯಾಲೆನ್ಸರ್ ಕ್ಲೈಂಟ್-ಸೈಡ್ ರೌಂಡ್-ರಾಬಿನ್ ಆಗಿರದೆ ಪ್ರತ್ಯೇಕ ಪ್ರಕ್ರಿಯೆಯಾಗಿದೆ. ಒಂದು
ಕ್ಲೈಂಟ್-ಸೈಡ್ ಲೂಪ್ ಸ್ವತಃ ಪ್ರತಿರೂಪಗಳನ್ನು ಆಯ್ಕೆ ಮಾಡಬಹುದು, ಆದರೆ ಆಗ ನಿಮ್ಮ ಕ್ಲೈಂಟ್‌ಗೆ
ಪ್ರತಿರೂಪಗಳ ಬಗ್ಗೆ ತಿಳಿಯುತ್ತದೆ; ನಿಜವಾದ ಲೋಡ್ ಬ್ಯಾಲೆನ್ಸರ್ ಮರೆಮಾಡುವುದು ಅದನ್ನೇ. ಪ್ರಾಕ್ಸಿ ಇದ್ದರೆ,
ಕ್ಲೈಂಟ್‌ಗೆ Azure‌ನಲ್ಲಿರುವಂತೆ ಒಂದೇ URL ಕಾಣಿಸುತ್ತದೆ.

## ಚಲಾಯಿಸಿ

ರೆಪೊಸಿಟರಿಯ ಮೂಲ ಡೈರೆಕ್ಟರಿಯಿಂದ:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

macOS ಅಥವಾ Linux‌ನಲ್ಲಿ, ಬಳಸಿ `python3` ಒಂದು ವೇಳೆ `python` ನಿಮ್ಮ ಪಾಥ್‌ನಲ್ಲಿ ಇಲ್ಲದಿದ್ದರೆ.

### ನಿರೀಕ್ಷಿತ ಔಟ್‌ಪುಟ್

ಪ್ರಕ್ರಿಯೆ IDಗಳು, ಪೋರ್ಟ್‌ಗಳು, ಟ್ರೇಸ್ IDಗಳು ಮತ್ತು ಸಮಯಗಳು ಪ್ರತಿ ರನ್‌ನಲ್ಲೂ ಬದಲಾಗುತ್ತವೆ. ಪ್ರತಿರೂಪಗಳ
ಕ್ರಮವು ಇದರಿಂದ ಪ್ರಾರಂಭವಾಗಬಹುದು `B`. ಇದು ದಾಖಲಿಸಿದ ರನ್‌ನಿಂದ ತೆಗೆದದ್ದು:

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

ಪ್ರತಿಯೊಂದು `[A#9:502 -> B#10:200]` ಟ್ರೇಲ್ ಪ್ರತಿರೂಪ, JSON-RPC `id`, ಮತ್ತು
ಪ್ರತಿ ಪ್ರಯತ್ನದ HTTP ಸ್ಥಿತಿಯನ್ನು ಪಟ್ಟಿ ಮಾಡುತ್ತದೆ. ಕೊಲ್ಲಲಾದ ಪ್ರಕ್ರಿಯೆಯ Windows ನಿರ್ಗಮನ ಕೋಡ್
`1`ಆಗಿರುತ್ತದೆ. ನಿರ್ಗಮನ ಕೋಡ್ `70` ಪ್ರತಿರೂಪವನ್ನು ಅದು
ಕಮಿಟ್ ಮಾಡಿದ ನಂತರ ಕ್ರ್ಯಾಶ್ ಮಾಡುವ ಪರೀಕ್ಷಾ ಹುಕ್‌ನಿಂದ ಬರುತ್ತದೆ.

## ಸೆಷನ್ ಅಫಿನಿಟಿ ಏಕೆ ಅಗತ್ಯವಿಲ್ಲ

ವಿಶಿಷ್ಟೀಕರಣವು MCP ಅನ್ನು ಸ್ಟೇಟ್‌ಲೆಸ್ ಪ್ರೋಟೋಕಾಲ್ ಆಗಿ ರೂಪಿಸುತ್ತದೆ. ಇದರಲ್ಲಿ
[ಸ್ಟೇಟ್‌ಲೆಸ್‌ನೆಸ್](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
ಸರ್ವರ್‌ಗಳು **ಮಾಡಬಾರದು** ಕ್ಲೈಂಟ್ ಅದೇ ಸಂಪರ್ಕ ಅಥವಾ
ಪ್ರಕ್ರಿಯೆಯನ್ನು ಮರುಬಳಕೆ ಮಾಡುವಂತೆ ಒತ್ತಾಯಿಸಬಾರದು; ವಿನಂತಿಗಳಾದ್ಯಂತ ಇರುವ ಸ್ಥಿತಿಯನ್ನು **ಕಡ್ಡಾಯವಾಗಿ** ಕ್ಲೈಂಟ್ ಪ್ರತಿ ವಿನಂತಿಯಲ್ಲೂ ಕಳುಹಿಸುವ ಸ್ಪಷ್ಟ
ಗುರುತಿಸುವಿಕೆಯಿಂದ ಉಲ್ಲೇಖಿಸಬೇಕು. ಈ
[Streamable HTTP ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
ಪ್ರೋಟೋಕಾಲ್-ಮಟ್ಟದ ಸೆಷನ್‌ಗಳನ್ನು ತೆಗೆದುಹಾಕಿದೆ, ಆದ್ದರಿಂದ ಮಾರ್ಗನಿರ್ದೇಶನ ಮಾಡಲು `Mcp-Session-Id` ಯಾವುದೂ ಇಲ್ಲ.

ಹೀಗಾಗಿ ನಿಮ್ಮ ಕೋಡ್‌ಗೆ ಎರಡು ಕೆಲಸಗಳಿವೆ:

1. **ಪ್ರಕ್ರಿಯೆಯ ಹೊರಗೆ ಸ್ಥಿತಿಯನ್ನು ಇರಿಸಿ.** ಎರಡೂ ಪ್ರತಿರೂಪಗಳು ಒಂದೇ SQLite ಫೈಲ್ ತೆರೆಯುತ್ತವೆ.
   ಪ್ರತಿ ಟೂಲ್ ಕರೆ ತನ್ನದೇ ಆದ ಚಿಕ್ಕ ಟ್ರಾನ್ಸಾಕ್ಷನ್ ತೆರೆಯುತ್ತದೆ, ಮತ್ತು ಬರಹಗಳು
   `BEGIN IMMEDIATE`ಬಳಸುತ್ತವೆ; ಹೀಗಾಗಿ ಎರಡು ಪ್ರಕ್ರಿಯೆಗಳು ಬರಹದ ಅರ್ಧಭಾಗಗಳನ್ನು ಒಂದರೊಳಗೆ ಇನ್ನೊಂದು ಸೇರಿಸುವುದಿಲ್ಲ.
2. **ಹ್ಯಾಂಡಲ್‌ನ ಪ್ರತಿಯೊಂದು ಬಳಕೆಯನ್ನೂ ದೃಢೀಕರಿಸಿ.** `create_basket` ಒಂದು
   ಊಹಿಸಲಾಗದ `basket_id`ಅನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ, ಮತ್ತು ಸ್ಟೋರ್ ಅದರ ಮಾಲೀಕ ಪ್ರಿನ್ಸಿಪಲ್ ಅನ್ನು ದಾಖಲಿಸುತ್ತದೆ
   . `view_basket` ಮತ್ತು `add_item` ಬಾಸ್ಕೆಟ್ ಅನ್ನು ಹುಡುಕಿ *ಮತ್ತು* ಮಾಲೀಕರನ್ನು. ಬೇರೆ ಯಾರದೋ ಬಾಸ್ಕೆಟ್‌ಗಾಗಿ bob ಗೆ
   ಅದೇ `Basket unavailable` ಉತ್ತರ ಸಿಗುತ್ತದೆ; ಅಸ್ತಿತ್ವದಲ್ಲಿಲ್ಲದ
   ಬಾಸ್ಕೆಟ್‌ಗಾಗಿ ಸಿಗುವ ಉತ್ತರದಂತೆಯೇ. ಹೀಗಾಗಿ ಹ್ಯಾಂಡಲ್ ನಿಜವಾಗಿದೆಯೇ ಎಂಬುದನ್ನು ದೋಷವು ದೃಢಪಡಿಸುವುದಿಲ್ಲ
   .

ಎರಡೂ ಕೆಲಸಗಳು ಕೋಡ್ ಮತ್ತು ಡೇಟಾದಲ್ಲಿರುವುದರಿಂದ, Azure Container Apps‌ನ
[ಸೆಷನ್ ಅಫಿನಿಟಿ](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
ಡೀಫಾಲ್ಟ್‌ನಲ್ಲೇ ಉಳಿಯುತ್ತದೆ, `none`.

## ಪ್ರತಿರೂಪವನ್ನು ಮರುಚಕ್ರಗೊಳಿಸಿ ಸ್ಥಿತಿಯನ್ನು ಉಳಿಸಿಕೊಳ್ಳಿ

`fleet.kill("A")` ಪ್ರತಿರೂಪ A ಯ ಪ್ರಕ್ರಿಯೆಯನ್ನು ಕೊನೆಗೊಳಿಸುತ್ತದೆ. ಬ್ಯಾಲೆನ್ಸರ್‌ನ ಸಂಪರ್ಕ ಪ್ರಯತ್ನ
ವಿಫಲವಾಗುತ್ತದೆ; ಆದ್ದರಿಂದ ಅದು ವಿನಂತಿಯನ್ನು B ಗೆ ಕಳುಹಿಸುತ್ತದೆ, ಮತ್ತು B ಸ್ಟೋರ್‌ನಿಂದ ಬಾಸ್ಕೆಟ್ ಓದುತ್ತದೆ.
`fleet.restart("A")` ಹೊಸ ಪ್ರಕ್ರಿಯೆ ID ಮತ್ತು ಹೊಸ
ಪೋರ್ಟ್‌ನೊಂದಿಗೆ ಹೊಸ ಪ್ರಕ್ರಿಯೆಯನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತದೆ; ಬ್ಯಾಲೆನ್ಸರ್‌ಗೆ ಹೊಸ ವಿಳಾಸವನ್ನು ತಿಳಿಸಲಾಗುತ್ತದೆ. ನಂತರ ಮರುಪ್ರಾರಂಭವಾದ A, ತಾನು ರಚನೆಯಾಗುವುದನ್ನು ಎಂದಿಗೂ ನೋಡದ
ಬಾಸ್ಕೆಟ್‌ಗೆ ಸೇವೆ ನೀಡುತ್ತದೆ. ಇದೇ ಸ್ಕೇಲ್-ಔಟ್ ಗುಣಲಕ್ಷಣ: ಯಾವುದೇ ಪ್ರತಿರೂಪ
ಯಾವುದನ್ನೂ ತನ್ನದಾಗಿ ಹೊಂದಿರುವುದಿಲ್ಲ.

## ನಕಲಿ ಅಡ್ಡಪರಿಣಾಮವಿಲ್ಲದೆ ಮರುಪ್ರಯತ್ನಿಸಿ

ಅಪಾಯಕಾರಿ ವೈಫಲ್ಯವೆಂದರೆ ಪ್ರತಿರೂಪವು ಕಮಿಟ್ ಮಾಡಿದ ಬಳಿಕ ಉತ್ತರಿಸುವ ಮೊದಲೇ ಸಾಯುವುದು.
ಪರೀಕ್ಷಾ ಹುಕ್ ಇದನ್ನೇ `cheese` ಕರೆಗೆ ಮಾಡುತ್ತದೆ:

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

- **ಹೊಸ JSON-RPC `id` ಪ್ರತಿ ಪ್ರಯತ್ನಕ್ಕೂ.** ಇದು `id` ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಅದರ ವಿನಂತಿಯೊಂದಿಗೆ ಮಾತ್ರ ಜೋಡಿಸುತ್ತದೆ
  . ಕಳುಹಿಸುವವರು ಇನ್ನೂ ಕಾಯುತ್ತಿರುವ ಯಾವುದೇ ವಿನಂತಿಯಿಂದ ಅದು ಭಿನ್ನವಾಗಿರಬೇಕು ಎಂದು ವಿಶಿಷ್ಟೀಕರಣ ಹೇಳುತ್ತದೆ; ಆದರೆ ಕೆಲಸ
  ಈಗಾಗಲೇ ನಡೆದಿದೆಯೇ ಎಂಬುದರ ಕುರಿತು ಅದು ಏನನ್ನೂ ಹೇಳುವುದಿಲ್ಲ. SDK ಪ್ರತಿ ಪ್ರಯತ್ನಕ್ಕೂ ಹೊಸ
  ಅನ್ನು ಸೃಷ್ಟಿಸುತ್ತದೆ; ಆದ್ದರಿಂದ `id` ಬಳಸಬೇಡಿ
  ಅನ್ನು `id` ನಕಲುಗಳನ್ನು ಪತ್ತೆಹಚ್ಚಲು.
- **ಒಂದೇ ಉದ್ದೇಶಕ್ಕೆ ಅದೇ ಕಾರ್ಯಾಚರಣೆ ಕೀ.** `add_item` ಮತ್ತು
  `create_basket` ಒಂದು `operation_key`ಅಗತ್ಯವಿದೆ. ಸ್ಟೋರ್ ಪ್ರತಿ ಪ್ರಿನ್ಸಿಪಲ್‌ಗಾಗಿ ಪ್ರತಿ ಕೀಯನ್ನು, ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳ ಫಿಂಗರ್‌ಪ್ರಿಂಟ್ ಮತ್ತು ಫಲಿತಾಂಶದೊಂದಿಗೆ, ದಾಖಲಿಸುತ್ತದೆ
  ಮತ್ತು ಇದನ್ನು ಬದಲಾವಣೆಯೊಂದಿಗೆ ಒಂದೇ ಟ್ರಾನ್ಸಾಕ್ಷನ್‌ನಲ್ಲಿ ಉಳಿಸುತ್ತದೆ. ಅದೇ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳೊಂದಿಗೆ ಪುನರಾವರ್ತಿಸಿದರೆ
  ಉಳಿಸಿದ ಫಲಿತಾಂಶವನ್ನು
  ಜೊತೆಗೆ ಹಿಂತಿರುಗಿಸುತ್ತದೆ `replayed: true`. ಬೇರೆ *ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳೊಂದಿಗೆ ಪುನರಾವರ್ತಿಸಿದರೆ ಅದನ್ನು* ನಿರಾಕರಿಸಲಾಗುತ್ತದೆ
  ಜೊತೆಗೆ `Operation key already used for a different request`.

`client.py` ಮರುಪ್ರಯತ್ನಗಳು ಓದಲು ಮಾತ್ರ ಇರುವ ಟೂಲ್‌ಗಳನ್ನು ಅಥವಾ ಕಾರ್ಯಾಚರಣೆ ಕೀ ಹೊಂದಿರುವ ಕರೆಗಳನ್ನು ಮಾತ್ರ ಮರುಪ್ರಯತ್ನಿಸುತ್ತವೆ.
ಕೀಗಳು ಮತ್ತು ಬಾಸ್ಕೆಟ್‌ಗಳ ಅವಧಿ ಮುಗಿಯುತ್ತದೆ; ಹೀಗಾಗಿ ಸ್ಟೋರ್‌ನ ಗಾತ್ರ ನಿಯಂತ್ರಿತವಾಗಿರುತ್ತದೆ.

## ಪ್ರತಿರೂಪಗಳಾದ್ಯಂತ ಟ್ರೇಸ್‌ಗಳನ್ನು ಪರಸ್ಪರ ಸಂಬಂಧಿಸಿ

ವಿಶಿಷ್ಟೀಕರಣವು ಮೀಸಲಿಟ್ಟಿರುವುದು `traceparent`, `tracestate`, ಮತ್ತು `baggage` ಕೀಗಳನ್ನು
ನಲ್ಲಿ [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
W3C Trace Context ಗಾಗಿ. `client.py` ಇಡೀ ಕಾರ್ಯಾಚರಣೆಗೆ ಒಂದು ಟ್ರೇಸ್ ID ಮತ್ತು ಪ್ರತಿ ಪ್ರಯತ್ನಕ್ಕೂ ಹೊಸ ಸ್ಪ್ಯಾನ್ ID ಕಳುಹಿಸುತ್ತದೆ: `cheese`
ಈ ರೀತಿ

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

ಬ್ಯಾಲೆನ್ಸರ್ ಫಾರ್ವರ್ಡ್ ಮಾಡಿದ ಟ್ರೇಸ್ ID ಅನ್ನು ಲಾಗ್ ಮಾಡುತ್ತದೆ, ಮತ್ತು ಪ್ರತಿ ಪ್ರತಿರೂಪವು JSON ಲಾಗ್
`tool_call` ಸಾಲನ್ನು `trace_id`, `parent_span_id`, `jsonrpc_id`, ಮತ್ತು
`operation_key`ಗಳೊಂದಿಗೆ ಬರೆಯುತ್ತದೆ. ನಿರೀಕ್ಷಿತ ಔಟ್‌ಪುಟ್‌ನಲ್ಲಿ, ಪ್ರತಿರೂಪ A ಕಮಿಟ್ ಆದ
ಪ್ರಯತ್ನವನ್ನು ಲಾಗ್ ಮಾಡಿತು ಮತ್ತು ಪ್ರತಿರೂಪ B ಮರುಚಲಾಯಿಸುವಿಕೆಯನ್ನು ಲಾಗ್ ಮಾಡಿತು; ಎರಡೂ ಒಂದೇ ಟ್ರೇಸ್ ಅಡಿಯಲ್ಲಿ
`ba68082fee58d280957fa593d06a6a0d`. ಆ ID ಹುಡುಕಿದರೆ ಎರಡೂ ಸ್ಪ್ಯಾನ್‌ಗಳು ಸಿಗುತ್ತವೆ.
ತಪ್ಪಾಗಿ ರೂಪುಗೊಂಡ `traceparent` ಅನ್ನು ನಿರ್ಲಕ್ಷಿಸಲಾಗುತ್ತದೆ; ಪ್ರತಿರೂಪ ಹೊಸ ಟ್ರೇಸ್ ಪ್ರಾರಂಭಿಸುತ್ತದೆ.

ಈ ಲ್ಯಾಬ್ OpenTelemetry ಸ್ಪ್ಯಾನ್‌ಗಳನ್ನು ರಫ್ತು ಮಾಡುವ ಬದಲು ಲಾಗ್ ಸಾಲುಗಳನ್ನು ಬರೆಯುತ್ತದೆ; ಆದ್ದರಿಂದ ಅವುಗಳನ್ನು
ಕಲೆಕ್ಟರ್ ಇಲ್ಲದೆಯೇ ಓದಬಹುದು. ಕ್ಷೇತ್ರದ ಹೆಸರುಗಳು ರಫ್ತುದಾರ ಕಳುಹಿಸುವ ಹೆಸರುಗಳಿಗೆ ಹೊಂದಿಕೆಯಾಗುತ್ತವೆ
.

## ಲೇಟೆನ್ಸಿ, ಕರೆಗಳು ಮತ್ತು ಸ್ಟೋರ್ ಕಾರ್ಯಾಚರಣೆಗಳನ್ನು ಅಳೆಯಿರಿ

ಲೇಟೆನ್ಸಿ ಕೋಷ್ಟಕದಲ್ಲಿ ಪ್ರತಿ ಪ್ರತಿರೂಪ *ಪ್ರಕ್ರಿಯೆಗೆ*, ಒಂದು ಸಾಲಿದೆ; ಆದ್ದರಿಂದ ಮರುಪ್ರಾರಂಭಿಸಿದ ಪ್ರತಿರೂಪಕ್ಕೆ
ಹೊಸ ಸಾಲು ಸಿಗುತ್ತದೆ:

- **ಆರಂಭಿಕ ಸಮಯ ms**: ಪ್ರಕ್ರಿಯೆಯನ್ನು ಹುಟ್ಟುಹಾಕುವುದರಿಂದ ಆರೋಗ್ಯಕರ `/healthz`.
- **ಸ್ಥಿತಿಗೆ ಬರುವವರೆಗಿನ ಸಮಯ.**: ಕೋಲ್ಡ್ ms
- **ಆ ಪ್ರಕ್ರಿಯೆ ಸೇವೆ ನೀಡಿದ ಮೊದಲ MCP ವಿನಂತಿ.**: ವಾರ್ಮ್ p50 ms
- **ಉಳಿದವುಗಳ ಮಧ್ಯಕ.** ವಿನಂತಿಗಳು **ಮತ್ತು**: ಸ್ಟೋರ್ ಕಾರ್ಯಾಚರಣೆಗಳು
  ಕ್ಲೈಂಟ್, ಪ್ರತಿ ಪ್ರತಿರೂಪದ `/stats` ರೂಟ್ ಮತ್ತು ಲಾಗ್ ಸಾಲುಗಳಿಂದ ಎಣಿಸಲ್ಪಡುತ್ತವೆ. ಪರೀಕ್ಷೆಗಳು ಈ
  ಮೂರೂ ಹೊಂದಿಕೆಯಾಗುವುದನ್ನು ಪರಿಶೀಲಿಸುತ್ತವೆ.

ಇವು ಒಂದೇ ಯಂತ್ರದಲ್ಲಿನ ಲೂಪ್‌ಬ್ಯಾಕ್ ಅಳತೆಗಳು. ಇಂಟರ್ಪ್ರಿಟರ್ ಪ್ರಾರಂಭದಂತಹ ಸಮಯ ಎಲ್ಲಿ ಕಳೆಯುತ್ತದೆ ಎಂಬುದನ್ನು ತೋರಿಸುತ್ತವೆ,
ಆದರೆ ಇವು ಕ್ಲೌಡ್ ಲೇಟನ್ಸಿಯಲ್ಲ. ಪರೀಕ್ಷೆಗಳು ಸಮಯದ ಮಿತಿಗಳನ್ನು ಅಲ್ಲ, ಇನ್ವೇರಿಯಂಟ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತವೆ: ಎರಡೂ ಪ್ರತಿರೂಪಗಳು ಸೇವೆ ನೀಡಿದವು ಮತ್ತು ಸ್ಥಿತಿ ಉಳಿಯಿತು.
ಮಾಪನ ಮಿತಿಗಳನ್ನು ಅಲ್ಲ: ಎರಡೂ ಪ್ರತಿರೂಪಗಳು ಸೇವೆ ನೀಡಿದವು ಮತ್ತು ಸ್ಥಿತಿ ಉಳಿಯಿತು.

## ನೀವು ಅಳೆದದ್ದರಿಂದ ವೆಚ್ಚವನ್ನು ಅಂದಾಜಿಸಿ

`cost_estimate.py` ಒಂದು **ಅಂದಾಜಾಗಿದೆ**, ಎಂದು ಲೇಬಲ್ ಮಾಡಲಾಗಿದೆ; ಇದು ಎಂಜಿನಿಯರಿಂಗ್ ಅಭ್ಯಾಸ. ಇದು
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

ಕೋರ್ಸ್ ಬೆಲೆಗಳನ್ನು ಒದಗಿಸುವುದಿಲ್ಲ; ಅವು ಬದಲಾಗುತ್ತವೆ ಮತ್ತು ಪ್ರದೇಶ ಹಾಗೂ
ಕರೆನ್ಸಿಯನ್ನು ಅವಲಂಬಿಸಿರುತ್ತವೆ. ನಕಲಿಸಿ `prices.example.json` ಅನ್ನು `prices.json`ಗೆ, ಲಿಂಕ್ ಮಾಡಲಾದ Azure ಬೆಲೆ ಪುಟಗಳಿಂದ ಪ್ರತಿ ಘಟಕದ
ಬೆಲೆಗಳನ್ನು ತುಂಬಿ, ನಂತರ ಚಲಾಯಿಸಿ:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

ಈ ಅಂದಾಜು ಹೊಂದಿಕೆಯಾಗುವ vCPU ಮತ್ತು ಮೆಮೊರಿ ಗಾತ್ರಗಳನ್ನು ಬಳಸುತ್ತದೆ `infra/main.bicep`. ಇದು
ಮಾಸಿಕ ಉಚಿತ ಅನುದಾನವನ್ನು ಕಡಿತಗೊಳಿಸುವುದಿಲ್ಲ; ಆ ಅನುದಾನವನ್ನು ನಿಮ್ಮ ಚಂದಾದಾರಿಕೆಯಲ್ಲಿನ ಪ್ರತಿಯೊಂದು
ಅಪ್ಲಿಕೇಶನ್ ಹಂಚಿಕೊಳ್ಳುತ್ತದೆ. ನಿರಂತರ ಬಳಕೆಯಲ್ಲಿರುವ ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ಸರಳ ರೇಖೀಯ ಸ್ಕೇಲಿಂಗ್ ಕಂಪ್ಯೂಟ್ ವೆಚ್ಚವನ್ನು ಹೆಚ್ಚಾಗಿ ಅಂದಾಜಿಸುತ್ತದೆ; ಮತ್ತು
ಇದು `minReplicas` ನಿಷ್ಕ್ರಿಯ ಪ್ರತಿರೂಪಗಳನ್ನು ಚಾಲ್ತಿಯಲ್ಲಿಡುವಾಗ ಅದನ್ನು ಕಡಿಮೆ ಅಂದಾಜಿಸುತ್ತದೆ. ಆದ್ದರಿಂದ ನಿಯೋಜಿಸಿದರೆ ನೈಜ ಅಂಕಿಗಳೊಂದಿಗೆ ಹೋಲಿಸಿ.
ನಿಯೋಜಿಸಿದರೆ ಅದನ್ನು ನೈಜ ಅಂಕಿಗಳೊಂದಿಗೆ ಹೋಲಿಸಿ.

## ದೀರ್ಘಕಾಲದ ಸ್ಟ್ರೀಮ್‌ಗಳು ಮತ್ತು ಹೋಸ್ಟಿಂಗ್ ಮಿತಿಗಳು

ಚಿಕ್ಕ ಟೂಲ್ ಕರೆಗಳು ಬಹುತೇಕ ಯಾವುದೇ ಹೋಸ್ಟ್‌ನಲ್ಲಿ ಸರಿಹೊಂದುತ್ತವೆ. ಒಂದು `subscriptions/listen` ಸ್ಟ್ರೀಮ್ ಮಾತ್ರ
ಬೇರೆ: ಅದರ ಪ್ರತಿಕ್ರಿಯೆ ತೆರೆದೆಯೇ ಉಳಿಯುವ ಒಂದೇ ವಿನಂತಿ ಅದು.

| ಪ್ರಶ್ನೆ | `subscriptions/listen` (ಪ್ರೋಟೋಕಾಲ್) | Azure Container Apps | Azure Functions, HTTP trigger |
| --- | --- | --- | --- |
| ಒಂದು ವಿನಂತಿ ಎಷ್ಟು ಕಾಲ ಇರಬಹುದು? | ಪ್ರೋಟೋಕಾಲ್‌ನಲ್ಲಿ ಗರಿಷ್ಠ ಮಿತಿ ಇಲ್ಲ. ಕ್ಲೈಂಟ್ ರದ್ದುಮಾಡುವವರೆಗೆ, ಸರ್ವರ್ ಮುಗಿಸುವವರೆಗೆ ಅಥವಾ ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್ ಮುಚ್ಚುವವರೆಗೆ ಸ್ಟ್ರೀಮ್ ತೆರೆದಿರುತ್ತದೆ. | ಇನ್‌ಗ್ರೆಸ್ [ವಿನಂತಿ ಸಮಯ ಮಿತಿ 240 ಸೆಕೆಂಡುಗಳು](https://learn.microsoft.com/azure/container-apps/ingress-overview). ಬಿಲ್ ಆಗುವ ಮೀಸಲಾದ ವರ್ಕ್‌ಲೋಡ್ ಪ್ರೊಫೈಲ್‌ನಲ್ಲಿ ಕಾರ್ಯನಿರ್ವಹಿಸುವ ಪ್ರೀಮಿಯಂ ಇನ್‌ಗ್ರೆಸ್, [4–30 ನಿಮಿಷಗಳ ನಿಷ್ಕ್ರಿಯ ವಿನಂತಿ ಸಮಯ ಮಿತಿಯನ್ನು](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (ಸೇರಿಸುತ್ತದೆ (ಡೀಫಾಲ್ಟ್ 4).). | HTTP-ಟ್ರಿಗರ್ ಮಾಡಿದ ಫಂಕ್ಷನ್ ಪ್ರತಿಕ್ರಿಯಿಸಬೇಕಾದ ಗಡುವು [230 ಸೆಕೆಂಡುಗಳು](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) ಎಲ್ಲಾ ಪ್ಲಾನ್‌ಗಳಲ್ಲಿಯೂ. ಅದರ ನಂತರ ಕರೆ ಮಾಡುವವರಿಗೆ `502` ಸಿಗುತ್ತದೆ; ಆದರೆ ಫಂಕ್ಷನ್ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತಲೇ ಇರುತ್ತದೆ. |
| ಪ್ರತ್ಯೇಕ ಕಾರ್ಯನಿರ್ವಹಣಾ ಮಿತಿ | ಯಾವುದೂ ಇಲ್ಲ. | ಇನ್‌ಗ್ರೆಸ್‌ನ ಆಚೆಗೆ ಪ್ರತಿ ವಿನಂತಿಗೂ ಯಾವುದೂ ಇಲ್ಲ. ಸ್ಕೇಲ್-ಇನ್ ಆಗುವವರೆಗೆ ಪ್ರತಿರೂಪಗಳು ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತವೆ. | ಫಂಕ್ಷನ್ ಸಮಯ ಮಿತಿ: Consumption‌ನಲ್ಲಿ ಡೀಫಾಲ್ಟ್ 5 ನಿಮಿಷ, ಗರಿಷ್ಠ 10. Flex Consumption, Premium ಮತ್ತು Dedicated‌ನಲ್ಲಿ ಡೀಫಾಲ್ಟ್ 30 ನಿಮಿಷ. |
| ಸ್ಟ್ರೀಮ್ ಅನಿರೀಕ್ಷಿತವಾಗಿ ಮುಗಿದರೆ ಏನಾಗುತ್ತದೆ? | ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್ [ಪೂರ್ಣಗೊಳಿಸುವ ಫಲಿತಾಂಶವಿಲ್ಲದೆ ಮುಚ್ಚುತ್ತದೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). ಕ್ಲೈಂಟ್ ಮರುಸಂಪರ್ಕಿಸಬಹುದು, ಮತ್ತೆ `subscriptions/listen` ಕಳುಹಿಸಬೇಕು, ಮತ್ತು ಇತ್ತೀಚಿನ ಸ್ಥಿತಿಯನ್ನು ಪಡೆಯಬೇಕು; ಏಕೆಂದರೆ ತಪ್ಪಿಹೋದ ಅಧಿಸೂಚನೆಗಳನ್ನು ಮರುಚಲಾಯಿಸಲಾಗುವುದಿಲ್ಲ. | ಅದೇ ಪ್ರೋಟೋಕಾಲ್ ನಿಯಮಗಳು ಅನ್ವಯಿಸುತ್ತವೆ. ಸ್ಕೇಲ್-ಇನ್ ಅಥವಾ ಹೊಸ ರಿವಿಷನ್ ಕೂಡ ತೆರೆದ ಸ್ಟ್ರೀಮ್‌ಗಳನ್ನು ಮುಗಿಸಬಹುದು. | ಅದೇ ಪ್ರೋಟೋಕಾಲ್ ನಿಯಮಗಳು; ಆದರೆ ಇದು ಹೆಚ್ಚು ಬಾರಿ ಸಂಭವಿಸುತ್ತದೆ. |
| ಈ ಲ್ಯಾಬ್‌ಗೆ ಹೊಂದುವಿಕೆ | ಬಳಸಿಲ್ಲ. ಈ ಲ್ಯಾಬ್‌ನ ಟೂಲ್‌ಗಳು ಚಿಕ್ಕ ಕರೆಗಳಾಗಿವೆ. | ಚಿಕ್ಕ ಕರೆಗಳಿಗೆ ಉತ್ತಮ ಹೊಂದಿಕೆ. ದೀರ್ಘ ಸ್ಟ್ರೀಮ್‌ಗಳಿಗೆ ಮರುಸಂಪರ್ಕಿಸಿ-ಮತ್ತೆ-ಪಡೆಯುವ ಕ್ಲೈಂಟ್ ಅಗತ್ಯ. | ಚಿಕ್ಕ ಕರೆಗಳು ಸರಿಹೊಂದುತ್ತವೆ. ದೀರ್ಘಕಾಲ ತೆರೆದಿರುವ ಲಿಸನ್ ಸ್ಟ್ರೀಮ್ HTTP ಮಿತಿಗೆ ಹೊಂದುವುದಿಲ್ಲ. |

ಹೋಸ್ಟಿಂಗ್ ಮಿತಿಗಳು ಪ್ಲಾಟ್‌ಫಾರ್ಮ್‌ಗೆ ಸಂಬಂಧಿಸಿದ ಸಂಗತಿಗಳು. ಪದೇಪದೇ ಮರುಸಂಪರ್ಕಿಸುವುದನ್ನು ಒಪ್ಪಿಕೊಳ್ಳಬೇಕೇ ಎಂಬುದು
ಎಂಜಿನಿಯರಿಂಗ್ ಅಭ್ಯಾಸ; ಪ್ರೋಟೋಕಾಲ್ ಅವಶ್ಯಕತೆಯಲ್ಲ. ಈವೆಂಟ್‌ಗಳನ್ನು ಕಳುಹಿಸುತ್ತಲೇ ಇರುವ ಸ್ಟ್ರೀಮ್ ಅನ್ನು 240-ಸೆಕೆಂಡ್
Container Apps ಮಿತಿಯು ಕಡಿತಗೊಳಿಸುತ್ತದೆಯೇ ಎಂಬುದನ್ನು ಇಲ್ಲಿ ಪರಿಶೀಲಿಸಿಲ್ಲ
. ಅದನ್ನು ಅವಲಂಬಿಸುವ ಮೊದಲು ನಿಮ್ಮದೇ ನಿಯೋಜನೆಯಲ್ಲಿ ಪರೀಕ್ಷಿಸಿ.

## ಐಚ್ಛಿಕ: ಕಡಿಮೆ ವೆಚ್ಚದಲ್ಲಿ Azure Container Apps‌ಗೆ ನಿಯೋಜಿಸಿ

> [!IMPORTANT]
> **ಪರಿಶೀಲಿಸದ ನಿಯೋಜನೆ.** ಕೋರ್ಸ್ ಲೇಖಕರು Bicep CLI 0.49.2 ಬಳಸಿ
> `infra/main.bicep` ಅನ್ನು ಕಂಪೈಲ್ ಮಾಡಿ ಲಿಂಟ್ ಮಾಡಿದ್ದಾರೆ; ಆದರೆ ಇಮೇಜ್ ಅನ್ನು ನಿರ್ಮಿಸಿಲ್ಲ ಅಥವಾ
> ಅದನ್ನು ನಿಯೋಜಿಸಿ. ಈ ಹಂತಗಳು ಶುಲ್ಕ ವಿಧಿಸಬಹುದಾದ ಸಂಪನ್ಮೂಲಗಳನ್ನು ರಚಿಸುತ್ತವೆ: Basic
> ಕಂಟೈನರ್ ರಿಜಿಸ್ಟ್ರಿ, ಸ್ಟೋರೇಜ್ ಅಕೌಂಟ್, Log Analytics ವರ್ಕ್‌ಸ್ಪೇಸ್ ಮತ್ತು ಒಂದು
> ಕಂಟೈನರ್ ಆಪ್. ಬಜೆಟ್ ಎಚ್ಚರಿಕೆಗಳನ್ನು ಕಳುಹಿಸುತ್ತದೆ, ಆದರೆ ಖರ್ಚನ್ನು ನಿಲ್ಲಿಸುವುದಿಲ್ಲ; ವೆಚ್ಚದ
> ಡೇಟಾ ಬರಲು 8–24 ಗಂಟೆಗಳ ವಿಳಂಬವಾಗಬಹುದು. ಮುಗಿಸಿದ ನಂತರ ಎಲ್ಲವನ್ನೂ ಅಳಿಸಿಹಾಕಿ.

`infra/main.bicep` ನಿಯೋಜನೆಯ ಗಾತ್ರವನ್ನು ಚಿಕ್ಕದಾಗಿರಿಸುತ್ತದೆ:

- `minReplicas: 0` ಪೂರ್ವನಿಯೋಜಿತವಾಗಿ, ಆದ್ದರಿಂದ ಆಪ್ [ಶೂನ್ಯಕ್ಕೆ ಇಳಿಯುತ್ತದೆ](https://learn.microsoft.com/azure/container-apps/scale-app)
  ಮತ್ತು ನಿಷ್ಕ್ರಿಯವಾಗಿರುವಾಗ ಬಳಕೆಯ ಶುಲ್ಕವಿರುವುದಿಲ್ಲ.
- `maxReplicas: 2`, ಟೆಂಪ್ಲೇಟ್ ಅನುಮತಿಸುವ ಗರಿಷ್ಠ ಮಿತಿ.
- ಸೆಷನ್ ಅಫಿನಿಟಿ `none`, ಒಂದೇ ರಿವಿಷನ್ ಮೋಡ್, ಮತ್ತು ಪ್ರತಿ
  ರಿಪ್ಲಿಕಾಗೆ 0.25 vCPU ಮತ್ತು 0.5 GiB.
- Log Analytics ದೈನಂದಿನ ಇನ್‌ಜೆಶನ್ ಮಿತಿ ಮತ್ತು 30 ದಿನಗಳ ಸಂಗ್ರಹ ಅವಧಿ.
- ನಿಜವಾದ ವೆಚ್ಚದ 50% ಮತ್ತು 90% ಮಟ್ಟಗಳಲ್ಲಿ, ಹಾಗೆಯೇ ಮುನ್ಸೂಚಿತ ವೆಚ್ಚದ 100% ಮಟ್ಟದಲ್ಲಿ
  ಎಚ್ಚರಿಕೆಗಳನ್ನು ನೀಡುವ ಮಾಸಿಕ ಬಜೆಟ್.
- ಮ್ಯಾನೇಜ್ಡ್ ಐಡೆಂಟಿಟಿ ಬಳಸಿ ಪಡೆದ ಇಮೇಜ್, ಮತ್ತು ಸೀಕ್ರೆಟ್ ಆಗಿ ಒದಗಿಸಲಾದ ಯಾದೃಚ್ಛಿಕ ಬೇಯರರ್ ಟೋಕನ್‌ಗಳು. ಸರ್ವರ್ ಲೂಪ್‌ಬ್ಯಾಕ್ ವಿಳಾಸವಲ್ಲದ ಸ್ಥಳದಲ್ಲಿ
  ಸಾರ್ವಜನಿಕ ಫಿಕ್ಸ್ಚರ್ ಟೋಕನ್‌ಗಳೊಂದಿಗೆ ಪ್ರಾರಂಭವಾಗಲು ನಿರಾಕರಿಸುತ್ತದೆ.
  ಸಾರ್ವಜನಿಕ ಫಿಕ್ಸ್ಚರ್ ಟೋಕನ್‌ಗಳು.

> [!WARNING]
> ಟೆಂಪ್ಲೇಟ್ SQLite ಫೈಲ್ ಅನ್ನು Azure Files ಶೇರ್‌ನಿಂದ ಮೌಂಟ್ ಮಾಡುತ್ತದೆ. ಇದರಿಂದ
> ಈ ಅಭ್ಯಾಸದಲ್ಲಿ ಬದಲಾಗುವ ಅಂಶ ಒಂದೇ ಆಗಿರುತ್ತದೆ; ಆದರೆ ನೆಟ್‌ವರ್ಕ್ ಫೈಲ್ ಸಿಸ್ಟಮ್‌ನಲ್ಲಿ SQLite ಅನ್ನು ಬಳಸುವುದು
> ಕಡಿಮೆ ಸಮಕಾಲೀನ ಬಳಕೆಗೆ ಮಾತ್ರ ಸುರಕ್ಷಿತ ಎಂದು
> [SQLite ಸ್ವತಃ ನೀಡುವ ಮಾರ್ಗದರ್ಶನ](https://www.sqlite.org/useovernet.html)ಸೂಚಿಸುತ್ತದೆ. ನೈಜ
> ಟ್ರಾಫಿಕ್‌ಗಾಗಿ, ಅದೇ ಸ್ಟೋರ್ ಒಪ್ಪಂದವನ್ನು ಮ್ಯಾನೇಜ್ಡ್ ಡೇಟಾಬೇಸ್‌ನಲ್ಲಿ ಇರಿಸಿ.

PowerShell 7 ಮತ್ತು Azure CLI ಬಳಸಿ ನಿಯೋಜಿಸಿ. `az acr build` ಇಮೇಜ್ ಅನ್ನು ಇಲ್ಲಿ ನಿರ್ಮಿಸುತ್ತದೆ
Azureನಲ್ಲಿ, ಆದ್ದರಿಂದ Docker ಅಗತ್ಯವಿಲ್ಲ:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

ಸ್ಕ್ರಿಪ್ಟ್ MCP URL ಅನ್ನು ಮುದ್ರಿಸುತ್ತದೆ ಮತ್ತು ನಿಮ್ಮ PowerShell ಸೆಷನ್‌ನಲ್ಲಿ `TWO_REPLICAS_TOKEN` ಮತ್ತು
`TWO_REPLICAS_BOB_TOKEN` ಅವುಗಳನ್ನು ಮುದ್ರಿಸದೆ ಹೊಂದಿಸುತ್ತದೆ.

ಎರಡು ಸಕ್ರಿಯ ರಿಪ್ಲಿಕಾಗಳನ್ನು ಅಳೆಯಲು, ಅಳೆಯುವ ಅವಧಿಯಲ್ಲಿ ಮಾತ್ರ ಕನಿಷ್ಠ ಸಂಖ್ಯೆಯನ್ನು ಹೆಚ್ಚಿಸಿ:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

ಕೋಲ್ಡ್ ಸ್ಟಾರ್ಟ್ ಅಳೆಯಲು, ಆಪ್ ಶೂನ್ಯಕ್ಕೆ ಇಳಿಯುವವರೆಗೆ ಕಾಯಿರಿ. ಸ್ಕೇಲ್-ಇನ್
ಕೂಲ್‌ಡೌನ್ ನಂತರ ಸಂಭವಿಸುತ್ತದೆ, ಆದ್ದರಿಂದ ಇದನ್ನು ಬಳಸಿ ಪರಿಶೀಲಿಸಿ
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
ನಂತರ ಕ್ಲೈಂಟ್ ಅನ್ನು ಮತ್ತೆ ಚಲಾಯಿಸಿ. ಅದರ ಮೊದಲ ವಿನಂತಿಯಲ್ಲಿ ರಿಪ್ಲಿಕಾ ಪ್ರಾರಂಭವಾಗುವ ಸಮಯವೂ ಸೇರಿರುತ್ತದೆ.

ರಿಪ್ಲಿಕಾ ಹೆಸರುಗಳು ಈ `CONTAINER_APP_REPLICA_NAME` ಎನ್ವಿರಾನ್‌ಮೆಂಟ್ ವೇರಿಯೇಬಲ್‌ನಿಂದ ಬರುತ್ತವೆ.
ಸ್ಟೋರ್ ಕಾರ್ಯಾಚರಣೆಗಳು ಮತ್ತು ಟ್ರೇಸ್ ಪರಸ್ಪರ ಸಂಬಂಧವು
[Log Analytics‌ನಲ್ಲಿರುವ ಕನ್ಸೋಲ್ ಲಾಗ್‌ಗಳಿಂದ ಬರುತ್ತವೆ](https://learn.microsoft.com/azure/container-apps/log-monitoring):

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

Azure ಪೋರ್ಟಲ್‌ನಲ್ಲಿ ನೈಜ ವೆಚ್ಚವನ್ನು ಅಳೆಯಿರಿ: ತೆರೆಯಿರಿ **ವೆಚ್ಚ ನಿರ್ವಹಣೆ** > **ವೆಚ್ಚ
ವಿಶ್ಲೇಷಣೆ**, ಸ್ಕೋಪ್ ಅನ್ನು ನಿಮ್ಮ ಸಂಪನ್ಮೂಲ ಗುಂಪಿಗೆ ಹೊಂದಿಸಿ, ಇದನ್ನು ಆಧರಿಸಿ ಗುಂಪುಮಾಡಿ **ಮೀಟರ್**, ಮತ್ತು
ದೈನಂದಿನ ಗ್ರ್ಯಾನ್ಯುಲಾರಿಟಿಯನ್ನು ಬಳಸಿ. ಇದನ್ನು ನಿಮ್ಮ `cost_estimate.py` ಔಟ್‌ಪುಟ್‌ನೊಂದಿಗೆ ಹೋಲಿಸಿ ಮತ್ತು
ನಿಮ್ಮ ಊಹೆಗಳನ್ನು ಹೊಂದಿಸಿ. ಡೇಟಾ ಬರಲು ಒಂದು ದಿನ ಕಾಯಿರಿ.

ಎಲ್ಲವನ್ನೂ ಅಳಿಸಿಹಾಕಿ:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

ಎರಡನೇ ಆಜ್ಞೆಯು `false` ಅಳಿಸುವಿಕೆ ಮುಗಿದಾಗ ಮುದ್ರಿಸುತ್ತದೆ.

## ಪರಿಶೀಲಿಸಿ

ಇಲ್ಲಿಂದ ಪರೀಕ್ಷೆಗಳನ್ನು ಚಲಾಯಿಸಿ `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

ನಿರೀಕ್ಷಿತ ಫಲಿತಾಂಶ: `7 passed`. ಪ್ರತಿಯೊಂದು ಪರೀಕ್ಷೆಯೂ ತನ್ನದೇ ಆದ ರಿಪ್ಲಿಕಾಗಳ ಜೋಡಿಯನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತದೆ, ಆದ್ದರಿಂದ
ಪರೀಕ್ಷಾ ಸೂಟ್‌ಗೆ ಒಂದು ಅಥವಾ ಎರಡು ನಿಮಿಷ ಬೇಕಾಗುತ್ತದೆ. ಲೇಟೆನ್ಸಿ ಪಟ್ಟಿಯನ್ನು ನೋಡಲು `-s` ಸೇರಿಸಿ.

| ಮಾನದಂಡ | ಪರೀಕ್ಷೆ |
| --- | --- |
| ಕರೆಗಳು ಎರಡು ಪ್ರಕ್ರಿಯೆಗಳ ನಡುವೆ ಪರ್ಯಾಯವಾಗಿ ನಡೆಯುತ್ತವೆ; ಒಂದು ರಿಪ್ಲಿಕಾದ ಹ್ಯಾಂಡಲ್ ಮತ್ತೊಂದರಲ್ಲಿ ಸೆಷನ್ ಹೆಡರ್ ಇಲ್ಲದೆಯೇ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ | `test_calls_alternate_and_handle_works_on_both_replicas` |
| ಮತ್ತೊಂದು ಪ್ರಿನ್ಸಿಪಲ್‌ಗೆ ಎರಡೂ ರಿಪ್ಲಿಕಾಗಳಲ್ಲಿ ಪ್ರವೇಶ ನಿರಾಕರಿಸಲಾಗುತ್ತದೆ; ಟೋಕನ್ ಇಲ್ಲದ ವಿನಂತಿಗೂ `401` | `test_other_principal_is_denied_on_either_replica` |
| ಹ್ಯಾಂಡಲ್ ರಚಿಸಿದ ರಿಪ್ಲಿಕಾವನ್ನು ನಿಲ್ಲಿಸಿ, ಇನ್ನೊಂದರಲ್ಲಿ ಕೆಲಸ ಮುಂದುವರಿಸಿ, ಅದನ್ನು ಮರುಪ್ರಾರಂಭಿಸಿ, ಮತ್ತು ಎರಡರಲ್ಲೂ ಅದೇ ಸ್ಥಿತಿಯನ್ನು ಓದಿ; bobಗೆ ಇನ್ನೂ ಪ್ರವೇಶ ನಿರಾಕರಿಸಲಾಗುತ್ತದೆ | `test_recycling_a_replica_preserves_authorized_state` |
| ಕಮಿಟ್ ಆದ ನಂತರದ ಕ್ರ್ಯಾಶ್ ಅನ್ನು ಹೊಸ JSON-RPC ಬಳಸಿ ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಲಾಗುತ್ತದೆ `id` ಮತ್ತು ಅದೇ ಕಾರ್ಯಾಚರಣೆ ಕೀಯನ್ನು ಬಳಸಲಾಗುತ್ತದೆ; ನಕಲಿ ಐಟಂ ಸೃಷ್ಟಿಯಾಗುವುದಿಲ್ಲ. ಬೇರೆ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳಿಗೆ ಅದೇ ಕೀ ಬಳಸಿದರೆ ನಿರಾಕರಿಸಲಾಗುತ್ತದೆ | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| ಒಂದು ಟ್ರೇಸ್ ID ಬಾಲನ್ಸರ್ ಮತ್ತು ಎರಡೂ ರಿಪ್ಲಿಕಾಗಳನ್ನು ಜೋಡಿಸುತ್ತದೆ; ತಪ್ಪಾಗಿ ರೂಪಿಸಲಾದ `traceparent` ಹೊಸ ಟ್ರೇಸ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತದೆ | `test_traceparent_correlates_spans_across_replicas` |
| ಕೋಲ್ಡ್ ಮತ್ತು ವಾರ್ಮ್ ಲೇಟೆನ್ಸಿ, ಪ್ರತಿ ರಿಪ್ಲಿಕಾದ ವಿನಂತಿಗಳು ಮತ್ತು ಸ್ಟೋರ್ ಕಾರ್ಯಾಚರಣೆಗಳನ್ನು ಅಳೆಯಲಾಗುತ್ತದೆ, ಮೂರು ರೀತಿಯಲ್ಲಿ ಎಣಿಸಲಾಗುತ್ತದೆ ಮತ್ತು ಲೇಬಲ್ ಮಾಡಲಾದ ಅಂದಾಜಿಗೆ ಸೇರಿಸಲಾಗುತ್ತದೆ | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| ಲೂಪ್‌ಬ್ಯಾಕ್ ವಿಳಾಸವಲ್ಲದ ಸ್ಥಳಕ್ಕೆ ಬದ್ಧವಾದ ರಿಪ್ಲಿಕಾ ಸಾರ್ವಜನಿಕ ಫಿಕ್ಸ್ಚರ್ ಟೋಕನ್‌ಗಳನ್ನು ನಿರಾಕರಿಸುತ್ತದೆ | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

ನಿಮ್ಮನ್ನು ನೀವೇ ಪರೀಕ್ಷಿಸಿಕೊಳ್ಳಿ:

- ಸಂಪರ್ಕ ದೋಷವಾದಾಗ ಬಾಲನ್ಸರ್ ಫೇಲ್‌ಓವರ್ ಮಾಡಬಹುದು, ಆದರೆ ವಿನಂತಿಯನ್ನು
  ಕಳುಹಿಸಿದ ನಂತರ ಏಕೆ ಸಾಧ್ಯವಿಲ್ಲ?
- ಮರುಪ್ರಯತ್ನದಲ್ಲಿ ಕಾರ್ಯಾಚರಣೆ ಕೀಯನ್ನು ಮರುಬಳಕೆ ಮಾಡಿ, ಆದರೆ
  ಐಟಂ ಬದಲಿಸಿದರೆ ಏನು ತಪ್ಪಾಗುತ್ತದೆ?
- ಪಟ್ಟಿಯಲ್ಲಿನ ಯಾವ ಸಂಖ್ಯೆಗಳು Azureನಲ್ಲಿ ಬದಲಾಗುತ್ತವೆ, ಮತ್ತು ಯಾವವು
  ಅದೇ ಆಗಿರುತ್ತವೆ?

## ಮೂಲದ ವಿವರಗಳು

ವಿವರಣೆ (2026-07-28):

- [ಸ್ಥಿತಿರಹಿತತೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  ಮತ್ತು [`_meta` ಟ್ರೇಸ್ ಸಂದರ್ಭ](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [ಸ್ಟ್ರೀಮಬಲ್ HTTP ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [ಚಂದಾದಾರಿಕೆಗಳು ಮತ್ತು ರದ್ದತಿ](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python SDK `mcp==2.3.0`
([ಬಿಡುಗಡೆ](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, ಮತ್ತು `streamable_http_app()` ಇದರೊಂದಿಗೆ
  `stateless_http=True` ಮತ್ತು `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` ಕ್ಲೈಂಟ್‌ನ `_meta`ಸೇರಿದಂತೆ
  `traceparent`: `src/mcp/server/mcpserver/context.py` ಮತ್ತು
  `src/mcp/server/context.py`.
- ಹೊಸ JSON-RPC `id` ಪ್ರತಿ ವಿನಂತಿಗೆ: `src/mcp/shared/jsonrpc_dispatcher.py`.
- ಒಂದು `502` ಬಾಲನ್ಸರ್‌ನಿಂದ ಹೊರಹೊಮ್ಮಿ `MCPError` ಕೋಡ್‌ನೊಂದಿಗೆ `-32603`:
  `src/mcp/client/streamable_http.py`.

Microsoft Learn‌ನಲ್ಲಿರುವ Azure ಕುರಿತು:

- [ಇನ್‌ಗ್ರೆಸ್ ಅವಲೋಕನ](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [ಸೆಷನ್ ಅಫಿನಿಟಿ](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  ಮತ್ತು [ಎನ್ವಿರಾನ್‌ಮೆಂಟ್ ಇನ್‌ಗ್ರೆಸ್ ಸೆಟ್ಟಿಂಗ್‌ಗಳು](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [ಸ್ಕೇಲಿಂಗ್ ನಿಯಮಗಳು ಮತ್ತು ರಿಪ್ಲಿಕಾ ಮಿತಿಗಳು](https://learn.microsoft.com/azure/container-apps/scale-app),
  [ಹೆಲ್ತ್ ಪ್ರೋಬ್‌ಗಳು](https://learn.microsoft.com/azure/container-apps/health-probes),
  ಮತ್ತು [Azure Files ಸ್ಟೋರೇಜ್ ಮೌಂಟ್‌ಗಳು](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [ಬಿಲ್ಲಿಂಗ್ ಮತ್ತು ಉಚಿತ ಕ್ರೆಡಿಟ್](https://learn.microsoft.com/azure/container-apps/billing)
  ಮತ್ತು [ಅಂತರ್ನಿರ್ಮಿತ ಎನ್ವಿರಾನ್‌ಮೆಂಟ್ ವೇರಿಯೇಬಲ್‌ಗಳು](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Azure Functions ಸಮಯ ಮಿತಿಗಳು](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  ಮತ್ತು [HTTP ಟ್ರಿಗರ್ ಮಿತಿಗಳು](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [ಬಜೆಟ್‌ಗಳನ್ನು ರಚಿಸಿ](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  ಮತ್ತು [Log Analytics ದೈನಂದಿನ ಮಿತಿ](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- ಬೆಲೆಗಳು: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), ಮತ್ತು
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

ಕೋರ್ಸ್‌ನ ಲೇಖಕರು ಇದನ್ನು ಕಂಪೈಲ್ ಮಾಡಿ ಲಿಂಟ್ ಮಾಡಿದ್ದಾರೆ `infra/main.bicep` (Bicep CLI 0.49.2 ಬಳಸಿ,
ಯಾವುದೇ ಎಚ್ಚರಿಕೆಗಳಿಲ್ಲ) ಮತ್ತು ಪಾರ್ಸ್ ಮಾಡಿದ್ದಾರೆ `infra/deploy.ps1` ಯಾವುದೇ ದೋಷಗಳಿಲ್ಲದೆ. ಪರಿಶೀಲಿಸದಿರುವವು: ಟೆಂಪ್ಲೇಟ್‌ನ
ನಿಯೋಜನೆ, ಇಮೇಜ್ ನಿರ್ಮಾಣ, ನಿಯೋಜನೆ ಸ್ಕ್ರಿಪ್ಟ್‌ನ ಕಾರ್ಯಾಚರಣೆ,
Azure Files‌ನಲ್ಲಿನ SQLite ಲಾಕಿಂಗ್, ಬಜೆಟ್ ಅಳಿಸುವಿಕೆ, KQL ಪ್ರಶ್ನೆಗಳು, ನೈಜ ವೆಚ್ಚ,
ಮತ್ತು Container Apps ಅಥವಾ Functions ದೀರ್ಘವಾದ `subscriptions/listen`
ಸ್ಟ್ರೀಮ್ ಅನ್ನು ಹೇಗೆ ನಿರ್ವಹಿಸುತ್ತವೆ ಎಂಬುದು.

## ಮುಂದೇನು

ಹಿಂತಿರುಗಿ [ಲ್ಯಾಬ್ 10, ನಿಯೋಜನಾ ತಂತ್ರಗಳು](../README.md), ಅಥವಾ ಓದಿ
[ಸ್ಥಿತಿರಹಿತ MCP ಅಪ್ಲಿಕೇಶನ್ ಅನ್ನು ಸ್ಕೇಲ್ ಮಾಡಿ](../../../05-AdvancedTopics/mcp-scaling/README.md)
ಉತ್ಪಾದನಾ ಮಾದರಿಗಳಿಗಾಗಿ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->