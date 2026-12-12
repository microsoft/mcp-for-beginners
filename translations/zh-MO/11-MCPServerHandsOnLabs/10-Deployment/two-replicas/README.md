# 在兩個實際副本上執行相同呼叫

> 本課程針對 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

本選修課延伸 [實驗 10：部署策略](../README.md)。你會啟動
兩個 MCP 伺服器，分別作為獨立的作業系統程序執行，並在前方
部署輪詢代理伺服器，然後讓它們共用同一個儲存區。接着你會刻意令其中一個伺服器
故障，並檢查呼叫端是否察覺不到。

試想像一間衣帽寄存處有兩位職員和一個衣架。你的寄存牌號碼記錄在
衣架上，而不是職員的記憶中，因此任何一位職員都可以取回你的
外套。職員仍會檢查寄存牌是否屬於你。如果一位職員
休息，另一位仍可使用同一個衣架繼續工作。

本機部分需時 45–60 分鐘。Azure 部分為選修。

## 你將學到

- 為何 2026-07-28 版伺服器不需要工作階段親和性，以及有甚麼機制取而代之。
- 伺服器發出的控制代碼如何在每個副本上保持與建立它的呼叫端
  綁定。
- 副本在提交變更後故障時，如何安全重試：使用新的 JSON-RPC
  `id`請求、相同的應用程式操作鍵，而且不會重複產生副作用。
- 如何使用 W3C `traceparent` 追蹤內容 `_meta` 把不同
  副本的追蹤跨度串連起來。
- 如何量度冷啟動和暖機延遲、每個副本的呼叫次數及儲存區
  操作次數，然後把這些數字轉換成成本 <em>估算</em>.
- 為何長時間 `subscriptions/listen` 串流與無伺服器時間限制會互相牴觸
  。

## 先決條件

- 完成 [無狀態請求與明確控制代碼](../../../03-GettingStarted/17-stateless-core/README.md).
  本實驗會把其中的程序內副本移至實際程序中執行。
- 閱讀 [訂閱與變更事件](../../../03-GettingStarted/19-subscriptions/README.md)
  以便對照本實驗稍後的比較表。
- CPython 3.13.17 (課程指定版本) 以及 `mcp==2.3.0`。以下記錄的執行
  是在 Windows 上使用 CPython 3.13.14。
- 本機部分不需要 Docker、雲端帳戶、模型 API 或認證資料。

## 測試裝置如何配合運作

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
| `server.py` | 一個副本。無狀態 Streamable HTTP `MCPServer` 搭配 JSON 回應。工具 `create_basket`, `add_item`、以及 `view_basket`。將 bearer token 對應至主體，加入 `x-replica` 和 `x-replica-pid` 回應標頭，並公開 `/healthz`. |
| `balancer.py` | 小型輪詢反向代理伺服器。它絕不會把呼叫端固定到某個副本。如果無法連線，便會嘗試下一個副本。如果請求已送出後副本故障，它會回傳 `502` 以及 `x-upstream-error: after-send`，因為它無法確定工具是否已提交。 |
| `fleet.py` | 在臨時迴路位址連接埠上啟動兩個副本和負載平衡器，並等待 `/healthz` 直到期限屆滿，然後終止或重新啟動副本。 |
| `client.py` | 執行情境、記錄每個請求由哪個副本處理、安全地重試，並輸出量度結果。 |
| `cost_estimate.py` | 把量度所得的數字轉換成附有標示的成本估算。 |
| `test_two_replicas.py` | 七項用來驗證各項不變條件的測試。 |
| `Dockerfile`, `../infra/` | 選用的 Azure Container Apps 部署。課程作者並未執行。 |

負載平衡器是獨立程序，而不是用戶端端的輪詢機制。用戶端
端的迴圈也可以自行選擇副本，但這樣一來用戶端便會知道
副本的存在，而這正是實際負載平衡器會隱藏的事情。使用代理伺服器時，
用戶端只會看到一個 URL，與在 Azure 上的情況一樣。

## 執行

在存放庫根目錄執行：

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

在 macOS 或 Linux 上，請使用 `python3` 如果 `python` 不在你的路徑中。

### 預期輸出

程序 ID、連接埠、追蹤 ID 和計時結果每次執行都不同。副本
的起始順序可能是從 `B`開始。以下是一次記錄執行的結果：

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

每條 `[A#9:502 -> B#10:200]` 記錄列出副本、JSON-RPC `id`請求，以及
每次嘗試的 HTTP 狀態碼。Windows 中被終止程序的退出代碼是
`1`。退出代碼 `70` 來自測試掛鈎；它會在副本
提交後令其當機。

## 為何不需要工作階段親和性

此規格將 MCP 定義為無狀態協定。在
[無狀態性](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
方面，伺服器 <strong>不應</strong> 要求用戶端重用相同連線或
程序，並規定跨請求的狀態 <strong>必須</strong> 以明確的
識別碼作為參照，且用戶端必須在每個請求中傳送該識別碼。
[Streamable HTTP 傳輸](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
移除了協定層級的工作階段，因此沒有 `Mcp-Session-Id` 可用來進行路由的資訊。

因此，你的程式碼只需處理兩項工作：

1. **把狀態存放在程序以外.** 兩個副本都開啟同一個 SQLite 檔案。
   每次工具呼叫都會開啟自己的短交易，而寫入會使用
   `BEGIN IMMEDIATE`，因此兩個程序不會交錯執行而留下未完成的寫入。
2. **每次使用控制代碼時都進行授權.** `create_basket` 會傳回一個
   不可預測的 `basket_id`，而儲存區會記錄擁有它的主體。
   。 `view_basket` 和 `add_item` 查詢購物籃 <em>及</em> 擁有者。對於別人的購物籃，bob
   會取得與不存在的購物籃相同的 `Basket unavailable` 回應，因此錯誤不會確認控制代碼是否
   真實存在。
   。

由於這兩項工作都由程式碼和資料處理，Azure Container Apps 中的
[工作階段親和性](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
維持預設值即可， `none`.

## 回收副本並保留狀態

`fleet.kill("A")` 會結束副本 A 的程序。負載平衡器嘗試連線
失敗，因此會把請求傳送至 B，由它從儲存區讀取購物籃。
`fleet.restart("A")` 會以新的程序 ID 和新的連接埠
啟動新程序，並通知負載平衡器新的位址。重新啟動的 A 隨後會處理一個
它從未見過建立過程的購物籃。這就是橫向擴展的特性：沒有任何副本
擁有任何東西。

## 重試而不重複產生副作用

最危險的故障情況是副本已提交變更，卻在
回覆前故障。測試掛鈎會針對 `cheese` 呼叫執行這個情況：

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

以下兩項規則可確保重試安全：

- **每次嘗試都使用新的 JSON-RPC `id` 識別碼.** 此 `id` 只能將回應與其請求配對。此規格要求其值必須與傳送方仍在等待回覆的任何請求不同，但它並未說明工作
  是否已經執行。SDK 會為每次嘗試配置新的
  識別碼，因此不要
  使用 `id` 來判斷是否重複。
  相同意圖使用相同操作鍵 `id` 並
- **要求使用.** `add_item` 。儲存區會為每個主體儲存各個鍵，並在同一個
  `create_basket` 交易中，一併記錄參數指紋、結果及變更。使用相同參數重複呼叫時，會傳回 `operation_key`已儲存的結果，並附上
  。若重複呼叫使用
  不同
  參數，則會 `replayed: true`以 *拒絕。* 重試機制只會重試唯讀工具，或帶有操作鍵的呼叫。
  鍵和購物籃都會過期，因此儲存區的大小有所限制。 `Operation key already used for a different request`.

`client.py` 只會重試唯讀工具，或帶有操作鍵的呼叫。
鍵和購物籃都會過期，因此儲存區的大小有所限制。

## 跨副本串連追蹤

此規格保留了 `traceparent`, `tracestate`和 `baggage` 鍵
於 [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
供 W3C Trace Context 使用。 `client.py` 會為整個 `cheese`
操作傳送一個追蹤 ID，並為每次嘗試使用新的跨度 ID：

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

負載平衡器會記錄它轉送的追蹤 ID，而每個副本都會寫入一行 JSON
`tool_call` 記錄，內含 `trace_id`, `parent_span_id`, `jsonrpc_id`和
`operation_key`。在預期輸出中，副本 A 記錄了已提交的
嘗試，而副本 B 記錄了重播，兩者都使用追蹤 ID
`ba68082fee58d280957fa593d06a6a0d`。搜尋該 ID 就會找到兩個跨度。
格式錯誤的 `traceparent` 會被忽略，而副本會開始新的追蹤。

本實驗會寫入記錄行，而非匯出 OpenTelemetry 跨度，因此你
無需使用收集器也能閱讀。欄位名稱與
匯出器所傳送的內容一致。

## 量度延遲、呼叫次數和儲存區操作

延遲表格會為每個副本程序 <em>提供</em>, 一列，因此重新啟動的副本
會有新的一列：

- **啟動時間（毫秒）**: 從產生程序到其狀態變為正常的時間。 `/healthz`.
- **冷啟動時間（毫秒）**: 該程序處理的第一個 MCP 請求。
- **暖機 p50（毫秒）**: 其餘請求的中位數。
- <strong>請求數</strong> 和 <strong>儲存區操作數</strong>: 由用戶端、每個副本的
  路由 `/stats` 及記錄行分別計算。測試會檢查
  三者是否一致。

這些是在單一電腦上透過迴路位址量度的結果。它們顯示時間花在哪裡，
例如直譯器啟動所需時間，但並非雲端延遲。測試會檢查
不變條件，而非計時門檻：兩個副本都曾處理請求，而且狀態得以保留。

## 根據量度結果估算成本

`cost_estimate.py` 這是 <strong>估算</strong>, ，並標明為工程實務。它
不是帳單、價目表或協定要求：

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

課程不會附上價格，因為價格會變動，而且視乎地區和
貨幣而定。請複製 `prices.example.json` 至 `prices.json`，填入相關單位價格
（可從連結的 Azure 定價頁面取得），然後執行：

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

估算採用與 `infra/main.bicep`相符的 vCPU 和記憶體大小。它
不會扣除每月免費額度，因為該額度由訂閱中的所有
應用程式共用。對繁忙的應用程式而言，線性擴展會高估運算成本；而當
讓閒置副本持續執行時，則會低估成本，因此部署後應 `minReplicas` 與實際數字比較。
如有部署，請與實際數字比較。

## 長時間串流與託管限制

短時間工具呼叫幾乎適用於任何主機。 `subscriptions/listen` 串流則
有所不同：它是一個回應會持續開啟的請求。

| 問題 | `subscriptions/listen` (協定) | Azure Container Apps | Azure Functions，HTTP 觸發程序 |
| --- | --- | --- | --- |
| 單一請求可以持續多久？ | 協定沒有上限。串流會保持開啟，直到用戶端取消、伺服器結束，或傳輸連線關閉為止。 | Ingress [請求逾時為 240 秒](https://learn.microsoft.com/azure/container-apps/ingress-overview)。Premium ingress 在按用量計費的專用工作負載設定檔上執行，並將 [閒置請求逾時延長至 4–30 分鐘](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (（預設為 4 分鐘）。). | HTTP 觸發的函式必須在 [230 秒](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) 內回應，所有方案皆如此。超過時間後，呼叫端會收到 `502` 逾時錯誤 |
| ，但函式會繼續執行。 | 獨立的執行限制 | 沒有。 | 每個請求沒有超出 ingress 的其他限制。副本會一直執行，直到縮減為止。 |
| 函式逾時：Consumption 預設為 5 分鐘，最長 10 分鐘。Flex Consumption、Premium 和 Dedicated 預設為 30 分鐘。 | 串流意外結束時會怎樣？ [傳輸連線會在未收到完成結果的情況下關閉](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation)。用戶端可以重新連線，但必須再次傳送 `subscriptions/listen` 請求，並應重新取得目前狀態，因為遺漏的通知不會重播。 | 遵循相同的協定規則。縮減執行個體或建立新修訂版本也可能結束開啟中的串流。 | 遵循相同的協定規則，但更常遇到這種情況。 |
| 是否適合本實驗 | 不適用。本實驗的工具呼叫時間很短。 | 適合短時間呼叫。長時間串流需要用戶端重新連線並重新取得資料。 | 適合短時間呼叫。長時間監聽串流不符合 HTTP 時間限制。 |

託管限制是平台的實際情況。是否接受頻繁重新連線屬於
工程實務，而非協定要求。持續傳送事件的串流是否會被 240 秒的
Container Apps 限制中斷，目前尚未
在此驗證。依賴此功能前，請先在自己的部署環境中測試。

## 選用：以有限預算部署至 Azure Container Apps

> [!IMPORTANT]
> **未經驗證的部署.** 課程作者已使用 Bicep CLI 0.49.2 編譯並執行 lint 檢查
> `infra/main.bicep` ，但沒有建置映像檔，也沒有
> 部署它。這些步驟會建立可計費資源：Basic
> 容器登錄、儲存體帳戶、Log Analytics 工作區，以及
> 容器應用程式。預算會發出警示，但不會停止支出，而成本
> 資料可能延遲 8–24 小時。完成後請刪除所有資源。

`infra/main.bicep` 讓部署保持精簡：

- `minReplicas: 0` 預設採用，因此應用程式 [縮減至零](https://learn.microsoft.com/azure/container-apps/scale-app)
  閒置時不會產生使用費用。
- `maxReplicas: 2`，即範本允許的最高值。
- 工作階段黏性 `none`、單一修訂模式，以及每個
  複本配置 0.25 個 vCPU 和 0.5 GiB。
- Log Analytics 每日擷取上限及 30 日保留期。
- 每月預算，實際成本達 50% 和 90% 時，以及預測成本達 100% 時發出警示。
  預測成本。
- 使用受控識別提取映像，並將隨機 bearer token 作為
  秘密傳入。伺服器若在 loopback 以外的位址啟動，並使用公開的 fixture
  token，便會拒絕啟動。

> [!WARNING]
> 範本會從 Azure Files 共用掛載 SQLite 檔案。這使
> 此練習只涉及一個可變因素，但透過網絡檔案系統使用 SQLite
> 僅適用於低並行量，正如
> [SQLite 自身的指引](https://www.sqlite.org/useovernet.html)。對於實際
> 流量，請將相同的儲存區合約放到受控資料庫中。

使用 PowerShell 7 和 Azure CLI 部署。 `az acr build` 會在
Azure 中建置映像，因此無需 Docker：

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

指令碼會顯示 MCP URL，並在 `TWO_REPLICAS_TOKEN` 以及
`TWO_REPLICAS_BOB_TOKEN` 你的 PowerShell 工作階段中設定這些值，但不會將它們輸出。

若要測量兩個暖複本，請只在測量期間提高最低複本數：

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

若要測量冷啟動，請等候應用程式縮減至零。縮減
會在冷卻時間後發生，因此請使用
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
然後再次執行用戶端。第一個要求會包括複本啟動時間。

複本名稱取自 `CONTAINER_APP_REPLICA_NAME` 環境變數。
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
分析<strong>, 將範圍設為你的資源群組，並按 </strong>計量**, 分組，並使用
每日粒度。將結果與你的 `cost_estimate.py` 輸出比較並調整
你的假設。請預留一天讓資料到達。

刪除所有資源：

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

第二個指令會在刪除完成時顯示 `false` 。

## 驗證

從 `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

預期結果： `7 passed`。每項測試都會啟動自己的兩個複本，因此
整個測試套件需時一至兩分鐘。加入 `-s` 以查看延遲表格。

| 準則 | 測試 |
| --- | --- |
| 呼叫會在兩個程序之間交替，而且一個複本建立的控制代碼可在另一個複本上使用，無需工作階段標頭 | `test_calls_alternate_and_handle_works_on_both_replicas` |
| 另一個主體在兩個複本上都會被拒絕，而沒有權杖的要求會收到 `401` | `test_other_principal_is_denied_on_either_replica` |
| 終止建立控制代碼的複本，在另一個複本上繼續操作，重新啟動該複本，並在兩者上讀取相同狀態；bob 仍會被拒絕 | `test_recycling_a_replica_preserves_authorized_state` |
| 提交後崩潰時，會以新的 JSON-RPC `id` 重試，並使用相同的操作索引鍵，不會產生重複項目；若以不同引數重用索引鍵，則會遭拒 | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| 一個追蹤 ID 連結負載平衡器和兩個複本；格式錯誤的 `traceparent` 會開始新的追蹤 | `test_traceparent_correlates_spans_across_replicas` |
| 冷、暖延遲、每個複本的要求數，以及儲存區操作均會測量，透過三種方式計數，並輸入標示清楚的估算值 | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| 綁定位址超出 loopback 範圍的複本會拒絕公開的 fixture token | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

自我檢查：

- 為甚麼負載平衡器可在連線錯誤時容錯移轉，卻不能在已
  傳送要求後容錯移轉？
- 若重試時沿用操作索引鍵，卻更改
  項目，會有甚麼問題？
- 表格中的哪些數字在 Azure 上會改變，哪些會保持
  不變？

## 來源出處

規格 (2026-07-28):

- [無狀態](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  和 [`_meta` 追蹤內容](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Streamable HTTP 傳輸](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [訂閱和取消](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python SDK `mcp==2.3.0`
([版本](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`，以及 `streamable_http_app()` 搭配
  `stateless_http=True` 和 `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` 傳遞用戶端的 `_meta`，包括
  `traceparent`: `src/mcp/server/mcpserver/context.py` 及
  `src/mcp/server/context.py`.
- 每個要求一個新的 JSON-RPC `id` ： `src/mcp/shared/jsonrpc_dispatcher.py`.
- 一個 `502` 由負載平衡器傳出，表現為 `MCPError` ，錯誤代碼為 `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure 資訊，載於 Microsoft Learn：

- [Ingress 概覽](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [工作階段黏性](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  和 [環境 Ingress 設定](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [縮放規則和複本限制](https://learn.microsoft.com/azure/container-apps/scale-app),
  [健康狀態探查](https://learn.microsoft.com/azure/container-apps/health-probes),
  和 [Azure Files 儲存體掛載](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [計費和免費額度](https://learn.microsoft.com/azure/container-apps/billing)
  和 [內建環境變數](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Azure Functions 逾時](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  和 [HTTP 觸發程序限制](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [建立預算](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  和 [Log Analytics 每日上限](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- 價格： [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/)，以及
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

課程作者已編譯並 lint 檢查 `infra/main.bicep` (Bicep CLI 0.49.2，
沒有警告) 並已剖析 `infra/deploy.ps1` 且沒有錯誤。未經驗證的項目：範本
部署、映像建置、部署指令碼執行、
Azure Files 上的 SQLite 鎖定、預算刪除、KQL 查詢、實際成本，
以及 Container Apps 或 Functions 如何處理長時間 `subscriptions/listen`
串流。

## 下一步

返回 [實驗 10：部署策略](../README.md)，或閱讀
[為正式環境擴展無狀態 MCP 應用程式](../../../05-AdvancedTopics/mcp-scaling/README.md)
了解正式環境模式。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->