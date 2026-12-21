# 在兩個真實副本上執行相同呼叫

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

本選修課延伸 [實驗 10：部署策略](../README.md)。你會啟動
兩個 MCP 伺服器作為獨立的作業系統程序，在它們前面放置一個輪詢代理
並為它們提供一個共用儲存區。然後你會刻意令其中一個伺服器
發生故障，並確認呼叫端沒有察覺。

可以想像成有兩位服務員和一個衣帽架的寄存處。你的領取牌號碼在
衣帽架上，而不是記在某位服務員的腦海中，因此任何一位服務員都可以替你取
外套。服務員仍會核實領取牌是你的。如果一位服務員
去休息，另一位仍會使用同一個衣帽架繼續工作。

本地部分需時 45–60 分鐘。Azure 部分為選做。

## 你將學到的內容

- 為何 2026-07-28 伺服器不需要工作階段黏附，以及甚麼會取而代之。
- 伺服器發出的控制代碼如何持續繫結至建立它的呼叫端，並在
  每個副本上都如此。
- 副本在提交後死亡時如何安全重試：新的 JSON-RPC
  `id`請求、相同的應用程式操作鍵，而且不會重複產生副作用。
- 如何透過 W3C `traceparent` 標頭 `_meta` 讓你關聯不同
  副本中的跨度。
- 如何量度冷啟動和暖啟動延遲、每個副本的呼叫次數及儲存區
  操作次數，然後將次數轉換為成本 <em>估算</em>.
- 為何長時間 `subscriptions/listen` 串流與無伺服器時間限制會互相
  衝突。

## 先決條件

- 完成 [無狀態請求和明確控制代碼](../../../03-GettingStarted/17-stateless-core/README.md).
  本實驗會將其程序內副本移至真實程序中。
- 閱讀 [訂閱和變更事件](../../../03-GettingStarted/19-subscriptions/README.md)
  以了解本實驗稍後的對照表。
- CPython 3.13.17 (課程指定版本) 和 `mcp==2.3.0`。記錄的執行
  使用 Windows 上的 CPython 3.13.14。
- 本地部分不需要 Docker、雲端帳戶、模型 API 或認證資料。

## 測試環境如何組合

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

| 檔案 | 作用 |
| --- | --- |
| `server.py` | 一個副本。無狀態 Streamable HTTP `MCPServer` JSON 回應。工具 `create_basket`, `add_item`，以及 `view_basket`將 bearer token 對應至主體，加入 `x-replica` 及 `x-replica-pid` 回應標頭，並公開 `/healthz`. |
| `balancer.py` | 小型輪詢反向代理。它不會將呼叫端固定至某個副本。如果無法連線，便會嘗試下一個副本。如果副本在送出請求後死亡，它會傳回 `502` ，並附上 `x-upstream-error: after-send`，因為它無法確定工具是否已提交。 |
| `fleet.py` | 在暫時性的 loopback 連接埠上啟動兩個副本和負載平衡器，等待 `/healthz` 在期限內完成，並終止或重新啟動副本。 |
| `client.py` | 執行情境，記錄每個請求由哪個副本處理、安全地重試，並列印量度結果。 |
| `cost_estimate.py` | 將量度次數轉換為附有標示的成本估算。 |
| `test_two_replicas.py` | 七個證明不變條件的測試。 |
| `Dockerfile`, `../infra/` | 選做的 Azure Container Apps 部署。課程作者未有執行。 |

負載平衡器是獨立程序，而非用戶端一側的輪詢機制。用戶端一側的
迴圈可以自行選取副本，但這樣用戶端便會知道副本的存在，而這正是
真正的負載平衡器會隱藏的資訊。使用代理時，
用戶端只會看到一個 URL，就像在 Azure 中一樣。

## 執行

在儲存庫根目錄執行：

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

在 macOS 或 Linux 上，使用 `python3` 如果 `python` 不在你的 PATH 中。

### 預期輸出

程序 ID、連接埠、追蹤 ID 和計時每次執行都不同。副本
的順序可能會由 `B`開始。以下是一次記錄執行的結果：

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

每個 `[A#9:502 -> B#10:200]` 記錄列出副本、JSON-RPC `id`呼叫，以及
每次嘗試的 HTTP 狀態。Windows 中遭終止程序的結束代碼為
`1`。結束代碼 `70` 來自測試掛勾：它會在副本
提交後令其崩潰。

## 為何不需要工作階段黏附

規格將 MCP 定義為無狀態協定。在
[無狀態性](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
伺服器 <strong>不應</strong> 要求用戶端重用相同連線或
跨請求的程序狀態 <strong>必須</strong> 由用戶端在每個請求中傳遞的明確
識別碼引用。
[Streamable HTTP 傳輸](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
移除了協定層級的工作階段，因此沒有 `Mcp-Session-Id` 可供路由依據的資料。

因此，你的程式碼只需處理兩件事：

1. **將狀態保存在程序之外.** 兩個副本都開啟同一個 SQLite 檔案。
   每次工具呼叫都會開啟自己的短交易，而寫入會使用
   `BEGIN IMMEDIATE`，因此兩個程序永遠不會交錯執行未完成的寫入。
2. **授權控制代碼的每次使用.** `create_basket` 會傳回一個
   難以預測的 `basket_id`，而儲存區會記錄擁有它的主體。
   它。 `view_basket` 及 `add_item` 會查找購物籃 <em>和</em> 擁有者。bob
   會收到相同的 `Basket unavailable` 答覆，無論是查詢他人的購物籃，還是查詢一個
   不存在的購物籃，因此錯誤不會確認控制代碼是否
   真實存在。

由於兩項工作都由程式碼和資料負責，Azure Container Apps 中的
[工作階段黏附](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
保持預設設定， `none`.

## 回收副本並保留狀態

`fleet.kill("A")` 會結束副本 A 的程序。負載平衡器的連線嘗試
失敗，因此它會將請求傳送至 B，由 B 從儲存區讀取購物籃。
`fleet.restart("A")` 會以新的程序 ID 和新的
連接埠啟動新程序，並通知負載平衡器新位址。重新啟動的 A 隨後會處理一個
從未見過建立過程的購物籃。這就是橫向擴展的特性：沒有副本
擁有任何資料。

## 重試而不重複產生副作用

最危險的故障情況是副本已提交，卻在
回覆之前死亡。測試掛勾會對 `cheese` 呼叫完全執行此操作：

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

兩項規則令重試安全：

- **每次嘗試都使用新的 JSON-RPC `id` 請求 ID.** 請求 ID `id` 只會將回應與其請求配對。
  規格要求它與傳送端仍在等待的任何請求都不同，而且它不會說明工作
  是否已經發生。SDK 會為每次嘗試分配新的
  請求 ID，因此不要 `id` 使用
  請求 ID `id` 偵測重複項。
- **相同意圖使用相同操作鍵.** `add_item` 而且
  `create_basket` 要求提供一個 `operation_key`操作鍵。儲存區會按
  主體儲存每個鍵，以及參數指紋和結果，並與變更在同一個
  交易中。使用相同參數重複呼叫時，會傳回
  已儲存的結果及 `replayed: true`。如果重複呼叫時使用 <em>不同</em> 參數，則會以
  拒絕。 `Operation key already used for a different request`.

`client.py` 只會重試唯讀工具，或附有操作鍵的呼叫。
鍵和購物籃都會過期，因此儲存區大小有上限。

## 跨副本關聯追蹤

規格保留了 `traceparent`, `tracestate`欄位，並 `baggage` 用於 W3C Trace Context 的鍵。
在 [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
中 `client.py` 會為整個操作傳送一個追蹤 ID，並為每次嘗試使用新的跨度 ID： `cheese`
。

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

負載平衡器會記錄它轉送的追蹤 ID，而每個副本都會寫入一行 JSON
`tool_call` 日誌，包含 `trace_id`, `parent_span_id`, `jsonrpc_id`，以及
`operation_key`。在預期輸出中，副本 A 記錄了已提交的
嘗試，而副本 B 記錄了重播，兩者都使用追蹤 ID
`ba68082fee58d280957fa593d06a6a0d`。搜尋該 ID，即可取得兩個跨度。
格式錯誤的 `traceparent` 會被忽略，而副本會開始新的追蹤。

本實驗會寫入日誌行，而非匯出 OpenTelemetry spans，因此你
可以在沒有收集器的情況下閱讀。欄位名稱與
匯出器會傳送的內容一致。

## 量度延遲、呼叫次數和儲存區操作

延遲表格每個副本 <em>程序</em>, 都有一列，因此重新啟動的副本
會有新的一列：

- **啟動時間（毫秒）**: 從啟動程序到健康狀態的 `/healthz`.
- **冷啟動時間（毫秒）**: 該程序處理的第一個 MCP 請求。
- **暖啟動 p50（毫秒）**: 其餘請求的中位數。
- <strong>請求數</strong> 和 <strong>儲存區操作數</strong>: 由用戶端、每個
  副本的 `/stats` 路由，以及日誌行計算。測試會檢查這
  三者是否一致。

這些是在同一部機器上透過 loopback 量度的結果。它們顯示時間花在哪裏，
例如直譯器啟動，但並不代表雲端延遲。測試檢查的是
不變條件，而非時間門檻：兩個副本都曾處理請求，而且狀態得以保留。

## 根據量度結果估算成本

`cost_estimate.py` 是一項 <strong>估算</strong>, ，並標明屬於工程實務。它
並非帳單、價目表或協定要求：

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

課程不會附上價格，因為價格會變動並取決於地區和
貨幣。複製 `prices.example.json` 至 `prices.json`，填入連結的 Azure 定價頁面上的單位
價格，然後執行：

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

此估算使用與 `infra/main.bicep`相符的 vCPU 和記憶體大小。它
不會扣除每月免費額度，因為該額度由訂閱中的所有
應用程式共用。繁忙應用程式採用線性擴展會高估運算成本，而在
維持閒置副本運作時則會低估成本，因此請將估算結果 `minReplicas` 與實際數字比較
（如果你有部署）。

## 長時間串流與託管限制

短工具呼叫幾乎適用於任何主機。 `subscriptions/listen` 串流則
不同：它是一個回應持續保持開啟的請求。

| 問題 | `subscriptions/listen` (協定) | Azure Container Apps | Azure Functions，HTTP 觸發程序 |
| --- | --- | --- | --- |
| 一個請求最長可持續多久？ | 協定沒有上限。串流會保持開啟，直至用戶端取消、伺服器結束，或傳輸連線關閉。 | Ingress [請求逾時為 240 秒](https://learn.microsoft.com/azure/container-apps/ingress-overview)。Premium ingress（在按使用量收費的專用工作負載設定檔上執行）會增加 [4–30 分鐘的閒置請求逾時](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (預設為 4 分鐘). | HTTP 觸發的函式必須在 [230 秒](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) 內回應，適用於所有方案。之後呼叫端會收到 `502` 逾時回應，即使函式仍在執行。 |
| 獨立執行限制 | 無。 | 每個請求沒有 ingress 以外的限制。副本會一直執行，直至縮減為止。 | 函式逾時：Consumption 預設 5 分鐘，最長 10 分鐘。Flex Consumption、Premium 和 Dedicated：預設 30 分鐘。 |
| 串流意外結束時會發生甚麼事？ | 傳輸 [連線會關閉，而不會提供完成結果](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation)。用戶端可重新連線，必須再次傳送 `subscriptions/listen` 請求，並應取得目前狀態，因為錯過的通知不會重播。 | 適用相同的協定規則。縮減或新修訂版本也可能結束開啟中的串流。 | 適用相同的協定規則，但更常遇到。 |
| 是否適合本實驗 | 不使用。本實驗的工具都是短呼叫。 | 適合短呼叫。長串流需要能重新連線並重新取得資料的用戶端。 | 短呼叫適用。長時間監聽串流不符合 HTTP 限制。 |

託管限制是平台事實。是否接受頻繁重新連線屬於
工程實務，而非協定要求。240 秒的
Container Apps 限制會否截斷持續傳送事件的串流，尚未在
此處驗證。依賴此功能前，請在自己的部署中測試。

## 選做：以有限預算部署至 Azure Container Apps

> [!IMPORTANT]
> **未經驗證的部署.** 課程作者已使用 Bicep CLI 0.49.2 編譯並 lint 檢查
> `infra/main.bicep` ，但沒有建置映像或
> 部署它。以下步驟會建立可收費的資源：一個基本
> 容器登錄、儲存體帳戶、Log Analytics 工作區，以及一個
> 容器應用程式。預算會發出警示，但不會停止支出，而成本
> 資料可能延遲 8–24 小時。完成後請刪除所有資源。

`infra/main.bicep` 令部署保持精簡：

- `minReplicas: 0` 預設情況下，讓應用程式 [縮減至零](https://learn.microsoft.com/azure/container-apps/scale-app)
  閒置時不會產生使用費用。
- `maxReplicas: 2`，這是範本允許的上限。
- 工作階段親和性 `none`、單一修訂版本模式，以及每個
  副本配備 0.25 個 vCPU 和 0.5 GiB 記憶體。
- Log Analytics 每日擷取上限及 30 天保留期。
- 每月預算，當實際成本達 50% 和 90%，以及預測成本達 100% 時發出警示。
  預測成本。
- 使用受控識別提取映像，並將隨機持有人權杖作為
  秘密傳遞。伺服器在迴路本機以外的位址啟動時，若使用公開範例
  權杖便會拒絕啟動。

> [!WARNING]
> 範本會從 Azure Files 檔案共用掛載 SQLite 檔案。這令
> 本練習只涉及一個活動元件，但在網絡檔案系統上使用 SQLite
> 只適合低併發情況，根據
> [SQLite 自己的指引](https://www.sqlite.org/useovernet.html)。對於實際
> 流量，請將相同的儲存區合約放在受控資料庫中。

使用 PowerShell 7 和 Azure CLI 進行部署。 `az acr build` 會在
Azure 中建置映像，因此你不需要 Docker：

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

指令碼會列印 MCP URL，並在你的 PowerShell 工作階段中設定 `TWO_REPLICAS_TOKEN` 及
`TWO_REPLICAS_BOB_TOKEN` ，而不會列印其值。

如要測量兩個已預熱副本，請只在測量期間提高最低副本數：

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

如要測量冷啟動，請等候應用程式縮減至零。縮減
會在冷卻時間後發生，因此請使用
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
然後再次執行用戶端。第一個要求會包括副本啟動時間。

副本名稱取自 `CONTAINER_APP_REPLICA_NAME` 環境變數。
儲存區操作和追蹤關聯資訊來自
[Log Analytics 中的主控台記錄](https://learn.microsoft.com/azure/container-apps/log-monitoring):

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

在 Azure 入口網站查看實際成本：開啟 <strong>成本管理</strong> > **成本
分析<strong>, 將範圍設為你的資源群組，並按 </strong>計量**, 分組，然後使用
每日粒度。將結果與你的 `cost_estimate.py` 輸出比較，並調整
你的假設。請預留一天讓資料送達。

刪除所有資源：

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

第二個命令會在刪除完成時列印 `false` 。

## 驗證

從 `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

預期結果： `7 passed`。每項測試都會啟動自己的一對副本，因此
整套測試需時一至兩分鐘。加入 `-s` 以查看延遲表格。

| 準則 | 測試 |
| --- | --- |
| 呼叫會在兩個程序之間交替進行，而在一個副本上取得的控制代碼，可在另一個副本上使用，無需工作階段標頭 | `test_calls_alternate_and_handle_works_on_both_replicas` |
| 另一個主體在兩個副本上都會被拒絕，而沒有權杖的要求會收到 `401` | `test_other_principal_is_denied_on_either_replica` |
| 終止建立控制代碼的副本，在另一個副本上繼續操作，重新啟動該副本，並在兩者上讀取相同狀態；bob 仍會被拒絕 | `test_recycling_a_replica_preserves_authorized_state` |
| 提交後發生的崩潰會以新的 JSON-RPC `id` 和相同的操作鍵重試，不會新增重複項目；若以不同引數重用該鍵，則會遭拒 | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| 一個追蹤 ID 會連結負載平衡器和兩個副本；格式錯誤的 `traceparent` 會開始新的追蹤 | `test_traceparent_correlates_spans_across_replicas` |
| 會測量冷啟動和暖啟動延遲、每個副本的要求數，以及儲存區操作；這些數據會以三種方式計算，並用於產生附有標籤的估算 | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| 綁定至迴路本機以外位址的副本會拒絕公開範例權杖 | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

測試一下自己：

- 為甚麼負載平衡器可以在連線錯誤時進行容錯移轉，但在已
  傳送要求後卻不可以？
- 如果重試時重用操作鍵，但更改了
  項目，會出現甚麼問題？
- 表格中的哪些數值在 Azure 上會改變，哪些會
  保持不變？

## 來源出處

規格 (2026-07-28):

- [無狀態](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  及 [`_meta` 追蹤內容](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [可串流 HTTP 傳輸](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [訂閱及取消](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python SDK `mcp==2.3.0`
([版本](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`，以及 `streamable_http_app()` 使用
  `stateless_http=True` 和 `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` 會攜帶用戶端的 `_meta`，包括
  `traceparent`: `src/mcp/server/mcpserver/context.py` 和
  `src/mcp/server/context.py`.
- 每個要求都會有新的 JSON-RPC `id` ： `src/mcp/shared/jsonrpc_dispatcher.py`.
- 負載平衡器傳回的 `502` 會顯示為 `MCPError` ，錯誤碼為 `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure 資料，來源：Microsoft Learn：

- [輸入概覽](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [工作階段親和性](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  及 [環境輸入設定](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [縮放規則和副本限制](https://learn.microsoft.com/azure/container-apps/scale-app),
  [健康狀態探查](https://learn.microsoft.com/azure/container-apps/health-probes),
  及 [Azure Files 儲存體掛載](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [帳單及免費額度](https://learn.microsoft.com/azure/container-apps/billing)
  及 [內建環境變數](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Azure Functions 逾時](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  及 [HTTP 觸發程序限制](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [建立預算](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  及 [Log Analytics 每日上限](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- 價格： [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/)及
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

課程作者使用 `infra/main.bicep` (Bicep CLI 0.49.2，編譯並檢查了
沒有警告) 並解析了 `infra/deploy.ps1` 沒有錯誤。未經驗證的項目包括：
範本部署、映像建置、部署指令碼執行、
Azure Files 上的 SQLite 鎖定、預算刪除、KQL 查詢、實際成本，
以及 Container Apps 或 Functions 如何處理長時間 `subscriptions/listen`
串流。

## 接下來

返回 [實驗室 10：部署策略](../README.md)，或閱讀
[擴展無狀態 MCP 應用程式](../../../05-AdvancedTopics/mcp-scaling/README.md)
以了解適用於正式環境的模式。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->