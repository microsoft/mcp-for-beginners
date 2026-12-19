# ਦੋ ਅਸਲ ਰੈਪਲਿਕਾਵਾਂ ਉੱਤੇ ਇੱਕੋ ਕਾਲ ਚਲਾਓ

> ਇਹ ਪਾਠ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ਇਹ ਵਿਕਲਪੀ ਪਾਠ ਅੱਗੇ ਵਧਾਉਂਦਾ ਹੈ [ਲੈਬ 10, ਡਿਪਲੌਇਮੈਂਟ ਰਣਨੀਤੀਆਂ](../README.md)। ਤੁਸੀਂ ਸ਼ੁਰੂ ਕਰਦੇ ਹੋ
ਦੋ MCP ਸਰਵਰਾਂ ਨੂੰ ਵੱਖ-ਵੱਖ ਓਪਰੇਟਿੰਗ-ਸਿਸਟਮ ਪ੍ਰਕਿਰਿਆਵਾਂ ਵਜੋਂ, ਉਹਨਾਂ ਦੇ ਸਾਹਮਣੇ ਰਾਊਂਡ-ਰੌਬਿਨ ਪ੍ਰੌਕਸੀ ਰੱਖਦੇ ਹੋ
ਅਤੇ ਉਹਨਾਂ ਨੂੰ ਇੱਕ ਸਾਂਝਾ ਸਟੋਰ ਦਿੰਦੇ ਹੋ। ਫਿਰ ਤੁਸੀਂ ਜਾਣ-ਬੁੱਝ ਕੇ ਉਹਨਾਂ ਵਿੱਚੋਂ ਇੱਕ ਨੂੰ ਬੰਦ ਕਰਦੇ ਹੋ
ਅਤੇ ਜਾਂਚਦੇ ਹੋ ਕਿ ਤੁਹਾਡੇ ਕਾਲਰ ਨੂੰ ਇਸਦਾ ਪਤਾ ਨਹੀਂ ਲੱਗਦਾ।

ਇਸਨੂੰ ਦੋ ਸੇਵਾਦਾਰਾਂ ਅਤੇ ਇੱਕ ਰੈਕ ਵਾਲੇ ਕੱਪੜੇ ਜਮ੍ਹਾਂ ਕਰਵਾਉਣ ਦੇ ਕਾਊਂਟਰ ਵਾਂਗ ਸਮਝੋ। ਤੁਹਾਡਾ ਟਿਕਟ ਨੰਬਰ
ਰੈਕ ਉੱਤੇ ਹੁੰਦਾ ਹੈ, ਕਿਸੇ ਸੇਵਾਦਾਰ ਦੀ ਯਾਦ ਵਿੱਚ ਨਹੀਂ, ਇਸ ਲਈ ਕੋਈ ਵੀ ਸੇਵਾਦਾਰ ਤੁਹਾਡਾ
ਕੋਟ ਲਿਆ ਸਕਦਾ ਹੈ। ਸੇਵਾਦਾਰ ਫਿਰ ਵੀ ਜਾਂਚਦਾ ਹੈ ਕਿ ਟਿਕਟ ਤੁਹਾਡੀ ਹੈ। ਜੇ ਇੱਕ ਸੇਵਾਦਾਰ
ਵਿਰਾਮ ਲਈ ਚਲਾ ਜਾਂਦਾ ਹੈ, ਤਾਂ ਦੂਜਾ ਉਸੇ ਰੈਕ ਤੋਂ ਕੰਮ ਕਰਦਾ ਰਹਿੰਦਾ ਹੈ।

ਸਥਾਨਕ ਹਿੱਸੇ ਲਈ 45–60 ਮਿੰਟ ਰੱਖੋ। Azure ਵਾਲਾ ਹਿੱਸਾ ਵਿਕਲਪੀ ਹੈ।

## ਤੁਸੀਂ ਕੀ ਸਿੱਖੋਗੇ

- 2026-07-28 ਸਰਵਰ ਨੂੰ ਸੈਸ਼ਨ ਐਫਿਨਿਟੀ ਦੀ ਲੋੜ ਕਿਉਂ ਨਹੀਂ ਹੁੰਦੀ, ਅਤੇ ਇਸਦੀ ਥਾਂ ਕੀ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ।
- ਸਰਵਰ ਵੱਲੋਂ ਜਾਰੀ ਕੀਤਾ ਹੈਂਡਲ ਬਣਾਉਣ ਵਾਲੇ ਕਾਲਰ ਨਾਲ ਕਿਵੇਂ ਜੁੜਿਆ ਰਹਿੰਦਾ ਹੈ,
  ਹਰ ਰੈਪਲਿਕਾ ਉੱਤੇ।
- ਕਿਸੇ ਰੈਪਲਿਕਾ ਦੇ ਕਮਿਟ ਕਰਨ ਤੋਂ ਬਾਅਦ ਮਰ ਜਾਣ ਉੱਤੇ ਸੁਰੱਖਿਅਤ ਢੰਗ ਨਾਲ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕਿਵੇਂ ਕਰਨੀ ਹੈ: ਇੱਕ ਨਵਾਂ JSON-RPC
  `id`، ਉਹੀ ਐਪਲੀਕੇਸ਼ਨ ਓਪਰੇਸ਼ਨ ਕੁੰਜੀ, ਅਤੇ ਕੋਈ ਦੁਹਰਾਇਆ ਸਾਈਡ ਇਫੈਕਟ ਨਹੀਂ।
- W3C `traceparent` ਵਿੱਚ `_meta` ਤੁਹਾਨੂੰ ਵੱਖ-ਵੱਖ
  ਰੈਪਲਿਕਾਵਾਂ ਦੇ ਸਪੈਨ ਜੋੜਨ ਦਿੰਦਾ ਹੈ।
- ਠੰਢੀ ਅਤੇ ਗਰਮ ਲੈਟੈਂਸੀ, ਪ੍ਰਤੀ ਰੈਪਲਿਕਾ ਕਾਲਾਂ, ਅਤੇ ਸਟੋਰ ਦੇ
  ਓਪਰੇਸ਼ਨਾਂ ਨੂੰ ਕਿਵੇਂ ਮਾਪਣਾ ਹੈ, ਫਿਰ ਗਿਣਤੀਆਂ ਤੋਂ ਲਾਗਤ ਦਾ *ਅੰਦਾਜ਼ਾ*.
- ਲੰਮੀ `subscriptions/listen` ਸਟ੍ਰੀਮ ਅਤੇ ਸਰਵਰਲੈੱਸ ਸਮਾਂ ਸੀਮਾਵਾਂ ਵੱਖ
  ਦਿਸ਼ਾਵਾਂ ਵੱਲ ਕਿਉਂ ਖਿੱਚਦੀਆਂ ਹਨ।

## ਪੂਰਵ-ਲੋੜਾਂ

- ਪੂਰਾ ਕਰੋ [ਸਟੇਟਲੈੱਸ ਬੇਨਤੀਆਂ ਅਤੇ ਸਪਸ਼ਟ ਹੈਂਡਲ](../../../03-GettingStarted/17-stateless-core/README.md).
  ਇਸ ਲੈਬ ਵਿੱਚ ਇਸ ਦੀਆਂ ਇਨ-ਪ੍ਰੋਸੈੱਸ ਰੈਪਲਿਕਾਵਾਂ ਨੂੰ ਅਸਲ ਪ੍ਰਕਿਰਿਆਵਾਂ ਵਿੱਚ ਲਿਆਂਦਾ ਜਾਂਦਾ ਹੈ।
- ਪੜ੍ਹੋ [ਸਬਸਕ੍ਰਿਪਸ਼ਨਾਂ ਅਤੇ ਤਬਦੀਲੀ ਇਵੈਂਟਾਂ ਬਾਰੇ](../../../03-GettingStarted/19-subscriptions/README.md)
  ਇਸ ਲੈਬ ਵਿੱਚ ਬਾਅਦ ਵਾਲੀ ਤੁਲਨਾ ਸਾਰਣੀ ਲਈ।
- CPython 3.13.17 (ਕੋਰਸ ਦਾ ਟੀਚਾ ਸੰਸਕਰਣ) ਅਤੇ `mcp==2.3.0`. ਦਰਜ ਕੀਤੇ ਰਨ
  Windows ਉੱਤੇ CPython 3.13.14 ਵਰਤ ਕੇ ਕੀਤੇ ਗਏ ਸਨ।
- ਸਥਾਨਕ ਹਿੱਸੇ ਲਈ Docker, ਕਲਾਊਡ ਖਾਤੇ, ਮਾਡਲ API ਜਾਂ ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਦੀ ਲੋੜ ਨਹੀਂ।

## ਫਿਕਸਚਰ ਆਪਸ ਵਿੱਚ ਕਿਵੇਂ ਜੁੜਦਾ ਹੈ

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

| ਫ਼ਾਈਲ | ਭੂਮਿਕਾ |
| --- | --- |
| `server.py` | ਇੱਕ ਰੈਪਲਿਕਾ। JSON ਜਵਾਬਾਂ ਵਾਲਾ ਸਟੇਟਲੈੱਸ Streamable HTTP `MCPServer` ਦੇ ਨਾਲ। ਟੂਲ `create_basket`, `add_item`، ਅਤੇ `view_basket`۔ ਬੇਅਰਰ ਟੋਕਨ ਨੂੰ ਪ੍ਰਿੰਸੀਪਲ ਨਾਲ ਜੋੜਦਾ ਹੈ, ਜੋੜਦਾ ਹੈ `x-replica` ਅਤੇ `x-replica-pid` ਜਵਾਬੀ ਹੈਡਰ, ਅਤੇ ਇਹ ਉਪਲਬਧ ਕਰਾਉਂਦਾ ਹੈ `/healthz`. |
| `balancer.py` | ਇੱਕ ਛੋਟੀ ਰਾਊਂਡ-ਰੌਬਿਨ ਰਿਵਰਸ ਪ੍ਰੌਕਸੀ। ਇਹ ਕਾਲਰ ਨੂੰ ਕਦੇ ਵੀ ਕਿਸੇ ਇੱਕ ਰੈਪਲਿਕਾ ਨਾਲ ਬੰਨ੍ਹ ਕੇ ਨਹੀਂ ਰੱਖਦੀ। ਜੇ ਇਹ ਕਨੈਕਟ ਨਹੀਂ ਕਰ ਸਕਦੀ, ਤਾਂ ਅਗਲੀ ਰੈਪਲਿਕਾ ਅਜ਼ਮਾਉਂਦੀ ਹੈ। ਜੇ ਬੇਨਤੀ ਭੇਜੇ ਜਾਣ ਤੋਂ ਬਾਅਦ ਕੋਈ ਰੈਪਲਿਕਾ ਮਰ ਜਾਵੇ, ਤਾਂ ਇਹ ਵਾਪਸ ਕਰਦੀ ਹੈ `502` ਦੇ ਨਾਲ `x-upstream-error: after-send`، ਕਿਉਂਕਿ ਇਸਨੂੰ ਪਤਾ ਨਹੀਂ ਲੱਗ ਸਕਦਾ ਕਿ ਟੂਲ ਨੇ ਕਮਿਟ ਕੀਤਾ ਸੀ ਜਾਂ ਨਹੀਂ। |
| `fleet.py` | ਦੋਵੇਂ ਰੈਪਲਿਕਾਵਾਂ ਅਤੇ ਬੈਲੈਂਸਰ ਨੂੰ ਅਸਥਾਈ loopback ਪੋਰਟਾਂ ਉੱਤੇ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ, ਉਡੀਕ ਕਰਦਾ ਹੈ `/healthz` ਨਿਯਤ ਸਮਾਂ-ਸੀਮਾ ਤੱਕ, ਅਤੇ ਰੈਪਲਿਕਾ ਨੂੰ ਬੰਦ ਜਾਂ ਮੁੜ-ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ। |
| `client.py` | ਸਥਿਤੀ ਚਲਾਉਂਦਾ ਹੈ, ਦਰਜ ਕਰਦਾ ਹੈ ਕਿ ਹਰ ਬੇਨਤੀ ਕਿਹੜੀ ਰੈਪਲਿਕਾ ਨੇ ਸੰਭਾਲੀ, ਸੁਰੱਖਿਅਤ ਢੰਗ ਨਾਲ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕਰਦਾ ਹੈ, ਅਤੇ ਮਾਪ ਛਾਪਦਾ ਹੈ। |
| `cost_estimate.py` | ਮਾਪੀਆਂ ਗਿਣਤੀਆਂ ਨੂੰ ਲੇਬਲ ਵਾਲੇ ਲਾਗਤ ਅੰਦਾਜ਼ੇ ਵਿੱਚ ਬਦਲਦਾ ਹੈ। |
| `test_two_replicas.py` | ਸੱਤ ਟੈਸਟ ਜੋ ਅਟੱਲ ਸ਼ਰਤਾਂ ਸਾਬਤ ਕਰਦੇ ਹਨ। |
| `Dockerfile`, `../infra/` | ਵਿਕਲਪੀ Azure Container Apps ਡਿਪਲੌਇਮੈਂਟ। ਕੋਰਸ ਦੇ ਲੇਖਕਾਂ ਨੇ ਇਸਨੂੰ ਨਹੀਂ ਚਲਾਇਆ। |

ਬੈਲੈਂਸਰ ਕਲਾਇੰਟ-ਸਾਈਡ ਰਾਊਂਡ-ਰੌਬਿਨ ਦੀ ਥਾਂ ਇੱਕ ਵੱਖਰੀ ਪ੍ਰਕਿਰਿਆ ਹੈ। ਇੱਕ
ਕਲਾਇੰਟ-ਸਾਈਡ ਲੂਪ ਖੁਦ ਰੈਪਲਿਕਾਵਾਂ ਚੁਣ ਸਕਦਾ ਹੈ, ਪਰ ਫਿਰ ਤੁਹਾਡੇ ਕਲਾਇੰਟ ਨੂੰ ਰੈਪਲਿਕਾਵਾਂ ਬਾਰੇ ਪਤਾ ਹੋਵੇਗਾ,
ਜਦਕਿ ਅਸਲ ਲੋਡ ਬੈਲੈਂਸਰ ਇਹ ਜਾਣਕਾਰੀ ਲੁਕਾਉਂਦਾ ਹੈ। ਪ੍ਰੌਕਸੀ ਨਾਲ,
ਕਲਾਇੰਟ ਨੂੰ ਇੱਕ URL ਦਿਸਦਾ ਹੈ, ਜਿਵੇਂ Azure ਵਿੱਚ ਦਿਸੇਗਾ।

## ਇਸਨੂੰ ਚਲਾਓ

ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਰੂਟ ਤੋਂ:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

macOS ਜਾਂ Linux ਉੱਤੇ, ਵਰਤੋ `python3` ਜੇ `python` ਤੁਹਾਡੇ ਪਾਥ ਵਿੱਚ ਨਹੀਂ ਹੈ।

### ਉਮੀਦ ਕੀਤਾ ਆਉਟਪੁੱਟ

ਪ੍ਰਕਿਰਿਆ ID, ਪੋਰਟਾਂ, ਟ੍ਰੇਸ ID ਅਤੇ ਸਮੇਂ ਹਰ ਰਨ ਵਿੱਚ ਵੱਖਰੇ ਹੁੰਦੇ ਹਨ। ਰੈਪਲਿਕਾ
ਕ੍ਰਮ ਦੀ ਸ਼ੁਰੂਆਤ `B`ਨਾਲ ਹੋ ਸਕਦੀ ਹੈ। ਇਹ ਇੱਕ ਦਰਜ ਕੀਤੇ ਰਨ ਤੋਂ ਹੈ:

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

ਹਰ `[A#9:502 -> B#10:200]` ਟ੍ਰੇਲ ਵਿੱਚ ਰੈਪਲਿਕਾ, JSON-RPC `id`، ਅਤੇ
ਹਰ ਕੋਸ਼ਿਸ਼ ਲਈ HTTP ਸਥਿਤੀ ਦਰਜ ਹੁੰਦੀ ਹੈ। ਮਾਰੀ ਗਈ ਪ੍ਰਕਿਰਿਆ ਦਾ Windows ਐਗਜ਼ਿਟ ਕੋਡ
`1`ہے۔ ਐਗਜ਼ਿਟ ਕੋਡ `70` ਟੈਸਟ ਹੁੱਕ ਤੋਂ ਆਉਂਦਾ ਹੈ, ਜੋ ਰੈਪਲਿਕਾ ਨੂੰ ਇਸਦੇ
ਕਮਿਟ ਕਰਨ ਤੋਂ ਬਾਅਦ ਕਰੈਸ਼ ਕਰਦਾ ਹੈ।

## ਸੈਸ਼ਨ ਐਫਿਨਿਟੀ ਦੀ ਲੋੜ ਕਿਉਂ ਨਹੀਂ

ਨਿਰਧਾਰਨ MCP ਨੂੰ ਸਟੇਟਲੈੱਸ ਪ੍ਰੋਟੋਕੋਲ ਬਣਾਉਂਦਾ ਹੈ।
[ਸਟੇਟਲੈੱਸ ਹੋਣ ਬਾਰੇ](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
ਸਰਵਰਾਂ ਨੂੰ **ਨਹੀਂ ਕਰਨਾ ਚਾਹੀਦਾ** ਕਿ ਕਲਾਇੰਟ ਉਹੀ ਕਨੈਕਸ਼ਨ ਜਾਂ
ਪ੍ਰਕਿਰਿਆ ਦੁਬਾਰਾ ਵਰਤੇ, ਅਤੇ ਬੇਨਤੀਆਂ ਵਿਚਕਾਰ ਫੈਲੀ ਸਥਿਤੀ ਨੂੰ **ਲਾਜ਼ਮੀ ਤੌਰ ਉੱਤੇ** ਇੱਕ ਸਪਸ਼ਟ
ਪਛਾਣਕਰਤਾ ਨਾਲ ਦਰਸਾਉਣਾ ਚਾਹੀਦਾ ਹੈ, ਜਿਸਨੂੰ ਕਲਾਇੰਟ ਹਰ ਬੇਨਤੀ ਵਿੱਚ ਭੇਜਦਾ ਹੈ।
[Streamable HTTP ਟ੍ਰਾਂਸਪੋਰਟ ਨੇ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
ਪ੍ਰੋਟੋਕੋਲ-ਪੱਧਰੀ ਸੈਸ਼ਨ ਹਟਾ ਦਿੱਤੇ, ਇਸ ਲਈ ਰਾਊਟ ਕਰਨ ਲਈ ਕੋਈ `Mcp-Session-Id` ਨਹੀਂ ਹੈ।

ਇਸ ਲਈ ਤੁਹਾਡੇ ਕੋਡ ਨੂੰ ਦੋ ਕੰਮ ਕਰਨੇ ਹਨ:

1. **ਪ੍ਰਕਿਰਿਆ ਤੋਂ ਬਾਹਰ ਸਥਿਤੀ ਰੱਖੋ.** ਦੋਵੇਂ ਰੈਪਲਿਕਾਵਾਂ ਇੱਕੋ SQLite ਫ਼ਾਈਲ ਖੋਲ੍ਹਦੀਆਂ ਹਨ।
   ਹਰ ਟੂਲ ਕਾਲ ਆਪਣਾ ਛੋਟਾ ਟ੍ਰਾਂਜ਼ੈਕਸ਼ਨ ਖੋਲ੍ਹਦੀ ਹੈ, ਅਤੇ ਲਿਖਤਾਂ
   `BEGIN IMMEDIATE`ਵਰਤਦੀਆਂ ਹਨ, ਇਸ ਲਈ ਦੋਵੇਂ ਪ੍ਰਕਿਰਿਆਵਾਂ ਲਿਖਤ ਦੇ ਅਧੂਰੇ ਹਿੱਸੇ ਕਦੇ ਆਪਸ ਵਿੱਚ ਨਹੀਂ ਮਿਲਾਉਂਦੀਆਂ।
2. **ਹੈਂਡਲ ਦੀ ਹਰ ਵਰਤੋਂ ਨੂੰ ਅਧਿਕਾਰਤ ਕਰੋ.** `create_basket` ਇੱਕ
   ਅਣਅਨੁਮਾਨਯੋਗ `basket_id`ਜਾਰੀ ਕਰਦਾ ਹੈ, ਅਤੇ ਸਟੋਰ ਉਸ ਪ੍ਰਿੰਸੀਪਲ ਨੂੰ ਦਰਜ ਕਰਦਾ ਹੈ ਜਿਸਦੀ ਮਲਕੀਅਤ ਇਹ
   ਹੈ। `view_basket` ਅਤੇ `add_item` ਟੋਕਰੀ ਲੱਭਦੇ ਹਨ *ਅਤੇ* ਮਾਲਕ ਨੂੰ। ਜੇ bob
   ਨੂੰ ਕਿਸੇ ਹੋਰ ਦੀ ਟੋਕਰੀ ਲਈ ਉਹੀ `Basket unavailable` ਜਵਾਬ ਮਿਲਦਾ ਹੈ ਜੋ ਨਾ-ਮੌਜੂਦ
   ਟੋਕਰੀ ਲਈ ਮਿਲਦਾ ਹੈ, ਤਾਂ ਗਲਤੀ ਇਹ ਪੁਸ਼ਟੀ ਨਹੀਂ ਕਰਦੀ ਕਿ ਹੈਂਡਲ
   ਅਸਲੀ ਹੈ।

ਕਿਉਂਕਿ ਦੋਵੇਂ ਕੰਮ ਕੋਡ ਅਤੇ ਡੇਟਾ ਵਿੱਚ ਹਨ, ਇਸ ਲਈ Azure Container Apps ਦੀ
[ਸੈਸ਼ਨ ਐਫਿਨਿਟੀ](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
ਡਿਫ਼ਾਲਟ ਉੱਤੇ ਹੀ ਰਹਿੰਦੀ ਹੈ, `none`.

## ਰੈਪਲਿਕਾ ਮੁੜ ਚਾਲੂ ਕਰੋ ਅਤੇ ਸਥਿਤੀ ਕਾਇਮ ਰੱਖੋ

`fleet.kill("A")` ਰੈਪਲਿਕਾ A ਦੀ ਪ੍ਰਕਿਰਿਆ ਖ਼ਤਮ ਕਰਦਾ ਹੈ। ਬੈਲੈਂਸਰ ਦੀ ਕਨੈਕਸ਼ਨ ਕੋਸ਼ਿਸ਼
ਅਸਫਲ ਹੁੰਦੀ ਹੈ, ਇਸ ਲਈ ਇਹ ਬੇਨਤੀ B ਨੂੰ ਭੇਜਦਾ ਹੈ, ਜੋ ਸਟੋਰ ਤੋਂ ਟੋਕਰੀ ਪੜ੍ਹਦਾ ਹੈ।
`fleet.restart("A")` ਇੱਕ ਨਵੀਂ ਪ੍ਰਕਿਰਿਆ ਨੂੰ ਨਵੇਂ ਪ੍ਰਕਿਰਿਆ ID ਅਤੇ ਨਵੇਂ
ਪੋਰਟ ਨਾਲ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ, ਅਤੇ ਬੈਲੈਂਸਰ ਨੂੰ ਨਵਾਂ ਪਤਾ ਦੱਸਿਆ ਜਾਂਦਾ ਹੈ। ਫਿਰ ਮੁੜ-ਚਾਲੂ ਹੋਈ A ਇੱਕ
ਅਜਿਹੀ ਟੋਕਰੀ ਸੰਭਾਲਦੀ ਹੈ ਜਿਸਦੀ ਬਣਤਰ ਇਸਨੇ ਕਦੇ ਨਹੀਂ ਵੇਖੀ। ਇਹੀ ਸਕੇਲ-ਆਉਟ ਦੀ ਵਿਸ਼ੇਸ਼ਤਾ ਹੈ: ਕੋਈ ਰੈਪਲਿਕਾ
ਕਿਸੇ ਚੀਜ਼ ਦੀ ਮਾਲਕ ਨਹੀਂ ਹੁੰਦੀ।

## ਦੁਹਰਾਏ ਸਾਈਡ ਇਫੈਕਟ ਤੋਂ ਬਿਨਾਂ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕਰੋ

ਖ਼ਤਰਨਾਕ ਨਾਕਾਮੀ ਉਹ ਹੁੰਦੀ ਹੈ ਜਦੋਂ ਕੋਈ ਰੈਪਲਿਕਾ ਕਮਿਟ ਕਰਦੀ ਹੈ ਅਤੇ ਜਵਾਬ ਦੇਣ ਤੋਂ ਪਹਿਲਾਂ
ਮਰ ਜਾਂਦੀ ਹੈ। ਟੈਸਟ ਹੁੱਕ ਇਹੀ ਕੰਮ `cheese` ਕਾਲ ਲਈ ਕਰਦਾ ਹੈ:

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

ਦੋ ਨਿਯਮ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਨੂੰ ਸੁਰੱਖਿਅਤ ਬਣਾਉਂਦੇ ਹਨ:

- **ਹਰ ਕੋਸ਼ਿਸ਼ ਲਈ ਨਵਾਂ JSON-RPC `id` ।.** ਸਿਰਫ਼ `id` ਜਵਾਬ ਨੂੰ ਉਸਦੀ ਬੇਨਤੀ ਨਾਲ ਜੋੜਦਾ ਹੈ। ਨਿਰਧਾਰਨ ਮੁਤਾਬਕ ਇਹ ਉਸ ਕਿਸੇ ਵੀ ਬੇਨਤੀ ਤੋਂ ਵੱਖਰਾ ਹੋਣਾ ਲਾਜ਼ਮੀ ਹੈ
  ਜਿਸਦੇ ਜਵਾਬ ਦੀ ਭੇਜਣ ਵਾਲਾ ਹਾਲੇ ਉਡੀਕ ਕਰ ਰਿਹਾ ਹੋਵੇ, ਅਤੇ ਇਹ ਕੰਮ
  ਪਹਿਲਾਂ ਹੀ ਹੋ ਚੁੱਕਿਆ ਸੀ ਜਾਂ ਨਹੀਂ, ਇਸ ਬਾਰੇ ਕੁਝ ਨਹੀਂ ਦੱਸਦਾ। SDK ਹਰ ਕੋਸ਼ਿਸ਼ ਲਈ
  ਇੱਕ ਨਵਾਂ `id` ਬਣਾਉਂਦਾ ਹੈ, ਇਸ ਲਈ
  ਨੂੰ `id` ਡੁਪਲੀਕੇਟ ਪਛਾਣਨ ਲਈ ਨਾ ਵਰਤੋ।
- **ਇੱਕੋ ਮਕਸਦ ਲਈ ਉਹੀ ਓਪਰੇਸ਼ਨ ਕੁੰਜੀ.** `add_item` ਅਤੇ
  `create_basket` ਇੱਕ `operation_key`ਲਾਜ਼ਮੀ ਕਰੋ। ਸਟੋਰ ਹਰ ਕੁੰਜੀ ਨੂੰ, ਪ੍ਰਤੀ
  ਪ੍ਰਿੰਸੀਪਲ, ਆਰਗੂਮੈਂਟਾਂ ਦੇ ਫਿੰਗਰਪ੍ਰਿੰਟ ਅਤੇ ਨਤੀਜੇ ਸਮੇਤ, ਤਬਦੀਲੀ ਵਾਲੇ ਉਸੇ
  ਟ੍ਰਾਂਜ਼ੈਕਸ਼ਨ ਵਿੱਚ ਸੁਰੱਖਿਅਤ ਕਰਦਾ ਹੈ। ਉਹੀ ਆਰਗੂਮੈਂਟਾਂ ਨਾਲ ਦੁਹਰਾਈ ਗਈ ਬੇਨਤੀ
  ਸੁਰੱਖਿਅਤ ਕੀਤਾ ਨਤੀਜਾ `replayed: true`ਦੇ ਨਾਲ ਵਾਪਸ ਕਰਦੀ ਹੈ। ਵੱਖਰੀਆਂ *ਦਲੀਲਾਂ ਵਾਲੀ* ਦੁਹਰਾਈ ਬੇਨਤੀ ਨੂੰ
  ਨਾਲ ਰੱਦ ਕੀਤਾ ਜਾਂਦਾ ਹੈ। `Operation key already used for a different request`.

`client.py` ਸਿਰਫ਼ ਪੜ੍ਹਨ-ਮਾਤਰ ਟੂਲਾਂ ਜਾਂ ਓਪਰੇਸ਼ਨ ਕੁੰਜੀ ਵਾਲੀਆਂ ਕਾਲਾਂ ਲਈ ਹੀ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕਰਦਾ ਹੈ।
ਕੁੰਜੀਆਂ ਅਤੇ ਟੋਕਰੀਆਂ ਦੀ ਮਿਆਦ ਖ਼ਤਮ ਹੋ ਜਾਂਦੀ ਹੈ, ਇਸ ਲਈ ਸਟੋਰ ਦਾ ਆਕਾਰ ਸੀਮਿਤ ਰਹਿੰਦਾ ਹੈ।

## ਰੈਪਲਿਕਾਵਾਂ ਵਿਚਕਾਰ ਟ੍ਰੇਸਾਂ ਦਾ ਸਬੰਧ ਜੋੜੋ

ਨਿਰਧਾਰਨ `traceparent`, `tracestate`ਰਾਖਵਾਂ ਰੱਖਦਾ ਹੈ, ਅਤੇ `baggage` ਕੁੰਜੀਆਂ ਨੂੰ
ਵਿੱਚ [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
W3C Trace Context ਲਈ। `client.py` ਪੂਰੇ `cheese`
ਓਪਰੇਸ਼ਨ ਲਈ ਇੱਕ ਟ੍ਰੇਸ ID ਅਤੇ ਹਰ ਕੋਸ਼ਿਸ਼ ਲਈ ਇੱਕ ਨਵਾਂ ਸਪੈਨ ID ਭੇਜਦਾ ਹੈ:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

ਬੈਲੈਂਸਰ ਅੱਗੇ ਭੇਜੇ ਟ੍ਰੇਸ ID ਨੂੰ ਲੌਗ ਕਰਦਾ ਹੈ, ਅਤੇ ਹਰ ਰੈਪਲਿਕਾ ਇੱਕ JSON
`tool_call` ਲੌਗ ਲਾਈਨ `trace_id`, `parent_span_id`, `jsonrpc_id`ਅਤੇ
`operation_key`ਦੇ ਨਾਲ ਲਿਖਦੀ ਹੈ। ਉਮੀਦ ਕੀਤੇ ਆਉਟਪੁੱਟ ਵਿੱਚ, ਰੈਪਲਿਕਾ A ਨੇ ਕਮਿਟ ਕੀਤੀ
ਕੋਸ਼ਿਸ਼ ਲੌਗ ਕੀਤੀ ਅਤੇ ਰੈਪਲਿਕਾ B ਨੇ ਦੁਬਾਰਾ ਚਲਾਈ ਗਈ ਕੋਸ਼ਿਸ਼ ਲੌਗ ਕੀਤੀ; ਦੋਵੇਂ ਇੱਕੋ ਟ੍ਰੇਸ
`ba68082fee58d280957fa593d06a6a0d`ਹੇਠ ਹਨ। ਉਸ ID ਨੂੰ ਖੋਜੋ ਅਤੇ ਤੁਹਾਨੂੰ ਦੋਵੇਂ ਸਪੈਨ ਮਿਲ ਜਾਣਗੇ।
ਗ਼ਲਤ ਬਣਤਰ ਵਾਲਾ `traceparent` ਅਣਡਿੱਠਾ ਕੀਤਾ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਰੈਪਲਿਕਾ ਇੱਕ ਨਵਾਂ ਟ੍ਰੇਸ ਸ਼ੁਰੂ ਕਰਦੀ ਹੈ।

ਇਹ ਲੈਬ OpenTelemetry ਸਪੈਨ ਨਿਰਯਾਤ ਕਰਨ ਦੀ ਥਾਂ ਲੌਗ ਲਾਈਨਾਂ ਲਿਖਦੀ ਹੈ, ਇਸ ਲਈ ਤੁਸੀਂ
ਉਹਨਾਂ ਨੂੰ ਕਲੈਕਟਰ ਤੋਂ ਬਿਨਾਂ ਪੜ੍ਹ ਸਕਦੇ ਹੋ। ਫ਼ੀਲਡ ਦੇ ਨਾਂ ਉਹਨਾਂ ਨਾਲ ਮੇਲ ਖਾਂਦੇ ਹਨ ਜੋ
ਨਿਰਯਾਤਕ ਭੇਜਦਾ।

## ਲੈਟੈਂਸੀ, ਕਾਲਾਂ ਅਤੇ ਸਟੋਰ ਓਪਰੇਸ਼ਨ ਮਾਪੋ

ਲੈਟੈਂਸੀ ਸਾਰਣੀ ਵਿੱਚ ਹਰ ਰੈਪਲਿਕਾ *ਪ੍ਰਕਿਰਿਆ ਲਈ ਇੱਕ ਕਤਾਰ ਹੈ*, ਇਸ ਲਈ ਮੁੜ-ਚਾਲੂ ਕੀਤੀ ਰੈਪਲਿਕਾ
ਨੂੰ ਨਵੀਂ ਕਤਾਰ ਮਿਲਦੀ ਹੈ:

- **ਸ਼ੁਰੂਆਤੀ ਸਮਾਂ ms**: ਪ੍ਰਕਿਰਿਆ ਸ਼ੁਰੂ ਕਰਨ ਤੋਂ ਲੈ ਕੇ ਸਿਹਤਮੰਦ `/healthz`.
- **ਠੰਢਾ ਸਮਾਂ ms**: ਉਸ ਪ੍ਰਕਿਰਿਆ ਵੱਲੋਂ ਸੰਭਾਲੀ ਪਹਿਲੀ MCP ਬੇਨਤੀ ਤੱਕ।
- **ਗਰਮ p50 ms**: ਬਾਕੀ ਬੇਨਤੀਆਂ ਦਾ ਮੱਧਕ।
- **ਬੇਨਤੀਆਂ** ਅਤੇ **ਸਟੋਰ ਓਪਰੇਸ਼ਨ**: ਕਲਾਇੰਟ ਵੱਲੋਂ, ਹਰੇਕ
  ਰੈਪਲਿਕਾ ਦੇ `/stats` ਰੂਟ ਅਤੇ ਲੌਗ ਲਾਈਨਾਂ ਵੱਲੋਂ ਗਿਣੇ ਜਾਂਦੇ ਹਨ। ਟੈਸਟ ਜਾਂਚਦੇ ਹਨ ਕਿ
  ਇਹ ਤਿੰਨੇ ਅੰਕ ਮੇਲ ਖਾਂਦੇ ਹਨ।

ਇਹ ਇੱਕ ਮਸ਼ੀਨ ਉੱਤੇ loopback ਮਾਪ ਹਨ। ਇਹ ਦਿਖਾਉਂਦੇ ਹਨ ਕਿ ਸਮਾਂ ਕਿੱਥੇ ਲੱਗਦਾ ਹੈ,
ਜਿਵੇਂ ਕਿ ਇੰਟਰਪ੍ਰੀਟਰ ਸ਼ੁਰੂ ਹੋਣ ਵਿੱਚ, ਪਰ ਇਹ ਕਲਾਊਡ ਲੈਟੈਂਸੀ ਨਹੀਂ ਹਨ। ਟੈਸਟ
ਸਮੇਂ ਦੀਆਂ ਹੱਦਾਂ ਦੀ ਨਹੀਂ, ਅਟੱਲ ਸ਼ਰਤਾਂ ਦੀ ਜਾਂਚ ਕਰਦੇ ਹਨ: ਦੋਵੇਂ ਰੈਪਲਿਕਾਵਾਂ ਨੇ ਸੇਵਾ ਦਿੱਤੀ ਅਤੇ ਸਥਿਤੀ ਕਾਇਮ ਰਹੀ।

## ਮਾਪੇ ਗਏ ਅੰਕੜਿਆਂ ਤੋਂ ਲਾਗਤ ਦਾ ਅੰਦਾਜ਼ਾ ਲਗਾਓ

`cost_estimate.py` ਇੱਕ **ਅੰਦਾਜ਼ਾ ਹੈ**, ਜਿਸਨੂੰ ਇੰਜੀਨੀਅਰਿੰਗ ਅਭਿਆਸ ਵਜੋਂ ਲੇਬਲ ਕੀਤਾ ਗਿਆ ਹੈ। ਇਹ
ਬਿੱਲ, ਕੀਮਤ ਸੂਚੀ ਜਾਂ ਪ੍ਰੋਟੋਕੋਲ ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

ਕੋਰਸ ਕੀਮਤਾਂ ਨਹੀਂ ਦਿੰਦਾ, ਕਿਉਂਕਿ ਇਹ ਬਦਲਦੀਆਂ ਹਨ ਅਤੇ ਖੇਤਰ ਤੇ ਮੁਦਰਾ ਉੱਤੇ ਨਿਰਭਰ ਕਰਦੀਆਂ ਹਨ।
ਨਕਲ ਕਰੋ `prices.example.json` ਵਿੱਚ `prices.json`، ਇਕਾਈ
ਦੀਆਂ ਕੀਮਤਾਂ ਲਿੰਕ ਕੀਤੇ Azure ਕੀਮਤ ਪੰਨਿਆਂ ਤੋਂ ਭਰੋ, ਅਤੇ ਚਲਾਓ:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

ਅੰਦਾਜ਼ੇ ਵਿੱਚ vCPU ਅਤੇ ਮੈਮੋਰੀ ਦੇ ਉਹ ਆਕਾਰ ਵਰਤੇ ਗਏ ਹਨ ਜੋ `infra/main.bicep`ਨਾਲ ਮੇਲ ਖਾਂਦੇ ਹਨ। ਇਹ
ਮਹੀਨਾਵਾਰ ਮੁਫ਼ਤ ਗ੍ਰਾਂਟ ਨੂੰ ਘਟਾਉਂਦਾ ਨਹੀਂ, ਕਿਉਂਕਿ ਇਹ ਗ੍ਰਾਂਟ ਤੁਹਾਡੀ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਦੀ ਹਰ
ਐਪ ਨਾਲ ਸਾਂਝੀ ਹੁੰਦੀ ਹੈ। ਸਿੱਧੇ ਅਨੁਪਾਤ ਨਾਲ ਗਿਣਤੀ ਵਿਅਸਤ ਐਪ ਲਈ ਕੰਪਿਊਟ ਨੂੰ ਵੱਧ
ਅਤੇ ਜਦੋਂ `minReplicas` ਵਿਹਲੀਆਂ ਰੈਪਲਿਕਾਵਾਂ ਚਾਲੂ ਰੱਖਦਾ ਹੈ ਤਾਂ ਘੱਟ ਦਿਖਾਉਂਦੀ ਹੈ, ਇਸ ਲਈ ਜੇ ਡਿਪਲੌਇ ਕਰੋ ਤਾਂ
ਅਸਲ ਅੰਕੜਿਆਂ ਨਾਲ ਤੁਲਨਾ ਕਰੋ।

## ਲੰਮੀਆਂ ਸਟ੍ਰੀਮਾਂ ਬਨਾਮ ਹੋਸਟਿੰਗ ਸੀਮਾਵਾਂ

ਛੋਟੀਆਂ ਟੂਲ ਕਾਲਾਂ ਲਗਭਗ ਕਿਸੇ ਵੀ ਹੋਸਟ ਉੱਤੇ ਚੱਲ ਜਾਂਦੀਆਂ ਹਨ। ਇੱਕ `subscriptions/listen` ਸਟ੍ਰੀਮ
ਵੱਖਰੀ ਹੁੰਦੀ ਹੈ: ਇਹ ਇੱਕ ਬੇਨਤੀ ਹੁੰਦੀ ਹੈ ਜਿਸਦਾ ਜਵਾਬ ਖੁੱਲ੍ਹਾ ਰਹਿੰਦਾ ਹੈ।

| ਸਵਾਲ | `subscriptions/listen` (ਪ੍ਰੋਟੋਕੋਲ) | Azure Container Apps | Azure Functions, HTTP ਟ੍ਰਿਗਰ |
| --- | --- | --- | --- |
| ਇੱਕ ਬੇਨਤੀ ਕਿੰਨੀ ਦੇਰ ਚੱਲ ਸਕਦੀ ਹੈ? | ਪ੍ਰੋਟੋਕੋਲ ਵੱਲੋਂ ਕੋਈ ਵੱਧ ਤੋਂ ਵੱਧ ਸੀਮਾ ਨਹੀਂ। ਸਟ੍ਰੀਮ ਉਦੋਂ ਤੱਕ ਖੁੱਲ੍ਹੀ ਰਹਿੰਦੀ ਹੈ ਜਦੋਂ ਤੱਕ ਕਲਾਇੰਟ ਰੱਦ ਨਾ ਕਰੇ, ਸਰਵਰ ਇਸਨੂੰ ਖ਼ਤਮ ਨਾ ਕਰੇ ਜਾਂ ਟ੍ਰਾਂਸਪੋਰਟ ਬੰਦ ਨਾ ਹੋ ਜਾਵੇ। | ਇਨਗ੍ਰੈੱਸ [ਬੇਨਤੀ ਦਾ ਸਮਾਂ-ਅੰਤਰਾਲ 240 ਸਕਿੰਟ ਹੈ](https://learn.microsoft.com/azure/container-apps/ingress-overview)। ਪ੍ਰੀਮੀਅਮ ਇਨਗ੍ਰੈੱਸ, ਜੋ ਬਿਲ ਕੀਤੇ ਸਮਰਪਿਤ ਵਰਕਲੋਡ ਪ੍ਰੋਫ਼ਾਈਲ ਉੱਤੇ ਚੱਲਦਾ ਹੈ, [4–30 ਮਿੰਟ ਦਾ ਨਿਸ਼ਕਿਰਿਆ ਬੇਨਤੀ ਸਮਾਂ-ਅੰਤਰਾਲ ਜੋੜਦਾ ਹੈ](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (ਡਿਫ਼ਾਲਟ 4). | HTTP-ਟ੍ਰਿਗਰ ਕੀਤੇ ਫੰਕਸ਼ਨ ਨੂੰ ਜਵਾਬ ਦੇਣਾ ਲਾਜ਼ਮੀ ਹੈ [230 ਸਕਿੰਟਾਂ ਦੇ ਅੰਦਰ](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) ਹਰ ਪਲਾਨ ਉੱਤੇ। ਉਸ ਤੋਂ ਬਾਅਦ ਕਾਲਰ ਨੂੰ `502` ਮਿਲਦਾ ਹੈ, ਜਦਕਿ ਫੰਕਸ਼ਨ ਚੱਲਦਾ ਰਹਿੰਦਾ ਹੈ। |
| ਵੱਖਰੀ ਐਗਜ਼ਿਕਿਊਸ਼ਨ ਸੀਮਾ | ਕੋਈ ਨਹੀਂ। | ਇਨਗ੍ਰੈੱਸ ਤੋਂ ਇਲਾਵਾ ਪ੍ਰਤੀ ਬੇਨਤੀ ਕੋਈ ਨਹੀਂ। ਰੈਪਲਿਕਾਵਾਂ ਸਕੇਲ-ਇਨ ਹੋਣ ਤੱਕ ਚੱਲਦੀਆਂ ਹਨ। | ਫੰਕਸ਼ਨ ਸਮਾਂ-ਸੀਮਾ: Consumption ਵਿੱਚ ਡਿਫ਼ਾਲਟ 5 ਮਿੰਟ, ਵੱਧ ਤੋਂ ਵੱਧ 10। Flex Consumption, Premium ਅਤੇ Dedicated ਵਿੱਚ ਡਿਫ਼ਾਲਟ 30 ਮਿੰਟ। |
| ਸਟ੍ਰੀਮ ਅਚਾਨਕ ਖ਼ਤਮ ਹੋਣ ਉੱਤੇ ਕੀ ਹੁੰਦਾ ਹੈ? | ਟ੍ਰਾਂਸਪੋਰਟ [ਮੁਕੰਮਲ ਨਤੀਜੇ ਤੋਂ ਬਿਨਾਂ ਬੰਦ ਹੋ ਜਾਂਦਾ ਹੈ](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation)۔ ਕਲਾਇੰਟ ਮੁੜ ਕਨੈਕਟ ਹੋ ਸਕਦਾ ਹੈ, ਉਸਨੂੰ `subscriptions/listen` ਦੁਬਾਰਾ ਭੇਜਣਾ ਚਾਹੀਦਾ ਹੈ, ਅਤੇ ਮੌਜੂਦਾ ਸਥਿਤੀ ਲੈਣੀ ਚਾਹੀਦੀ ਹੈ, ਕਿਉਂਕਿ ਛੁੱਟੀਆਂ ਸੂਚਨਾਵਾਂ ਦੁਬਾਰਾ ਨਹੀਂ ਭੇਜੀਆਂ ਜਾਂਦੀਆਂ। | ਪ੍ਰੋਟੋਕੋਲ ਦੇ ਉਹੀ ਨਿਯਮ। ਸਕੇਲ-ਇਨ ਜਾਂ ਨਵਾਂ ਰਿਵਿਜ਼ਨ ਵੀ ਖੁੱਲ੍ਹੀਆਂ ਸਟ੍ਰੀਮਾਂ ਖ਼ਤਮ ਕਰ ਸਕਦਾ ਹੈ। | ਪ੍ਰੋਟੋਕੋਲ ਦੇ ਉਹੀ ਨਿਯਮ, ਪਰ ਇਹ ਕਾਫ਼ੀ ਵੱਧ ਵਾਰ ਵਾਪਰਦਾ ਹੈ। |
| ਇਸ ਲੈਬ ਲਈ ਢੁਕਵਾਂ | ਵਰਤਿਆ ਨਹੀਂ ਗਿਆ। ਇਸ ਲੈਬ ਦੇ ਟੂਲ ਛੋਟੀਆਂ ਕਾਲਾਂ ਹਨ। | ਛੋਟੀਆਂ ਕਾਲਾਂ ਲਈ ਵਧੀਆ ਚੋਣ। ਲੰਮੀਆਂ ਸਟ੍ਰੀਮਾਂ ਲਈ ਮੁੜ-ਕਨੈਕਟ ਅਤੇ ਮੁੜ-ਪ੍ਰਾਪਤੀ ਕਰਨ ਵਾਲਾ ਕਲਾਇੰਟ ਚਾਹੀਦਾ ਹੈ। | ਛੋਟੀਆਂ ਕਾਲਾਂ ਢੁਕਵੀਆਂ ਹਨ। ਲੰਮੀ ਸੁਣਨ ਵਾਲੀ ਸਟ੍ਰੀਮ HTTP ਸੀਮਾ ਵਿੱਚ ਨਹੀਂ ਆਉਂਦੀ। |

ਹੋਸਟਿੰਗ ਸੀਮਾਵਾਂ ਪਲੇਟਫਾਰਮ ਦੇ ਤੱਥ ਹਨ। ਕੀ ਵਾਰ-ਵਾਰ ਮੁੜ ਕਨੈਕਟ ਕਰਨਾ ਕਬੂਲ ਕਰਨਾ ਹੈ, ਇਹ
ਇੰਜੀਨੀਅਰਿੰਗ ਅਭਿਆਸ ਹੈ, ਪ੍ਰੋਟੋਕੋਲ ਦੀ ਲੋੜ ਨਹੀਂ। ਕੀ 240-ਸਕਿੰਟ ਦੀ
Container Apps ਸੀਮਾ ਲਗਾਤਾਰ ਇਵੈਂਟ ਭੇਜਣ ਵਾਲੀ ਸਟ੍ਰੀਮ ਨੂੰ ਕੱਟ ਦਿੰਦੀ ਹੈ, ਇਹ ਇੱਥੇ
ਪ੍ਰਮਾਣਿਤ ਨਹੀਂ ਕੀਤਾ ਗਿਆ। ਇਸ ਉੱਤੇ ਨਿਰਭਰ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਆਪਣੇ ਡਿਪਲੌਇਮੈਂਟ ਉੱਤੇ ਜਾਂਚੋ।

## ਵਿਕਲਪੀ: ਘੱਟ ਬਜਟ ਵਿੱਚ Azure Container Apps ਉੱਤੇ ਡਿਪਲੌਇ ਕਰੋ

> [!IMPORTANT]
> **ਤਸਦੀਕ ਨਾ ਕੀਤਾ ਡਿਪਲੌਇਮੈਂਟ.** ਕੋਰਸ ਦੇ ਲੇਖਕਾਂ ਨੇ ਕੰਪਾਈਲ ਕੀਤਾ ਅਤੇ ਲਿੰਟ ਕੀਤਾ
> `infra/main.bicep` Bicep CLI 0.49.2 ਨਾਲ, ਪਰ ਇਮੇਜ ਨਹੀਂ ਬਣਾਈ ਜਾਂ
> ਇਸਨੂੰ ਡਿਪਲੌਇ ਕਰੋ। ਇਹ ਕਦਮ ਬਿਲਿੰਗ ਵਾਲੇ ਸਰੋਤ ਬਣਾਉਂਦੇ ਹਨ: ਇੱਕ Basic
> ਕੰਟੇਨਰ ਰਜਿਸਟਰੀ, ਇੱਕ ਸਟੋਰੇਜ ਖਾਤਾ, ਇੱਕ Log Analytics ਵਰਕਸਪੇਸ, ਅਤੇ ਇੱਕ
> ਕੰਟੇਨਰ ਐਪ। ਬਜਟ ਚੇਤਾਵਨੀਆਂ ਭੇਜਦਾ ਹੈ ਪਰ ਖਰਚ ਰੋਕਦਾ ਨਹੀਂ, ਅਤੇ ਲਾਗਤ
> ਡੇਟਾ 8–24 ਘੰਟੇ ਦੇਰੀ ਨਾਲ ਆ ਸਕਦਾ ਹੈ। ਕੰਮ ਮੁਕਾਉਣ 'ਤੇ ਸਭ ਕੁਝ ਹਟਾ ਦਿਓ।

`infra/main.bicep` ਡਿਪਲੌਇਮੈਂਟ ਨੂੰ ਛੋਟਾ ਰੱਖਦਾ ਹੈ:

- `minReplicas: 0` ਮੂਲ ਰੂਪ ਵਿੱਚ, ਇਸ ਲਈ ਐਪ [ਜ਼ੀਰੋ ਤੱਕ ਸਕੇਲ ਹੁੰਦੀ ਹੈ](https://learn.microsoft.com/azure/container-apps/scale-app)
  ਅਤੇ idle ਹੋਣ ਦੌਰਾਨ ਇਸ 'ਤੇ ਵਰਤੋਂ ਦੇ ਕੋਈ ਖਰਚੇ ਨਹੀਂ ਲੱਗਦੇ।
- `maxReplicas: 2`, ਟੈਂਪਲੇਟ ਵੱਲੋਂ ਮਨਜ਼ੂਰ ਕੀਤੀ ਵੱਧ ਤੋਂ ਵੱਧ ਸੀਮਾ।
- ਸੈਸ਼ਨ ਅਫਿਨਿਟੀ `none`, ਸਿੰਗਲ ਰਿਵਿਜ਼ਨ ਮੋਡ, ਅਤੇ 0.25 vCPU ਨਾਲ ਪ੍ਰਤੀ
  ਰੈਪਲਿਕਾ 0.5 GiB।
- Log Analytics ਲਈ ਰੋਜ਼ਾਨਾ ਇੰਜੈਸ਼ਨ ਸੀਮਾ ਅਤੇ 30 ਦਿਨਾਂ ਦੀ ਰਿਟੈਂਸ਼ਨ।
- ਅਸਲ ਲਾਗਤ ਦੇ 50% ਅਤੇ 90% 'ਤੇ, ਅਤੇ
  ਅਨੁਮਾਨਿਤ ਲਾਗਤ ਦੇ 100% 'ਤੇ ਚੇਤਾਵਨੀਆਂ ਵਾਲਾ ਮਹੀਨਾਵਾਰ ਬਜਟ।
- ਇਮੇਜ ਨੂੰ ਮੈਨੇਜਡ ਆਈਡੈਂਟਿਟੀ ਨਾਲ ਖਿੱਚਿਆ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਬੇਤਰਤੀਬ ਬੇਅਰਰ ਟੋਕਨ
  ਸੀਕ੍ਰੇਟ ਵਜੋਂ ਦਿੱਤੇ ਜਾਂਦੇ ਹਨ। ਜਨਤਕ ਫਿਕਸਚਰ
  ਟੋਕਨਾਂ ਨਾਲ ਸਰਵਰ ਲੂਪਬੈਕ ਤੋਂ ਬਾਹਰ ਸ਼ੁਰੂ ਹੋਣ ਤੋਂ ਇਨਕਾਰ ਕਰਦਾ ਹੈ।

> [!WARNING]
> ਟੈਂਪਲੇਟ SQLite ਫ਼ਾਈਲ ਨੂੰ Azure Files ਸ਼ੇਅਰ ਤੋਂ ਮਾਊਂਟ ਕਰਦਾ ਹੈ। ਇਸ ਨਾਲ
> ਇਸ ਅਭਿਆਸ ਵਿੱਚ ਸਿਰਫ਼ ਇੱਕ ਹਿਲਦਾ-ਜੁਲਦਾ ਹਿੱਸਾ ਰਹਿੰਦਾ ਹੈ, ਪਰ ਨੈੱਟਵਰਕ ਫ਼ਾਈਲ ਸਿਸਟਮ ਉੱਤੇ SQLite
> ਸਿਰਫ਼ ਘੱਟ ਸਮਕਾਲੀ ਵਰਤੋਂ ਲਈ ਸੁਰੱਖਿਅਤ ਹੈ, ਜਿਵੇਂ
> [SQLite ਦੀ ਆਪਣੀ ਸਿਫ਼ਾਰਸ਼](https://www.sqlite.org/useovernet.html). ਅਸਲ
> ਟ੍ਰੈਫ਼ਿਕ ਲਈ, ਇਹੀ ਸਟੋਰ ਕਾਂਟ੍ਰੈਕਟ ਮੈਨੇਜਡ ਡੇਟਾਬੇਸ ਵਿੱਚ ਰੱਖੋ।

PowerShell 7 ਅਤੇ Azure CLI ਨਾਲ ਡਿਪਲੌਇ ਕਰੋ। `az acr build` ਇਮੇਜ ਨੂੰ
Azure ਵਿੱਚ ਬਣਾਉਂਦਾ ਹੈ, ਇਸ ਲਈ ਤੁਹਾਨੂੰ Docker ਦੀ ਲੋੜ ਨਹੀਂ:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

ਸਕ੍ਰਿਪਟ MCP URL ਪ੍ਰਿੰਟ ਕਰਦੀ ਹੈ ਅਤੇ ਸੈੱਟ ਕਰਦੀ ਹੈ `TWO_REPLICAS_TOKEN` ਅਤੇ
`TWO_REPLICAS_BOB_TOKEN` ਤੁਹਾਡੇ PowerShell ਸੈਸ਼ਨ ਵਿੱਚ, ਬਿਨਾਂ ਉਹਨਾਂ ਨੂੰ ਪ੍ਰਿੰਟ ਕੀਤੇ।

ਦੋ ਚੱਲ ਰਹੀਆਂ ਰੈਪਲਿਕਾਵਾਂ ਨੂੰ ਮਾਪਣ ਲਈ, ਸਿਰਫ਼ ਮਾਪ ਦੌਰਾਨ ਘੱਟੋ-ਘੱਟ ਸੀਮਾ ਵਧਾਓ:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

ਠੰਢੀ ਸ਼ੁਰੂਆਤ ਮਾਪਣ ਲਈ, ਐਪ ਦੇ ਜ਼ੀਰੋ ਤੱਕ ਸਕੇਲ ਹੋਣ ਤੱਕ ਉਡੀਕ ਕਰੋ। ਸਕੇਲ-ਇਨ
ਕੂਲਡਾਊਨ ਤੋਂ ਬਾਅਦ ਹੁੰਦਾ ਹੈ, ਇਸ ਲਈ ਇਸ ਨਾਲ ਜਾਂਚ ਕਰੋ
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
ਫਿਰ ਕਲਾਇੰਟ ਦੁਬਾਰਾ ਚਲਾਓ। ਇਸਦੀ ਪਹਿਲੀ ਬੇਨਤੀ ਵਿੱਚ ਰੈਪਲਿਕਾ ਦੀ ਸ਼ੁਰੂਆਤ ਸ਼ਾਮਲ ਹੁੰਦੀ ਹੈ।

ਰੈਪਲਿਕਾ ਦੇ ਨਾਂ `CONTAINER_APP_REPLICA_NAME` ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਤੋਂ ਆਉਂਦੇ ਹਨ।
ਸਟੋਰ ਓਪਰੇਸ਼ਨ ਅਤੇ ਟਰੇਸ ਸਬੰਧ
[Log Analytics ਵਿੱਚ ਕੰਸੋਲ ਲੌਗਾਂ ਤੋਂ ਮਿਲਦੇ ਹਨ](https://learn.microsoft.com/azure/container-apps/log-monitoring):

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

Azure ਪੋਰਟਲ ਵਿੱਚ ਅਸਲ ਲਾਗਤ ਮਾਪੋ: ਖੋਲ੍ਹੋ **ਲਾਗਤ ਪ੍ਰਬੰਧਨ** > **ਲਾਗਤ
ਵਿਸ਼ਲੇਸ਼ਣ**, ਸਕੋਪ ਨੂੰ ਆਪਣੇ ਸਰੋਤ ਸਮੂਹ 'ਤੇ ਸੈੱਟ ਕਰੋ, ਅਤੇ ਸਮੂਹ ਬਣਾਓ **ਮੀਟਰ ਮੁਤਾਬਕ**, ਅਤੇ ਵਰਤੋ
ਰੋਜ਼ਾਨਾ ਗ੍ਰੈਨਿਊਲੈਰਿਟੀ। ਇਸਦੀ ਤੁਲਨਾ ਆਪਣੇ `cost_estimate.py` ਆਉਟਪੁੱਟ ਨਾਲ ਕਰੋ ਅਤੇ
ਆਪਣੀਆਂ ਧਾਰਨਾਵਾਂ ਠੀਕ ਕਰੋ। ਡੇਟਾ ਆਉਣ ਲਈ ਇੱਕ ਦਿਨ ਦਿਓ।

ਸਭ ਕੁਝ ਹਟਾਓ:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

ਦੂਜੀ ਕਮਾਂਡ ਪ੍ਰਿੰਟ ਕਰਦੀ ਹੈ `false` ਜਦੋਂ ਮਿਟਾਉਣਾ ਪੂਰਾ ਹੋ ਜਾਂਦਾ ਹੈ।

## ਪੁਸ਼ਟੀ ਕਰੋ

ਟੈਸਟ ਚਲਾਓ `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

ਉਮੀਦ ਕੀਤਾ ਨਤੀਜਾ: `7 passed`. ਹਰ ਟੈਸਟ ਆਪਣੀਆਂ ਦੋ ਰੈਪਲਿਕਾਵਾਂ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ
ਟੈਸਟ ਸੂਟ ਨੂੰ ਇੱਕ ਜਾਂ ਦੋ ਮਿੰਟ ਲੱਗਦੇ ਹਨ। ਲੇਟੈਂਸੀ ਟੇਬਲ ਵੇਖਣ ਲਈ `-s` ਜੋੜੋ।

| ਮਾਪਦੰਡ | ਟੈਸਟ |
| --- | --- |
| ਕਾਲਾਂ ਦੋ ਪ੍ਰਕਿਰਿਆਵਾਂ ਵਿਚਕਾਰ ਵਾਰੀ-ਵਾਰੀ ਜਾਂਦੀਆਂ ਹਨ, ਅਤੇ ਇੱਕ ਰੈਪਲਿਕਾ ਤੋਂ ਮਿਲਿਆ ਹੈਂਡਲ ਦੂਜੀ 'ਤੇ ਸੈਸ਼ਨ ਹੈਡਰ ਤੋਂ ਬਿਨਾਂ ਕੰਮ ਕਰਦਾ ਹੈ | `test_calls_alternate_and_handle_works_on_both_replicas` |
| ਦੋਵਾਂ ਰੈਪਲਿਕਾਵਾਂ 'ਤੇ ਹੋਰ ਪ੍ਰਿੰਸੀਪਲ ਨੂੰ ਇਨਕਾਰ ਕੀਤਾ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਬਿਨਾਂ ਟੋਕਨ ਵਾਲੀ ਬੇਨਤੀ ਨੂੰ ਮਿਲਦਾ ਹੈ `401` | `test_other_principal_is_denied_on_either_replica` |
| ਉਹ ਰੈਪਲਿਕਾ ਬੰਦ ਕਰੋ ਜਿਸ ਨੇ ਹੈਂਡਲ ਬਣਾਇਆ ਸੀ, ਦੂਜੀ 'ਤੇ ਕੰਮ ਜਾਰੀ ਰੱਖੋ, ਇਸਨੂੰ ਮੁੜ ਚਾਲੂ ਕਰੋ, ਅਤੇ ਦੋਵਾਂ 'ਤੇ ਉਹੀ ਸਥਿਤੀ ਪੜ੍ਹੋ; bob ਨੂੰ ਹਾਲੇ ਵੀ ਇਨਕਾਰ ਕੀਤਾ ਜਾਂਦਾ ਹੈ | `test_recycling_a_replica_preserves_authorized_state` |
| ਕਮਿਟ ਤੋਂ ਬਾਅਦ ਹੋਣ ਵਾਲੀ ਕ੍ਰੈਸ਼ ਨੂੰ ਨਵੇਂ JSON-RPC `id` ਅਤੇ ਉਸੇ ਓਪਰੇਸ਼ਨ ਕੁੰਜੀ ਨਾਲ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ, ਬਿਨਾਂ ਕੋਈ ਡੁਪਲੀਕੇਟ ਆਈਟਮ ਬਣਾਏ; ਵੱਖਰੀਆਂ ਦਲੀਲਾਂ ਲਈ ਕੁੰਜੀ ਮੁੜ ਵਰਤਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ ਜਾਂਦਾ ਹੈ | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| ਇੱਕ ਟਰੇਸ ID ਬੈਲੈਂਸਰ ਅਤੇ ਦੋਵਾਂ ਰੈਪਲਿਕਾਵਾਂ ਨੂੰ ਜੋੜਦਾ ਹੈ; ਇੱਕ ਗਲਤ-ਰੂਪ ਵਾਲੀ `traceparent` ਨਵਾਂ ਟਰੇਸ ਸ਼ੁਰੂ ਕਰਦੀ ਹੈ | `test_traceparent_correlates_spans_across_replicas` |
| ਠੰਢੀ ਅਤੇ ਗਰਮ ਲੇਟੈਂਸੀ, ਪ੍ਰਤੀ ਰੈਪਲਿਕਾ ਬੇਨਤੀਆਂ ਅਤੇ ਸਟੋਰ ਓਪਰੇਸ਼ਨਾਂ ਨੂੰ ਮਾਪਿਆ ਜਾਂਦਾ ਹੈ, ਤਿੰਨ ਤਰੀਕਿਆਂ ਨਾਲ ਗਿਣਿਆ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਲੇਬਲ ਵਾਲੇ ਅੰਦਾਜ਼ੇ ਵਿੱਚ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| ਲੂਪਬੈਕ ਤੋਂ ਬਾਹਰ ਬੱਝੀ ਰੈਪਲਿਕਾ ਜਨਤਕ ਫਿਕਸਚਰ ਟੋਕਨਾਂ ਨੂੰ ਰੱਦ ਕਰਦੀ ਹੈ | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

ਆਪਣੀ ਜਾਂਚ ਕਰੋ:

- ਬੈਲੈਂਸਰ ਕਨੈਕਸ਼ਨ ਗਲਤੀ 'ਤੇ ਫੇਲਓਵਰ ਕਿਉਂ ਕਰ ਸਕਦਾ ਹੈ, ਪਰ ਬੇਨਤੀ
  ਭੇਜਣ ਤੋਂ ਬਾਅਦ ਕਿਉਂ ਨਹੀਂ?
- ਜੇ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਵਿੱਚ ਓਪਰੇਸ਼ਨ ਕੁੰਜੀ ਉਹੀ ਰਹਿੰਦੀ ਪਰ
  ਆਈਟਮ ਬਦਲ ਜਾਂਦੀ, ਤਾਂ ਕੀ ਗਲਤ ਹੋ ਸਕਦਾ ਸੀ?
- ਟੇਬਲ ਦੇ ਕਿਹੜੇ ਅੰਕ Azure 'ਤੇ ਬਦਲਣਗੇ, ਅਤੇ ਕਿਹੜੇ
  ਉਹੀ ਰਹਿਣਗੇ?

## ਸਰੋਤ-ਸਬੰਧੀ ਜਾਣਕਾਰੀ

ਨਿਰਧਾਰਨ (2026-07-28):

- [ਸਟੇਟਲੈੱਸਨੈੱਸ](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  ਅਤੇ [`_meta` ਟਰੇਸ ਸੰਦਰਭ](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Streamable HTTP ਟ੍ਰਾਂਸਪੋਰਟ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [ਸਬਸਕ੍ਰਿਪਸ਼ਨਾਂ ਅਤੇ ਰੱਦ ਕਰਨਾ](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python SDK `mcp==2.3.0`
([ਰੀਲੀਜ਼](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, ਅਤੇ `streamable_http_app()` ਨਾਲ
  `stateless_http=True` ਅਤੇ `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` ਕਲਾਇੰਟ ਦਾ `_meta`ਲੈ ਕੇ ਜਾਂਦਾ ਹੈ, ਸਮੇਤ
  `traceparent`: `src/mcp/server/mcpserver/context.py` ਅਤੇ
  `src/mcp/server/context.py`.
- ਨਵਾਂ JSON-RPC `id` ਹਰ ਬੇਨਤੀ ਲਈ: `src/mcp/shared/jsonrpc_dispatcher.py`.
- ਇੱਕ `502` ਬੈਲੈਂਸਰ ਤੋਂ ਇਸ ਤਰ੍ਹਾਂ ਸਾਹਮਣੇ ਆਉਂਦੀ ਹੈ `MCPError` ਕੋਡ ਨਾਲ `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure ਬਾਰੇ, Microsoft Learn 'ਤੇ:

- [ਇਨਗ੍ਰੈੱਸ ਬਾਰੇ ਜਾਣਕਾਰੀ](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [ਸੈਸ਼ਨ ਅਫਿਨਿਟੀ](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  ਅਤੇ [ਵਾਤਾਵਰਣ ਇਨਗ੍ਰੈੱਸ ਸੈਟਿੰਗਾਂ](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [ਸਕੇਲਿੰਗ ਨਿਯਮ ਅਤੇ ਰੈਪਲਿਕਾ ਸੀਮਾਵਾਂ](https://learn.microsoft.com/azure/container-apps/scale-app),
  [ਹੈਲਥ ਪ੍ਰੋਬ](https://learn.microsoft.com/azure/container-apps/health-probes),
  ਅਤੇ [Azure Files ਸਟੋਰੇਜ ਮਾਊਂਟ](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [ਬਿਲਿੰਗ ਅਤੇ ਮੁਫ਼ਤ ਕ੍ਰੈਡਿਟ](https://learn.microsoft.com/azure/container-apps/billing)
  ਅਤੇ [ਬਿਲਟ-ਇਨ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Azure Functions ਟਾਈਮਆਉਟ](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  ਅਤੇ [HTTP ਟ੍ਰਿਗਰ ਸੀਮਾਵਾਂ](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [ਬਜਟ ਬਣਾਓ](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  ਅਤੇ [Log Analytics ਦੀ ਰੋਜ਼ਾਨਾ ਸੀਮਾ](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- ਕੀਮਤਾਂ: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), ਅਤੇ
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

ਕੋਰਸ ਦੇ ਲੇਖਕਾਂ ਨੇ ਕੰਪਾਇਲ ਅਤੇ ਲਿੰਟ ਕੀਤਾ `infra/main.bicep` (Bicep CLI 0.49.2,
ਕੋਈ ਚੇਤਾਵਨੀਆਂ ਨਹੀਂ) ਅਤੇ ਪਾਰਸ ਕੀਤਾ `infra/deploy.ps1` ਬਿਨਾਂ ਗਲਤੀਆਂ ਦੇ। ਜਾਂਚ ਨਹੀਂ ਕੀਤੀ ਗਈ: ਟੈਂਪਲੇਟ ਦੀ ਇੱਕ
ਡਿਪਲੌਇਮੈਂਟ, ਇਮੇਜ ਬਣਾਉਣਾ, ਡਿਪਲੌਇਮੈਂਟ ਸਕ੍ਰਿਪਟ ਚਲਾਉਣਾ,
Azure Files 'ਤੇ SQLite ਲੌਕਿੰਗ, ਬਜਟ ਮਿਟਾਉਣਾ, KQL ਕਵੇਰੀਆਂ, ਅਸਲ ਲਾਗਤ,
ਅਤੇ Container Apps ਜਾਂ Functions ਵੱਲੋਂ ਲੰਬੀ `subscriptions/listen`
ਸਟ੍ਰੀਮ ਨੂੰ ਸੰਭਾਲਣ ਦਾ ਤਰੀਕਾ।

## ਅੱਗੇ ਕੀ

ਵਾਪਸ ਜਾਓ [ਲੈਬ 10, ਡਿਪਲੌਇਮੈਂਟ ਰਣਨੀਤੀਆਂ](../README.md), ਜਾਂ ਪੜ੍ਹੋ
[ਸਟੇਟਲੈੱਸ MCP ਐਪਲੀਕੇਸ਼ਨ ਨੂੰ ਸਕੇਲ ਕਰਨਾ](../../../05-AdvancedTopics/mcp-scaling/README.md)
ਉਤਪਾਦਨ ਲਈ ਪੈਟਰਨਾਂ ਬਾਰੇ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->