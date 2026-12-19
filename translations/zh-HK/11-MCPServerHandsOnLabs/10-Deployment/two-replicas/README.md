# 在兩個實際副本上執行相同呼叫

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

本選修課程延伸 [實驗 10：部署策略](../README.md)。你會啟動
兩個獨立作業系統程序中的 MCP 伺服器，並在前面放置一個輪替代理
，再為它們提供同一個共用儲存區。然後你會刻意令其中一個伺服器
故障，並檢查呼叫端是否察覺不到。

試想像有兩位職員和一個衣帽架的衣帽寄存處。你的寄存號碼放在
衣帽架上，而不是記在某位職員的腦海中，因此任何一位職員都可以替你取回
外套。職員仍會核對寄存號碼是否屬於你。如果其中一位職員
休息，另一位仍可使用同一個衣帽架繼續工作。

本機部分需時 45–60 分鐘。Azure 部分為選做。

## 你將學到的內容

- 為何 2026-07-28 版伺服器不需要工作階段親和性，以及有哪些替代做法。
- 伺服器發出的控制代碼如何在每個副本上持續綁定至建立它的呼叫端。
  每個副本都一樣。
- 副本在提交變更後停止運作時，如何安全地重試：使用新的 JSON-RPC
  `id`要求、相同的應用程式操作金鑰，而且不會重複產生副作用。
- W3C `traceparent` 中的 `_meta` 如何讓你合併來自不同
  副本的追蹤跨度。
- 如何量度冷啟動和暖啟動延遲、每個副本的呼叫次數和儲存區
  操作，然後把次數轉換成成本 <em>估算</em>.
- 為何長時間 `subscriptions/listen` 串流與無伺服器時間限制會朝
  不同方向發展。

## 先決條件

- 完成 [無狀態要求與明確控制代碼](../../../03-GettingStarted/17-stateless-core/README.md).
  本實驗會把實作於同一程序內的副本移至實際程序。
- 閱讀 [訂閱與變更事件](../../../03-GettingStarted/19-subscriptions/README.md)
  以了解本實驗稍後的對照表。
- CPython 3.13.17 (課程指定版本) 以及 `mcp==2.3.0`。記錄的執行
  使用的是 Windows 上的 CPython 3.13.14。
- 本機部分不需要 Docker、雲端帳戶、模型 API 或憑證。

## 實驗環境如何組合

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
| `server.py` | 一個副本。無狀態 Streamable HTTP `MCPServer` 搭配 JSON 回應。工具 `create_basket`, `add_item`，以及 `view_basket`。把 bearer token 對應至主體，加入 `x-replica` 和 `x-replica-pid` 回應標頭，並提供 `/healthz`. |
| `balancer.py` | 小型輪替反向代理。它不會把呼叫端固定到某個副本。如果無法連線，便會嘗試下一個副本。如果要求已送出後副本停止運作，它會傳回 `502` 及 `x-upstream-error: after-send`，因為它無法得知工具是否已提交。 |
| `fleet.py` | 在臨時迴路本機連接埠上啟動兩個副本和負載平衡器，等待 `/healthz` 並設有期限，然後終止或重新啟動副本。 |
| `client.py` | 執行情境、記錄每個要求由哪個副本處理、安全地重試，並列印量度結果。 |
| `cost_estimate.py` | 把量度所得的次數轉換成附有標籤的成本估算。 |
| `test_two_replicas.py` | 用以證明各項不變條件的七個測試。 |
| `Dockerfile`, `../infra/` | 選做的 Azure Container Apps 部署。課程作者沒有執行。 |

負載平衡器是獨立程序，而不是用戶端端的輪替機制。用戶端端的
迴圈可以自行選擇副本，但這樣用戶端便會知道副本的存在，這正是
實際負載平衡器會隱藏的資訊。使用代理時，
用戶端只會看到一個 URL，就像在 Azure 中一樣。

## 執行

在存放庫根目錄執行：

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

在 macOS 或 Linux 上，使用 `python3` 如果 `python` 不在你的 PATH 中。

### 預期輸出

每次執行的程序 ID、連接埠、追蹤 ID 和計時數據都會不同。副本
順序可能會由 `B`開始。以下是一次記錄的執行結果：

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

每個 `[A#9:502 -> B#10:200]` 執行軌跡都會列出副本、JSON-RPC `id`以及
每次嘗試的 HTTP 狀態。被終止程序的 Windows 結束代碼是
`1`。結束代碼 `70` 來自測試掛鉤；該掛鉤會在副本
提交後令其當機。

## 為何不需要工作階段親和性

規格令 MCP 成為無狀態通訊協定。在
[無狀態性](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
伺服器 **SHOULD NOT** 要求用戶端重用相同的連線或
程序，並規定跨要求的狀態 **MUST** 以明確的
識別碼作為參照，並由用戶端在每個要求中傳送。
[Streamable HTTP 傳輸](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
移除了通訊協定層級的工作階段，因此沒有 `Mcp-Session-Id` 可供路由使用的資訊。

因此你的程式碼只需處理兩項工作：

1. **把狀態保存在程序之外.** 兩個副本都會開啟同一個 SQLite 檔案。
   每次工具呼叫都會開啟自己的短交易，而寫入操作會使用
   `BEGIN IMMEDIATE`，因此兩個程序不會交錯執行半次寫入。
2. **每次使用控制代碼時都進行授權.** `create_basket` 會傳回一個
   難以預測的 `basket_id`，而儲存區會記錄擁有它的主體。
   。 `view_basket` 和 `add_item` 查閱購物籃 <em>及</em> 擁有者。bob
   查詢他人購物籃時，會得到與查詢不存在的 `Basket unavailable` 購物籃相同的
   回應，因此錯誤不會透露控制代碼是否
   有效。

由於這兩項工作都由程式碼和資料負責，Azure Container Apps 的
[工作階段親和性](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
會維持預設值， `none`.

## 回收副本並保留狀態

`fleet.kill("A")` 會結束副本 A 的程序。負載平衡器的連線嘗試
會失敗，因此它會把要求傳送至 B，由 B 從儲存區讀取購物籃。
`fleet.restart("A")` 會以新的程序 ID 和新的
連接埠啟動新程序，並把新位址通知負載平衡器。重新啟動的 A 隨後會處理一個
它從未見過建立過的購物籃。這就是橫向擴展的特性：沒有任何副本
擁有任何東西。

## 重試而不重複產生副作用

最危險的故障情況，是副本已提交變更，卻在
回應前停止運作。測試掛鉤會在 `cheese` 呼叫中確實執行這項操作：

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

兩項規則可令重試安全：

- **每次嘗試都使用新的 JSON-RPC `id` 要求.** 要求 `id` 只會把回應配對至
  其要求。規格規定其值必須與傳送端仍在等待回應的任何要求不同，但不會說明工作
  是否已經完成。SDK 會為每次嘗試配置新的
  ，因此不要 `id` 使用
  來偵測重複項目。 `id` 。
- **相同意圖使用相同操作金鑰.** `add_item` ，並
  `create_basket` 要求操作金鑰具備 `operation_key`。儲存區會為每個主體儲存每個金鑰，並在同一
  交易中一併儲存參數指紋和結果。使用相同參數重複呼叫時，會傳回
  已儲存的結果，並附上
  。若使用 `replayed: true`不同 *參數重複呼叫，則會* 以
  拒絕。 `Operation key already used for a different request`.

`client.py` 只會重試唯讀工具，或帶有操作金鑰的呼叫。
金鑰和購物籃都會過期，因此儲存區的規模會維持在上限之內。

## 關聯跨副本的追蹤

規格保留了 `traceparent`, `tracestate`以及 `baggage` 金鑰
供 [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
W3C Trace Context 使用。 `client.py` 會為整個 `cheese`
操作傳送一個追蹤 ID，並為每次嘗試建立新的跨度 ID：

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

負載平衡器會記錄它轉送的追蹤 ID，而每個副本都會寫入一行 JSON
`tool_call` 記錄，包含 `trace_id`, `parent_span_id`, `jsonrpc_id`以及
`operation_key`。在預期輸出中，副本 A 記錄了已提交的
嘗試，而副本 B 記錄了重播；兩者都使用追蹤
`ba68082fee58d280957fa593d06a6a0d`。搜尋該 ID 即可找到兩個跨度。
格式錯誤的 `traceparent` 會被忽略，而副本會開始新的追蹤。

本實驗會寫入記錄行，而不是匯出 OpenTelemetry 跨度，因此你
無需收集器也能閱讀。欄位名稱與
匯出器會傳送的欄位一致。

## 量度延遲、呼叫次數和儲存區操作

延遲表格會為每個副本程序 *各列一行，*, 因此重新啟動的副本
會新增一行：

- **啟動時間（毫秒）**: 由啟動程序至其變為正常運作所需時間 `/healthz`.
- **冷啟動時間（毫秒）**: 該程序處理的第一個 MCP 要求。
- **暖啟動 p50（毫秒）**: 其餘要求延遲的中位數。
- <strong>要求次數</strong> 和 <strong>儲存區操作</strong>: 由用戶端、各副本的
  路由 `/stats` 以及記錄行計算。測試會檢查這
  三者是否一致。

這些是在同一部電腦上經迴路本機進行的量度。它們顯示時間花在哪裏，
例如直譯器啟動，但並不代表雲端延遲。測試會檢查不變條件，而非
計時門檻：兩個副本都曾處理要求，而且狀態得以保留。

## 根據量度結果估算成本

`cost_estimate.py` 這是 <strong>估算</strong>, ，並標示為工程實務。它
不是帳單、價格表或通訊協定要求：

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

課程不會附上價格，因為價格會變動，亦視乎地區和
貨幣。複製 `prices.example.json` 至 `prices.json`，填入連結所指 Azure 定價頁面的單位
價格，然後執行：

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

此估算使用與 `infra/main.bicep`相符的 vCPU 和記憶體規格。它
不會扣除每月免費額度，因為該額度由訂閱中的所有
應用程式共用。對繁忙的應用程式而言，線性擴展會高估運算資源成本；而在
會維持閒置副本執行時，則會低估成本，因此部署後要把估算 `minReplicas` 與實際數字比較。
。

## 長時間串流與託管限制

短時間工具呼叫幾乎適用於任何主機。 `subscriptions/listen` 串流則
不同：它是一個回應會持續開啟的要求。

| 問題 | `subscriptions/listen` (通訊協定) | Azure Container Apps | Azure Functions，HTTP 觸發程序 |
| --- | --- | --- | --- |
| 單一要求可以持續多久？ | 通訊協定沒有上限。串流會維持開啟，直至用戶端取消、伺服器結束，或傳輸連線關閉。 | 入口 [要求逾時為 240 秒](https://learn.microsoft.com/azure/container-apps/ingress-overview)。高級入口會在按用量收費的專用工作負載設定檔上執行，並額外提供 [4–30 分鐘的閒置要求逾時](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (預設為 4). | HTTP 觸發的函式必須在 [230 秒](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) 內回應，適用於所有方案。超出時間後，用戶端會收到 `502` ，但函式會繼續執行。 |
| 獨立的執行限制 | 無。 | 每個要求都沒有入口以外的限制。副本會持續執行，直至縮減。 | 函式逾時：Consumption 預設為 5 分鐘，上限為 10 分鐘。Flex Consumption、Premium 和 Dedicated 預設為 30 分鐘。 |
| 串流意外結束時會怎樣？ | 傳輸 [會在沒有完成結果的情況下關閉](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation)。用戶端可以重新連線，但必須再次傳送 `subscriptions/listen` ，並應重新取得目前狀態，因為錯過的通知不會重播。 | 通訊協定規則相同。縮減規模或推出新修訂版本也可能結束已開啟的串流。 | 通訊協定規則相同，但更常遇到此情況。 |
| 是否適合本實驗 | 不會使用。本實驗的工具只會進行短時間呼叫。 | 適合短時間呼叫。長時間串流需要能重新連線並重新取得資料的用戶端。 | 適合短時間呼叫。長時間的監聽串流不符合 HTTP 限制。 |

託管限制是平台的客觀限制。是否接受頻繁重新連線，則屬於
工程實務，而非通訊協定要求。持續傳送事件的串流會否被 240 秒的
Container Apps 限制中斷，尚未在
此處驗證。依賴此功能前，請在自己的部署環境中測試。

## 選做：以有限預算部署至 Azure Container Apps

> [!IMPORTANT]
> **未經驗證的部署.** 課程作者已使用 Bicep CLI 0.49.2 編譯並檢查
> `infra/main.bicep` ，但沒有建置映像或
> 部署它。這些步驟會建立需要付費的資源：Basic
> 容器登錄、儲存體帳戶、Log Analytics 工作區，以及
> 容器應用程式。預算只會發出警示，不會停止支出，而成本
> 資料可能延遲 8–24 小時。完成後請刪除所有資源。

`infra/main.bicep` 可令部署保持精簡：

- `minReplicas: 0` 預設會 [縮減至零](https://learn.microsoft.com/azure/container-apps/scale-app)
  而閒置時不會產生用量費用。
- `maxReplicas: 2`，即模板允許的最高值。
- 工作階段親和性 `none`、單一修訂模式，以及每個副本配備 0.25 個 vCPU 和 0.5 GiB
  記憶體。
- Log Analytics 每日擷取上限及 30 天保留期。
- 每月預算，並在實際成本達 50% 和 90%，以及預測成本達 100% 時發出警示。
  。
- 使用受控身分提取映像，並將隨機 bearer token 傳遞為
  密碼。若伺服器在 loopback 以外的位置啟動，且使用公開 fixture
  token，伺服器會拒絕啟動。

> [!WARNING]
> 模板會從 Azure Files 共用掛載 SQLite 檔案。這樣可讓
> 本練習只涉及一個變動因素，但透過網絡檔案系統使用 SQLite
> 只適用於低並行量，請參閱
> [SQLite 本身的指引](https://www.sqlite.org/useovernet.html)。如要處理實際
> 流量，請將相同的儲存區合約放入受控資料庫。

使用 PowerShell 7 和 Azure CLI 部署。 `az acr build` 會在
Azure 建置映像，因此你不需要 Docker：

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

指令碼會顯示 MCP URL，並在你的 PowerShell 工作階段中設定 `TWO_REPLICAS_TOKEN` 和
`TWO_REPLICAS_BOB_TOKEN` ，而不會顯示它們。

如要量度兩個暖啟動副本，只在量度期間提高最低副本數：

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

如要量度冷啟動，請等候應用程式縮減至零。縮減
會在冷卻時間後發生，因此請使用
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
然後再次執行用戶端。其第一個要求會包括副本啟動時間。

副本名稱取自 `CONTAINER_APP_REPLICA_NAME` 環境變數。
儲存區操作和追蹤關聯資料取自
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

在 Azure 入口網站量度實際成本：開啟 <strong>成本管理</strong> > **成本
分析<strong>, 將範圍設為你的資源群組，並按 </strong>計量項目**, 分組，然後使用
每日粒度。將結果與你的 `cost_estimate.py` 輸出比較，並調整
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

執行測試預期結果： `7 passed`。每項測試都會啟動一對獨立副本，因此
整個測試套件需時一兩分鐘。加入 `-s` 以查看延遲表格。

| 準則 | 測試 |
| --- | --- |
| 呼叫會在兩個程序之間交替進行，而來自其中一個副本的 handle 可在另一個副本上使用，無須工作階段標頭 | `test_calls_alternate_and_handle_works_on_both_replicas` |
| 另一個主體在兩個副本上都會被拒絕；沒有 token 的要求會收到 `401` | `test_other_principal_is_denied_on_either_replica` |
| 終止建立 handle 的副本，在另一個副本上繼續操作，重新啟動該副本，然後在兩個副本上讀取相同狀態；bob 仍會被拒絕 | `test_recycling_a_replica_preserves_authorized_state` |
| 提交後發生的崩潰會以新的 JSON-RPC 要求重試 `id` 並使用相同的操作索引鍵，不會產生重複項目；若以不同引數重用該索引鍵，則會遭拒絕 | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| 一個追蹤 ID 會連結負載平衡器和兩個副本；格式錯誤的 `traceparent` 要求會開始新的追蹤 | `test_traceparent_correlates_spans_across_replicas` |
| 量度冷啟動和暖啟動延遲、每個副本的要求數，以及儲存區操作；以三種方式計數，並輸入有標籤的估算 | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| 若副本綁定至 loopback 以外的位置，便會拒絕公開 fixture token | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

試試看：

- 為甚麼負載平衡器可以在連線錯誤時進行容錯移轉，但在已經
  送出要求後卻不能？
- 如果重試時重用操作索引鍵，但更改
  項目，會出現甚麼問題？
- 表格中的哪些數字會在 Azure 上改變，哪些會
  保持不變？

## 來源資料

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
- `Context.request_context.meta` 會傳遞用戶端的 `_meta`，包括
  `traceparent`: `src/mcp/server/mcpserver/context.py` 和
  `src/mcp/server/context.py`.
- 每個要求都會使用新的 JSON-RPC `id` ： `src/mcp/shared/jsonrpc_dispatcher.py`.
- 一個 `502` 會由負載平衡器呈現為 `MCPError` ，代碼為 `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure 方面的資料，請參閱 Microsoft Learn：

- [Ingress 概覽](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [工作階段親和性](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  和 [環境 Ingress 設定](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [縮放規則和副本限制](https://learn.microsoft.com/azure/container-apps/scale-app),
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

課程作者使用 `infra/main.bicep` (Bicep CLI 0.49.2 編譯並執行 lint，
沒有警告) 並剖析 `infra/deploy.ps1` 而沒有錯誤。未驗證項目：模板的
部署、映像建置、部署指令碼的執行、
Azure Files 上的 SQLite 鎖定、預算刪除、KQL 查詢、實際成本，
以及 Container Apps 或 Functions 如何處理長時間的 `subscriptions/listen`
資料流。

## 下一步

返回 [實驗 10：部署策略](../README.md)，或閱讀
[擴展無狀態 MCP 應用程式](../../../05-AdvancedTopics/mcp-scaling/README.md)
，了解適用於正式環境的模式。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->