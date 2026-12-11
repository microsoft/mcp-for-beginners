# 在兩個實際副本上執行相同的呼叫

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

本選修課程延伸 [實驗 10：部署策略](../README.md)。您會啟動
兩個分開的作業系統程序，分別執行 MCP 伺服器，並在它們前面
放置一個輪詢代理，讓兩者使用同一個共用儲存區。接著，您會刻意
讓其中一個伺服器故障，並確認呼叫端不會察覺。

想像有一間寄物處，裡面有兩位服務人員和一個置物架。您的寄物牌號碼在
架上，而不是記在某位服務人員的腦中，因此任一位服務人員都能取出您的
外套。服務人員仍會確認寄物牌是您的。如果一位服務人員
暫時離開，另一位仍可使用同一個置物架繼續服務。

本機部分請預留 45–60 分鐘。Azure 部分為選做。

## 您將學到什麼

- 為什麼 2026-07-28 版伺服器不需要工作階段黏著性，以及取而代之的是什麼。
- 由伺服器發出的控制代碼，如何在
  每個副本上持續綁定至建立它的呼叫端。
- 副本在提交後故障時，如何安全重試：使用新的 JSON-RPC
  `id`、相同的應用程式作業索引鍵，而且不會重複產生副作用。
- W3C `traceparent` 中的 `_meta` 如何讓您串接來自不同
  副本的追蹤跨度。
- 如何測量冷啟動與暖機延遲、每個副本的呼叫次數和儲存區
  作業，然後將這些數量換算成成本 <em>估算</em>.
- 為什麼長時間 `subscriptions/listen` 串流與無伺服器執行時間限制會彼此
  衝突。

## 先決條件

- 完成 [無狀態請求與明確控制代碼](../../../03-GettingStarted/17-stateless-core/README.md).
  本實驗會將其中的程序內副本移至實際程序中。
- 閱讀 [訂閱與變更事件](../../../03-GettingStarted/19-subscriptions/README.md)
  以了解本實驗稍後的對照表。
- CPython 3.13.17 (課程指定版本) 以及 `mcp==2.3.0`。記錄的執行結果
  是在 Windows 上使用 CPython 3.13.14 取得。
- 本機部分不需要 Docker、雲端帳戶、模型 API 或認證資料。

## 整體測試環境如何組成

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
| `server.py` | 一個副本。無狀態 Streamable HTTP `MCPServer` 搭配 JSON 回應。工具 `create_basket`, `add_item`、以及 `view_basket`。將持有人權杖對應至主體、加入 `x-replica` 與 `x-replica-pid` 回應標頭，並公開 `/healthz`. |
| `balancer.py` | 小型輪詢反向代理。它絕不會將呼叫端固定到某個副本。如果無法連線，就會嘗試下一個副本。如果請求送出後副本故障，它會傳回 `502` 以及 `x-upstream-error: after-send`，因為它無法判斷工具是否已提交。 |
| `fleet.py` | 在暫時性迴路介面連接埠上啟動兩個副本與負載平衡器，並等待 `/healthz` ，設有逾時期限，也會終止或重新啟動副本。 |
| `client.py` | 執行情境、記錄每個請求由哪個副本處理、安全重試，並輸出測量結果。 |
| `cost_estimate.py` | 將測得的數量換算成附有標示的成本估算。 |
| `test_two_replicas.py` | 七個用來證明不變條件的測試。 |
| `Dockerfile`, `../infra/` | Azure Container Apps 選用部署。課程作者未執行此部署。 |

負載平衡器是獨立程序，而不是在用戶端進行輪詢。用戶端
可以自行挑選副本，但這樣一來，用戶端就會知道副本的存在，
而真正的負載平衡器正是要隱藏這件事。有了代理，
用戶端只會看到一個 URL，就像在 Azure 中一樣。

## 執行

在存放庫根目錄中執行：

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

在 macOS 或 Linux 上，請使用 `python3` 如果 `python` 不在您的路徑中。

### 預期輸出

每次執行的程序 ID、連接埠、追蹤 ID 和時間都不同。副本
的順序可能會以 `B`開頭。以下是一次記錄的執行結果：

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

每個 `[A#9:502 -> B#10:200]` 操作紀錄會列出副本、JSON-RPC `id`，以及
每次嘗試的 HTTP 狀態。終止程序時，Windows 的結束代碼為
`1`。結束代碼 `70` 是由測試勾點產生；它會在副本
提交後使其當機。

## 為什麼不需要工作階段黏著性

規格將 MCP 定義為無狀態通訊協定。在
[無狀態](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
伺服器 <strong>不應</strong> 要求用戶端重複使用相同的連線或
程序；跨越多個請求的狀態 <strong>必須</strong> 以明確的識別碼表示，且用戶端每次請求都會傳送此識別碼。
Streamable HTTP 傳輸
[移除了通訊協定層級的工作階段，因此沒有](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
可供路由使用的資訊。 `Mcp-Session-Id` 您的程式碼只剩下兩項工作：

將狀態保存在程序之外

1. **兩個副本都會開啟相同的 SQLite 檔案。.** 每次工具呼叫都會開啟自己的短暫交易，而寫入會使用
   ，因此兩個程序不會交錯執行而只完成一半的寫入。
   `BEGIN IMMEDIATE`為每次控制代碼的使用授權
2. **會傳回一個.** `create_basket` 不可預測的
   ，而儲存區會記錄擁有它的主體。 `basket_id`與
   會查詢購物籃 `view_basket` 及 `add_item` 其擁有者。對於其他人的購物籃，bob <em>會得到與購物籃不存在時相同的</em> 回應，因此錯誤訊息不會確認控制代碼是否
   有效。 `Basket unavailable` 由於這兩項工作都由程式碼和資料負責，Azure Container Apps 中的
   工作階段黏著性
   會維持預設設定，

重新啟動副本並保留狀態
[會結束副本 A 的程序。負載平衡器的連線嘗試](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
失敗，因此會將請求送往 B，由 B 從儲存區讀取購物籃。 `none`.

## 會以新的程序 ID 和新的

`fleet.kill("A")` 連接埠啟動新程序，並將新位址通知負載平衡器。重新啟動的 A 隨後會處理一個
它從未見過建立過程的購物籃。這就是水平擴展的特性：沒有任何副本
`fleet.restart("A")` 擁有任何東西。
安全重試且不重複產生副作用
最危險的故障情況是副本已提交，卻在傳回
回應之前就故障。測試勾點會針對

## 呼叫執行這個確切情況：

兩項規則可確保重試安全：
每次嘗試都使用新的 JSON-RPC `cheese` 要求 ID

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

只會將回應

- **配對到其請求。規格要求此 ID 不得與傳送端仍在等待的任何請求 ID 相同，但它並未說明工作 `id` 是否已經執行。SDK 會為每次嘗試配置新的.** ，因此請勿 `id` 使用
  來偵測重複項目。
  相同意圖使用相同的作業索引鍵
  並且 `id` 要求提供一個
  。儲存區會在與變更相同的交易中，依 `id` 主體儲存每個索引鍵、引數指紋及結果。使用相同引數重複呼叫時，會傳回
- **儲存的結果，並附上.** `add_item` 。使用
  `create_basket` 不同 `operation_key`引數重複呼叫時，則會以
  拒絕。
  只會重試唯讀工具或附有作業索引鍵的呼叫。
  索引鍵與購物籃都會過期，因此儲存區的大小有所限制。 `replayed: true`跨副本關聯追蹤 <em>規格保留了</em> ，以及
  鍵 `Operation key already used for a different request`.

`client.py` 供 W3C Trace Context 使用。
會為整個

## 作業傳送一個追蹤 ID，並為每次嘗試產生新的跨度 ID：

負載平衡器會記錄它轉送的追蹤 ID，而每個副本都會寫入一行 JSON `traceparent`, `tracestate`記錄，包含 `baggage` 、以及
。在預期輸出中，副本 A 記錄了已提交的 [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
嘗試，副本 B 則記錄了重播；兩者使用相同的追蹤 `client.py` ID。搜尋該 ID，即可找到兩個跨度。 `cheese`
格式錯誤的

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

會被忽略，而副本會開始新的追蹤。
`tool_call` 本實驗會寫入記錄行，而不會匯出 OpenTelemetry 跨度，因此您 `trace_id`, `parent_span_id`, `jsonrpc_id`不需收集器也能讀取這些記錄。欄位名稱與
`operation_key`匯出器傳送的內容相符。
測量延遲、呼叫次數與儲存區作業
`ba68082fee58d280957fa593d06a6a0d`延遲表格每個副本
程序 `traceparent` 各有一列，因此重新啟動的副本

會新增一列：
啟動時間（毫秒）
從產生程序到健康狀態的時間。

## 冷啟動時間（毫秒）

該程序處理的第一個 MCP 請求。 *暖機 p50（毫秒）*, 其餘請求的中位數。
請求數

- <strong>以及</strong>: 儲存區作業 `/healthz`.
- **由用戶端、各個副本的**: 路由
- **以及記錄行統計。測試會確認這**: 三者的數量一致。
- **這些是在單一機器上透過迴路介面測得的結果。它們顯示時間花在哪裡，** 例如直譯器啟動，但並不代表雲端延遲。測試檢查的是不變條件， **而不是時間門檻：兩個副本都曾處理請求，而且狀態得以保留。**: 根據測量結果估算成本
  是一項 `/stats` 估算
  ，並標示為工程實務。它

不是帳單、價目表，也不是通訊協定要求：
課程不會提供價格，因為價格會變動，且取決於區域與
幣別。請複製

## 至

`cost_estimate.py` ，從連結的 Azure 定價頁面填入單位 **價格，然後執行：**, 此估算使用與
相符的 vCPU 和記憶體大小。它

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

不會扣除每月免費額度，因為訂用帳戶中的所有
應用程式共用這項額度。繁忙應用程式的計算資源會被線性擴展方式高估；而在 `prices.example.json` 讓閒置副本持續執行時，計算資源則會被低估，因此部署後請將估算值 `prices.json`與實際數字比較。
長時間串流與代管限制

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

簡短的工具呼叫幾乎適用於所有代管平台。 `infra/main.bicep`串流則
不同：它是單一請求，回應會持續保持開啟。
問題
通訊協定 `minReplicas` Azure Container Apps
Azure Functions，HTTP 觸發程序

## 單一請求可持續多久？

通訊協定沒有最長時間限制。串流會保持開啟，直到用戶端取消、伺服器結束，或傳輸連線關閉。 `subscriptions/listen` Ingress
要求逾時為 240 秒

| 。進階 Ingress 在計費的專用工作負載設定檔上執行，另提供 | `subscriptions/listen` (閒置要求逾時 4–30 分鐘) | 預設為 4 | HTTP 觸發的函式必須在 |
| --- | --- | --- | --- |
| 230 秒 | 內回應，適用於所有方案。超過時間後，呼叫端會收到 | ，但函式仍會繼續執行。 [獨立的執行時間限制](https://learn.microsoft.com/azure/container-apps/ingress-overview)無。 [除 Ingress 限制外，每個請求皆無限制。副本會持續執行，直到縮減為止。](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (函式逾時：Consumption 方案預設為 5 分鐘，最長 10 分鐘。Flex Consumption、Premium 與 Dedicated 方案預設為 30 分鐘。). | 串流意外結束時會發生什麼事？ [傳輸連線](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) 會在未收到完成結果的情況下關閉 `502` 。用戶端可以重新連線，必須再次傳送 |
| ，而且應擷取目前狀態，因為遺漏的通知不會重新播放。 | 通訊協定規則相同。縮減或新版本也可能結束開啟中的串流。 | 通訊協定規則相同，但更常遇到此情況。 | 是否適合本實驗 |
| 未使用。本實驗的工具都是簡短呼叫。 | 適合簡短呼叫。長時間串流需要用戶端重新連線並重新擷取資料。 [適合簡短呼叫。長時間執行的監聽串流不符合 HTTP 限制。](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation)代管限制是平台本身的事實。是否接受頻繁重新連線，屬於 `subscriptions/listen` 工程實務，而非通訊協定要求。持續傳送事件的串流是否會被 240 秒的 | Container Apps 限制中斷，尚未經過驗證 | 。依賴此功能前，請先在自己的部署環境中測試。 |
| 選用：以有限預算部署至 Azure Container Apps | 未經驗證的部署 | 課程作者已使用 Bicep CLI 0.49.2 編譯並檢查 | ，但未建置映像檔，也未}} |

本課程不提供價格，因為價格會變動，且取決於區域與
幣別。請複製
至
，從連結的 Azure 定價頁面填入單位

## 價格，然後執行：

> [!IMPORTANT]
> **此估算使用與.** 相符的 vCPU 和記憶體大小。它
> `infra/main.bicep` 不會扣除每月免費額度，因為訂用帳戶中的所有應用程式共用這項額度。線性擴展會高估繁忙應用程式的計算資源；而在
> 部署它。這些步驟會建立會產生費用的資源：一個 Basic
> 容器登錄、儲存體帳戶、Log Analytics 工作區，以及一個
> 容器應用程式。預算會發送警示，但不會停止支出，而費用
> 資料可能延遲 8–24 小時。完成後請刪除所有資源。

`infra/main.bicep` 讓部署規模保持精簡：

- `minReplicas: 0` 預設會 [縮減至零](https://learn.microsoft.com/azure/container-apps/scale-app)
  閒置時不會產生使用費用。
- `maxReplicas: 2`，這是範本允許的最高值。
- 工作階段黏著性 `none`、單一修訂模式，以及每個副本配置 0.25 個 vCPU 和 0.5 GiB
  記憶體。
- Log Analytics 每日擷取量上限和 30 天保留期。
- 每月預算，並在實際費用達到 50% 和 90%，以及預測費用達到 100% 時發出警示。
  預測費用。
- 使用受控識別提取映像，並將隨機 Bearer 權杖作為
  密碼傳遞。若公開使用範例
  權杖，伺服器會拒絕在 loopback 以外的位址啟動。

> [!WARNING]
> 範本會從 Azure Files 共用掛接 SQLite 檔案。這讓
> 此練習只需處理一個變動因素，但 SQLite 在網路檔案系統上
> 僅適用於低併發情境，請參閱
> [SQLite 本身的指南](https://www.sqlite.org/useovernet.html)。若要處理實際
> 流量，請將相同的儲存區合約放在受控資料庫中。

使用 PowerShell 7 和 Azure CLI 部署。 `az acr build` 會在
Azure 中建置映像，因此不需要 Docker：

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

指令碼會印出 MCP URL，並設定 `TWO_REPLICAS_TOKEN` 以及
`TWO_REPLICAS_BOB_TOKEN` 而不印出這些值，將它們設在 PowerShell 工作階段中。

若要測量兩個暖機副本，請只在測量期間提高最低副本數：

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

若要測量冷啟動，請等到應用程式縮減至零。縮減
會在冷卻時間後發生，因此請使用
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
確認。接著再次執行用戶端。第一次要求會包含副本啟動時間。

副本名稱來自 `CONTAINER_APP_REPLICA_NAME` 環境變數。
儲存區作業和追蹤關聯資訊來自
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

在 Azure 入口網站中測量實際費用：開啟 <strong>成本管理</strong> > **成本
分析<strong>, 將範圍設為您的資源群組，並依 </strong>計量**, 分組，然後使用
每日粒度。將結果與您的 `cost_estimate.py` 輸出比較，並調整
假設。請預留一天讓資料到達。

刪除所有資源：

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

第二個命令會在刪除完成時 `false` 印出。

## 驗證

從 `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

執行測試。預期結果： `7 passed`。每項測試都會啟動一組自己的兩個副本，因此
整個測試套件需要一兩分鐘。加入 `-s` 即可查看延遲表格。

| 條件 | 測試 |
| --- | --- |
| 呼叫會在兩個處理程序之間交替進行，而且來自一個副本的控制代碼可在另一個副本上使用，無須工作階段標頭 | `test_calls_alternate_and_handle_works_on_both_replicas` |
| 另一個主體在兩個副本上都會遭拒，而沒有權杖的要求會收到 `401` | `test_other_principal_is_denied_on_either_replica` |
| 終止建立控制代碼的副本，在另一個副本上繼續操作，重新啟動前者，並在兩者上讀取相同狀態；bob 仍會遭拒 | `test_recycling_a_replica_preserves_authorized_state` |
| 提交後發生的當機會使用新的 JSON-RPC `id` 和相同的操作索引鍵重試，且不會產生重複項目；若使用不同引數重用該索引鍵，則會遭拒 | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| 一個追蹤 ID 會連結負載平衡器和兩個副本；格式錯誤的 `traceparent` 會開始新的追蹤 | `test_traceparent_correlates_spans_across_replicas` |
| 測量冷啟動和暖機延遲、每個副本的要求數，以及儲存區作業；透過三種方式計數，並納入具標籤的估算值 | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| 綁定在 loopback 以外位址的副本會拒絕公開使用的範例權杖 | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

檢查看看：

- 為什麼負載平衡器可以在連線錯誤時容錯移轉，卻無法在已
  送出要求後容錯移轉？
- 如果重試時沿用操作索引鍵，卻變更了
  項目，會發生什麼問題？
- 表格中的哪些數字在 Azure 上會改變，哪些會
  保持不變？

## 來源與出處

規格 (2026-07-28):

- [無狀態](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  和 [`_meta` 追蹤內容](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [可串流 HTTP 傳輸](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [訂閱和取消](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python SDK `mcp==2.3.0`
([版本](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`，以及 `streamable_http_app()` 搭配
  `stateless_http=True` 和 `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` 會攜帶用戶端的 `_meta`，包括
  `traceparent`: `src/mcp/server/mcpserver/context.py` 和
  `src/mcp/server/context.py`.
- 每個要求都會有新的 JSON-RPC `id` ： `src/mcp/shared/jsonrpc_dispatcher.py`.
- 負載平衡器傳回的 `502` 會顯示為 `MCPError` ，錯誤碼為 `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure 資訊，請參閱 Microsoft Learn：

- [輸入概觀](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [工作階段黏著性](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  和 [環境輸入設定](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [調整規則和副本限制](https://learn.microsoft.com/azure/container-apps/scale-app),
  [健康狀態探查](https://learn.microsoft.com/azure/container-apps/health-probes),
  和 [Azure Files 儲存體掛接](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [計費和免費額度](https://learn.microsoft.com/azure/container-apps/billing)
  和 [內建環境變數](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Azure Functions 逾時](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  和 [HTTP 觸發程序限制](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [建立預算](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  和 [Log Analytics 每日上限](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- 價格： [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/)和
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

課程作者已編譯並 lint 檢查 `infra/main.bicep` (Bicep CLI 0.49.2，
沒有警告) 並已剖析 `infra/deploy.ps1` 且沒有錯誤。未經驗證的項目：
範本部署、映像建置、部署指令碼執行、
Azure Files 上的 SQLite 鎖定、預算刪除、KQL 查詢、實際費用，
以及 Container Apps 或 Functions 如何處理長時間的 `subscriptions/listen`
串流。

## 接下來

返回 [實驗 10：部署策略](../README.md)，或閱讀
[調整無狀態 MCP 應用程式規模](../../../05-AdvancedTopics/mcp-scaling/README.md)
以了解正式環境的模式。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->