# 在兩個實際副本上執行相同呼叫

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

本選修課程延伸 [實驗 10：部署策略](../README.md)。你會啟動
兩個 MCP 伺服器，做為獨立的作業系統程序，並在它們前方
放置輪詢代理伺服器，讓它們共用同一個存放區。接著，你會刻意讓其中一個
伺服器故障，並確認呼叫端不會察覺。

想像有兩位服務人員和一個衣帽架的寄物處。你的號碼牌放在
架子上，而不是某位服務人員的記憶裡，因此任何一位服務人員都能取回你的
外套。服務人員仍會確認號碼牌屬於你。如果其中一位服務人員
去休息，另一位就會繼續使用同一個衣帽架工作。

本機部分需預留 45–60 分鐘。Azure 部分為選修。

## 你將學到

- 為什麼 2026-07-28 版伺服器不需要工作階段親和性，以及取而代之的做法。
- 伺服器發出的控制代碼如何在每個副本上持續繫結至建立它的呼叫端。
  。
- 副本在提交後死亡時，如何安全地重試：使用新的 JSON-RPC
  `id`、相同的應用程式操作索引鍵，且不會產生重複的副作用。
- 如何使用 W3C `traceparent` ， `_meta` 將不同
  副本的追蹤跨度串接起來。
- 如何測量冷啟動和暖啟動延遲、每個副本的呼叫次數及存放區
  作業，再將計數轉換為成本 <em>估算</em>.
- 為什麼長時間 `subscriptions/listen` 串流與無伺服器時間限制會互相牴觸，並
  各有不同的考量。

## 先決條件

- 完成 [無狀態請求與明確控制代碼](../../../03-GettingStarted/17-stateless-core/README.md).
  這個實驗會將其程序內副本移至實際程序中。
- 閱讀 [訂閱與變更事件](../../../03-GettingStarted/19-subscriptions/README.md)
  了解本實驗稍後對照表中的差異。
- CPython 3.13.17 (（課程指定版本）) 以及 `mcp==2.3.0`。以下記錄的執行
  使用 Windows 上的 CPython 3.13.14。
- 本機部分不需要 Docker、雲端帳戶、模型 API 或認證資料。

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

| 檔案 | 用途 |
| --- | --- |
| `server.py` | 單一副本。無狀態 Streamable HTTP `MCPServer` 搭配 JSON 回應。工具 `create_basket`, `add_item`、以及 `view_basket`。將持有人權杖對應至主體、新增 `x-replica` 和 `x-replica-pid` 回應標頭，並公開 `/healthz`. |
| `balancer.py` | 小型輪詢反向代理伺服器。它絕不會將呼叫端固定到特定副本。如果無法連線，便會嘗試下一個副本。如果請求已送出後副本死亡，代理伺服器會傳回 `502` 及 `x-upstream-error: after-send`，因為它無法判斷工具是否已完成提交。 |
| `fleet.py` | 在暫用的迴路介面連接埠上啟動兩個副本和負載平衡器，並等待 `/healthz` 在期限內完成，然後終止或重新啟動副本。 |
| `client.py` | 執行情境、記錄每個請求由哪個副本處理、安全地重試，並列印測量結果。 |
| `cost_estimate.py` | 將測量到的計數轉換為標示清楚的成本估算。 |
| `test_two_replicas.py` | 七個用來證明不變條件的測試。 |
| `Dockerfile`, `../infra/` | 選用的 Azure Container Apps 部署。課程作者未執行此部署。 |

負載平衡器是獨立程序，而不是用戶端端的輪詢機制。用戶端
端的迴圈也可以自行選擇副本，但這樣用戶端就會知道副本的存在，
而這正是實際負載平衡器會隱藏的資訊。使用代理伺服器時，
用戶端只會看到一個 URL，就像在 Azure 中一樣。

## 執行

在存放庫根目錄執行：

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

在 macOS 或 Linux 上，請使用 `python3` （如果） `python` 不在你的路徑中。

### 預期輸出

程序 ID、連接埠、追蹤 ID 和計時結果每次執行都不同。副本
的順序可能會以 `B`開頭。以下是記錄的一次執行結果：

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

每條 `[A#9:502 -> B#10:200]` 執行軌跡都會列出副本、JSON-RPC `id`以及
每次嘗試的 HTTP 狀態。Windows 上遭終止程序的結束代碼是
`1`。結束代碼 `70` 來自測試掛鉤；它會在副本
提交後將其當機。

## 為什麼不需要工作階段親和性

此規格將 MCP 定義為無狀態通訊協定。在
[無狀態性](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
伺服器 <strong>不應</strong> 要求用戶端重複使用相同連線或
程序，而跨越多個請求的狀態 <strong>必須</strong> 以明確的
識別碼表示，且用戶端每次請求都會傳入該識別碼。
[Streamable HTTP 傳輸](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
移除了通訊協定層級的工作階段，因此沒有 `Mcp-Session-Id` 可供路由依據的工作階段。

因此，你的程式碼只需處理兩件事：

1. **將狀態保存在程序之外.** 兩個副本都會開啟相同的 SQLite 檔案。
   每次工具呼叫都會開啟自己的短暫交易，寫入時使用
   `BEGIN IMMEDIATE`，因此兩個程序不會交錯執行而只完成一半的寫入。
2. **每次使用控制代碼時都進行授權.** `create_basket` 會傳回一個
   難以預測的 `basket_id`，而存放區會記錄擁有
   該控制代碼的主體。 `view_basket` 和 `add_item` 查詢購物籃 <em>及</em> 其擁有者。bob
   對他人購物籃的查詢會得到與查詢不存在的 `Basket unavailable` 購物籃相同的
   回應，因此錯誤不會透露該控制代碼是否
   真實存在。

由於這兩項工作都在程式碼和資料中處理，Azure Container Apps 的
[工作階段親和性](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
維持預設值即可， `none`.

## 重新啟動副本並保留狀態

`fleet.kill("A")` 會結束副本 A 的程序。負載平衡器的連線嘗試
失敗，因此它會將請求傳送給 B，由 B 從存放區讀取購物籃。
`fleet.restart("A")` 會以新的程序 ID 和新的
連接埠啟動新程序，並將新位址通知負載平衡器。重新啟動的 A 接著會處理一個
它從未見過建立過程的購物籃。這就是水平擴展的特性：沒有副本
擁有任何狀態。

## 安全重試且不產生重複副作用

危險的故障情況是副本已提交，但在傳回
回應前就死亡。測試掛鉤會讓 `cheese` 呼叫發生這種情況：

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

兩項規則可確保重試安全：

- **每次嘗試都使用新的 JSON-RPC `id` 識別碼.** 識別碼 `id` 只會將回應與其請求配對。規格要求識別碼必須與傳送端仍在等待的任何請求不同，
  但不會說明工作是否
  已經完成。SDK 會為每次嘗試配置新的
  識別碼， `id` 因此不要
  使用 `id` 識別碼來偵測重複請求。
- **相同意圖使用相同操作索引鍵.** `add_item` ，並
  `create_basket` 要求必須有一個 `operation_key`操作索引鍵。存放區會為每個主體分別儲存每個索引鍵，並在同一
  筆交易中一併儲存參數指紋和結果。使用相同參數重複呼叫時，會傳回
  已儲存的結果，並附上
  。使用 `replayed: true`不同 *參數重複呼叫時，則會* 以
  拒絕。 `Operation key already used for a different request`.

`client.py` 只會重試唯讀工具，或帶有操作索引鍵的呼叫。
索引鍵和購物籃都有到期時間，因此存放區大小會受到限制。

## 跨副本關聯追蹤

此規格保留 `traceparent`, `tracestate`和 `baggage` 索引鍵
於 [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
W3C Trace Context 使用。 `client.py` 會為整個 `cheese`
操作傳送一個追蹤 ID，並為每次嘗試建立新的跨度 ID：

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

負載平衡器會記錄它轉送的追蹤 ID，而每個副本都會寫入一行 JSON
`tool_call` 記錄，包含 `trace_id`, `parent_span_id`, `jsonrpc_id`，以及
`operation_key`。在預期輸出中，副本 A 記錄了已提交的
嘗試，副本 B 則記錄了重播，兩者都使用追蹤 ID
`ba68082fee58d280957fa593d06a6a0d`。搜尋這個 ID，就能找到這兩個跨度。
格式錯誤的 `traceparent` 會被忽略，而副本會開始新的追蹤。

本實驗寫入的是記錄行，而不是匯出的 OpenTelemetry 跨度，因此你
無須使用收集器就能讀取。欄位名稱與
匯出器傳送的名稱一致。

## 測量延遲、呼叫和存放區作業

延遲表格每個副本程序 *各有一列，*, 因此重新啟動的副本
會新增一列：

- **啟動時間（毫秒）**: 從產生程序到程序健康可用所需的時間。 `/healthz`.
- **冷啟動時間（毫秒）**: 該程序處理的第一個 MCP 請求。
- **暖啟動 p50（毫秒）**: 其餘請求時間的中位數。
- <strong>請求數</strong> 和 <strong>存放區作業數</strong>: 由用戶端、每個副本的
  路由， `/stats` 以及記錄行計數。測試會檢查這
  三者是否一致。

這些是同一部電腦上的迴路介面測量結果。它們顯示時間花在哪裡，
例如直譯器啟動，但並不代表雲端延遲。測試檢查的是不變條件，
而非計時門檻：兩個副本都處理過請求，且狀態得以保留。

## 根據測量結果估算成本

`cost_estimate.py` 是依照工程實務標示的 <strong>估算值</strong>, 。它
不是帳單、價目表，也不是通訊協定要求：

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

課程不會附上價格，因為價格會變動，也取決於區域和
幣別。複製 `prices.example.json` 到 `prices.json`，填入單位
價格（可從連結的 Azure 定價頁面查詢），然後執行：

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

此估算採用與 `infra/main.bicep`相符的 vCPU 和記憶體大小。它
不會扣除每月免費額度，因為該額度由訂用帳戶中的所有
應用程式共用。對繁忙的應用程式而言，線性擴展會高估運算成本；而
若 `minReplicas` 讓閒置副本持續執行，則會低估成本，因此部署後請將估算
與實際數字比較。

## 長時間串流與託管限制

短時間工具呼叫幾乎適用於任何主機。 `subscriptions/listen` 串流則
不同：它是單一請求，其回應會持續開啟。

| 問題 | `subscriptions/listen` (通訊協定) | Azure Container Apps | Azure Functions，HTTP 觸發程序 |
| --- | --- | --- | --- |
| 單一請求可以持續多久？ | 通訊協定沒有最長時間限制。串流會持續開啟，直到用戶端取消、伺服器結束，或傳輸連線關閉。 | 輸入 [請求逾時為 240 秒](https://learn.microsoft.com/azure/container-apps/ingress-overview)。進階輸入（在計費的專用工作負載設定檔上執行）會將 [閒置請求逾時延長至 4–30 分鐘](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (（預設為 4 分鐘）。). | HTTP 觸發的函式必須在 [230 秒](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) 內回應，適用於所有方案。逾時後，呼叫端會收到 `502` 逾時回應，而函式仍會繼續執行。 |
| 獨立的執行時間限制 | 無。 | 每個請求都沒有超出輸入的限制。副本會持續執行，直到縮減為止。 | 函式逾時：Consumption 方案預設為 5 分鐘，最長 10 分鐘。Flex Consumption、Premium 和 Dedicated 方案預設為 30 分鐘。 |
| 串流意外結束時會發生什麼事？ | 傳輸 [會在沒有完成結果的情況下關閉](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation)。用戶端可能會重新連線，必須再次傳送 `subscriptions/listen` ，並應取得目前狀態，因為錯過的通知不會重播。 | 通訊協定規則相同。縮減或建立新修訂版本也可能結束開啟中的串流。 | 通訊協定規則相同，但更常遇到此情況。 |
| 是否適合本實驗 | 未使用。本實驗的工具都是短時間呼叫。 | 適合短時間呼叫。長時間串流需要具備重新連線並重新取得資料功能的用戶端。 | 適合短時間呼叫。長時間監聽串流不符合 HTTP 限制。 |

託管限制是平台特性。是否接受頻繁重新連線屬於
工程實務，而非通訊協定要求。持續傳送事件的串流是否會遭到 240 秒的
Container Apps 限制中斷，尚未在
此處驗證。依賴此行為前，請先在自己的部署環境中測試。

## 選用：以有限預算部署至 Azure Container Apps

> [!IMPORTANT]
> **未驗證的部署.** 課程作者使用 Bicep CLI 0.49.2 編譯並執行 lint 檢查
> `infra/main.bicep` ，但未建置映像檔，也未
> 部署它。這些步驟會建立需要付費的資源：Basic
> 容器登錄、儲存體帳戶、Log Analytics 工作區，以及
> 容器應用程式。預算會傳送警示，但不會停止支出，而且成本
> 資料可能延遲 8–24 小時。完成後請刪除所有資源。

`infra/main.bicep` 讓部署規模維持精簡：

- `minReplicas: 0` 預設為零，因此應用程式 [會縮減至零](https://learn.microsoft.com/azure/container-apps/scale-app)
  閒置時不會產生使用費。
- `maxReplicas: 2`，這是範本允許的上限。
- 工作階段親和性 `none`、單一修訂模式，以及每個
  複本 0.25 個 vCPU 和 0.5 GiB。
- 設定 Log Analytics 每日擷取上限和 30 天的保留期限。
- 設定每月預算，並在實際成本達到 50% 和 90%，以及預測成本達到 100% 時發出警示。
  的預測成本。
- 使用受控識別提取映像，並將隨機 Bearer 權杖作為
  秘密傳遞。伺服器若在迴送位址以外的位置啟動，且使用公開的測試
  權杖，就會拒絕啟動。

> [!WARNING]
> 範本會從 Azure Files 共用掛接 SQLite 檔案。這讓
> 這個練習只涉及一個會變動的元件，但在網路檔案系統上使用 SQLite
> 僅適用於低併發情境，依照
> [SQLite 自己的使用指引](https://www.sqlite.org/useovernet.html)。若要處理實際
> 流量，請將相同的儲存區合約放入受控資料庫。

使用 PowerShell 7 和 Azure CLI 進行部署。 `az acr build` 會在
Azure 中建置映像，因此不需要 Docker：

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

指令碼會列印 MCP URL，並在你的 PowerShell 工作階段中設定 `TWO_REPLICAS_TOKEN` 和
`TWO_REPLICAS_BOB_TOKEN` ，但不會列印其值。

若要測量兩個暖機複本，請只在測量期間提高最低複本數：

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

若要測量冷啟動，請等候應用程式縮減至零。縮減
會在冷卻時間後發生，因此請使用
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
確認。接著再次執行用戶端。第一次請求會包含複本啟動時間。

複本名稱來自 `CONTAINER_APP_REPLICA_NAME` 環境變數。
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

在 Azure 入口網站中測量實際成本：開啟 <strong>成本管理</strong> > **成本
分析<strong>, 將範圍設為你的資源群組，並依 </strong>計量**, 分組，然後使用
每日粒度。將結果與你的 `cost_estimate.py` 輸出比較，並調整
假設。請預留一天讓資料送達。

刪除所有資源：

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

第二個命令會在刪除完成時 `false` 列印

## 驗證

從 `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

執行測試。預期結果： `7 passed`。每項測試都會啟動自己的一對複本，因此
整套測試需要一兩分鐘。加入 `-s` 即可查看延遲表格。

| 評估標準 | 測試 |
| --- | --- |
| 呼叫會在兩個處理程序之間交替進行；來自其中一個複本的控制代碼，可在另一個複本上使用，且不需要工作階段標頭 | `test_calls_alternate_and_handle_works_on_both_replicas` |
| 另一個主體在兩個複本上都會遭到拒絕，而沒有權杖的請求會收到 `401` | `test_other_principal_is_denied_on_either_replica` |
| 終止建立控制代碼的複本，在另一個複本上繼續操作，再重新啟動它，並在兩者上讀取相同狀態；bob 仍會遭到拒絕 | `test_recycling_a_replica_preserves_authorized_state` |
| 提交後發生當機時，會使用新的 JSON-RPC `id` 和相同的操作索引鍵重試，且不會產生重複項目；若使用不同引數重用索引鍵，則會遭到拒絕 | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| 一個追蹤 ID 會連結負載平衡器和兩個複本；格式錯誤的 `traceparent` 會啟動新的追蹤 | `test_traceparent_correlates_spans_across_replicas` |
| 測量冷啟動和暖機延遲、每個複本的請求數，以及儲存區操作；以三種方式計數，並提供給有標籤的估算值 | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| 綁定位址超出迴送位址範圍的複本，會拒絕公開的測試權杖 | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

自我檢查：

- 為什麼負載平衡器可以在連線錯誤時進行容錯移轉，卻不能在已經
  送出請求後才進行？
- 如果重試時沿用操作索引鍵，卻變更
  項目，會發生什麼問題？
- 表格中的哪些數值會在 Azure 上改變，哪些則會
  維持不變？

## 來源出處

規格 (2026-07-28):

- [無狀態性](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  和 [`_meta` 追蹤內容](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [可串流 HTTP 傳輸](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [訂閱與取消](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python SDK `mcp==2.3.0`
([發行版本](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`，以及 `streamable_http_app()` 搭配
  `stateless_http=True` 和 `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` 會攜帶用戶端的 `_meta`，包括
  `traceparent`: `src/mcp/server/mcpserver/context.py` 和
  `src/mcp/server/context.py`.
- 每個請求都會有新的 JSON-RPC `id` ： `src/mcp/shared/jsonrpc_dispatcher.py`.
- 負載平衡器傳回的 `502` 錯誤會顯示為 `MCPError` ，代碼為 `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure 資訊，請參閱 Microsoft Learn：

- [輸入概觀](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [工作階段親和性](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  以及 [環境輸入設定](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [縮放規則和複本限制](https://learn.microsoft.com/azure/container-apps/scale-app),
  [健康狀態探查](https://learn.microsoft.com/azure/container-apps/health-probes),
  以及 [Azure Files 儲存體掛接](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [計費與免費額度](https://learn.microsoft.com/azure/container-apps/billing)
  以及 [內建環境變數](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Azure Functions 逾時](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  以及 [HTTP 觸發程序限制](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [建立預算](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  以及 [Log Analytics 每日上限](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- 價格： [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/)和
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

課程作者使用 `infra/main.bicep` (Bicep CLI 0.49.2 編譯並執行程式碼檢查，
沒有警告) ，並解析 `infra/deploy.ps1` 而沒有錯誤。未經驗證的項目：
範本部署、映像建置、部署指令碼執行、
Azure Files 上的 SQLite 鎖定、預算刪除、KQL 查詢、實際成本，
以及 Container Apps 或 Functions 如何處理長時間的 `subscriptions/listen`
串流。

## 接下來

返回 [實驗 10：部署策略](../README.md)，或閱讀
[擴展無狀態 MCP 應用程式](../../../05-AdvancedTopics/mcp-scaling/README.md)
了解正式環境模式。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->