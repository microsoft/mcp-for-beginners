# 快取目錄而不共用租戶資料

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **預計時間:** 45–60 分鐘，不包括設定
及下載。請使用 CPython `3.13.17` 及官方 `mcp` SDK `2.3.0`.

開始前，請先完成 [分頁課程](../pagination/README.md).
課程使用相同的目錄概念及相同的指令。

了解伺服器如何告知用戶端結果可保持新鮮多久，以及誰可以
重用結果。然後查看 SDK 用戶端如何從快取提供重複讀取。可執行的
伺服器 [及](../../../../04-PracticalImplementation/caching/server.py) 用戶端 [均使用官方 SDK。](../../../../04-PracticalImplementation/caching/client.py) TypeScript 移植版本
會使用 [TypeScript SDK](typescript/README.md) 執行相同的情境。
學習目標

## 設定

- 及 `ttlMs` 作為結果的值，或從伺服器範圍提示填入這些值。 `cacheScope` 預測哪些用戶端呼叫會到達伺服器，哪些會由快取提供，
- 並透過計算請求數量證明。
  為單一呼叫選擇
- 值： `cache_mode` ，或 `use`, `refresh`在共用快取儲存區時，將私人結果限制在單一授權環境內。 `bypass`.
- 收到變更通知時，使仍新鮮的項目失效，並且絕不快取
  多次往返
- 重試。
  分別量度提示前綴穩定性及目錄快取命中率。 (為何要快取？) 用戶端往往會多次要求相同的清單或資源：每次模型回合之前、
- 重新連線之後，或用戶開啟面板時。如果答案沒有變更，每個請求都會浪費時間及伺服器容量。

## 快取規範

SEP-2549
允許伺服器為完整結果附加兩項提示：
欄位
[含義](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
(本課程中的範例) 用戶端可以將結果視為新鮮的毫秒數。

| 表示立即過期。 | 目錄清單： | 。即時狀態： |
| --- | --- | --- |
| `ttlMs` | 若結果不含任何使用者專屬資料， `0` 若包含使用者專屬資料。 | 目錄項目： `60000`。個人檔案： `0`. |
| `cacheScope` | `"public"` 伺服器 `"private"` 必須 | 為來自 `public`的完整結果包含這些提示，包括四個清單方法及 `private`. |

。來自 <strong>多次往返交換</strong> 的
`server/discover`結果不可快取。 `resources/read`TTL 並非輪詢間隔
`input_required` 請將
[視為最佳食用日期，而不是鬧鐘。用戶端在需要資料時檢查](../../03-GettingStarted/18-multi-round-trip/README.md)
新鮮度，只有副本過期時才會重新擷取。

### 規範指出用戶端

不應 `ttlMs` 將 TTL 視為觸發自動背景重新擷取的輪詢間隔。若實作選擇
進行輪詢
則必須 **套用抖動及退避。** 冷、熱及過期測試會驗證這一點：項目過期時，
在你的程式碼再次讀取項目之前，請求數量不會改變。
執行完整範例 **在此目錄中，使用 Python** 用戶端會以子程序方式啟動伺服器，多次讀取部分資源，然後列印傳回的內容。每個伺服器回應都附有一個數字，該數字會在每次讀取到達伺服器時遞增。重複的數字表示該次讀取由用戶端快取提供：

實際輸出會縮排並分成多行。請按以下方式理解：
第二次讀取項目是快取命中，因此重複回應 1。

## 即時狀態的

，所以兩次讀取都會到達伺服器。 `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

第三次讀取個人檔案時使用
。它擷取回應 5
並將其儲存，因此第四次讀取會重用回應 5。
如果 PowerShell 阻止啟用環境，請在每個指令中使用

```json
{
  "supported_versions": ["2026-07-28"],
  "catalog": {"ttl_ms": 60000, "cache_scope": "public"},
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ]
}
```

代替

- 了解伺服器
- server.py `ttlMs: 0`使用低階 SDK
- 並以兩種方式設定提示： `cache_mode="refresh"`伺服器範圍提示
  會為每個

頁面填入兩個欄位。規範要求同一清單的 `.\.venv\Scripts\python.exe` 每一頁使用相同的
，而伺服器範圍提示 `python` 可確保這點。

## 每個結果的值

[處理常式會傳回](../../../../04-PracticalImplementation/caching/server.py) 及 `Server` ，並在每個
上設定這些值，因為每個 URI 需要

- **不同的值。處理常式設定的欄位一律優先於伺服器範圍.** `cache_hints={"resources/list": CacheHint(ttl_ms=60000, scope="public")}`
  提示。 `resources/list` 資源
  原因 `cacheScope`所有人看到的內容相同，而且極少變更。
  內容取決於提出請求的人。
- **每次讀取都會變更。.** 會先透過多次往返交換要求一種格式。無論提示如何設定，用戶端都不會快取此格式。 `resources/read` 會一次傳回六項資源，每次三項，因此第二 `ttl_ms` 頁會有游標
  `cache_scope` 。個人檔案及報告文字會指出 `ReadResourceResult`接收方。該引數代表驗證中介軟件解析出的身分；預設為「已
  登入的使用者」。
  只有結果完全不含與呼叫者相關的資訊時，才選擇

| 共用閘道或代理伺服器可以向任何使用者提供公開結果，即使原始請求已通過驗證也一樣。 | `ttlMs` | `cacheScope` | 了解用戶端 |
| --- | --- | --- | --- |
| `catalog://items/001`–`003` | `300000` | `public` | SDK 預設會 |
| `account://profile` | `30000` | `private` | 快取。 |
| `status://live` | `0` | `private` | 使用 |
| `report://export` | `30000` | `private` | 該用戶端專屬的記憶體內儲存區，並遵循伺服器提示。即使不使用 |

`resources/list` 共用儲存區，用戶端的整個生命週期內也應維持其授權環境固定。傳入
即可關閉快取。 `catalog-v1:3`用戶端只會快取：
清單的 `build_server(caller=...)` 第一頁
，以及
。帶有游標的後續頁面一律會到達伺服器。空字串游標也算是游標，而不是第一頁。

結果，並以 URI 作為索引鍵。 `public` 傳入
的呼叫一律會到達伺服器，然後取代快取項目。
絕不快取 MRTR 重試

## 多次往返交換

會先以 `Client` 回覆請求，然後用戶端會以 `Client(server, mode="2026-07-28")` 及
重試。規範指出，帶有
的中間結果不可快取，也不會附帶快取提示。規範亦指出，透過多次往返請求機制重試請求所產生的結果，也就是帶有
或 `cache=None` 的請求，

絕不可

- 快取，因為這些結果取決於未納入快取索引鍵的輸入。 **會說明原因。其最終結果帶有** 及 `tools/list`, `prompts/list`, `resources/list`，但文字內容取決於使用者選擇的格式。
  `resources/templates/list`如果用戶端只按 URI 快取，下一次讀取便會重用上一個答案，而不會再次提出請求。
  Python SDK 用戶端會代你遵守此規則。它絕不會快取透過
  取得的結果；以
- `resources/read` 或

作為初始值的呼叫，一律會到達伺服器，而不會讀取或寫入快取。每一輪都算作真正的請求：讀取 `meta` 兩次會到達伺服器四次。
選擇快取模式

### 每個可快取呼叫都接受一個

讀取快取？ [寫入快取？](../../03-GettingStarted/18-multi-round-trip/README.md)
適用情況 `resultType: "input_required"`預設
是 `inputResponses` 是 `requestState`一般讀取。
否 `resultType: "input_required"` 是
你知道資料已變更，例如在你自行寫入資料之後。
否
`inputResponses` 否 `requestState`—**你需要一次性取得最新答案，而不影響快取。** 項目遭淘汰時
TTL 並非項目變舊的唯一原因。用戶端亦會在以下情況淘汰項目：

`report://export` 清單的延續游標傳回 `ttlMs: 30000` 時，清單的第一頁。規範指出，如果游標失效，用戶端
`cacheScope: "private"`應
捨棄所有已快取頁面，並從頭重新擷取。
收到

串流上的相符變更事件時，清單或資源亦會被淘汰。
訂閱課程 `input_required`會介紹串流本身。
`input_responses` 收到變更通知時使快取失效 `request_state` 規範指出，收到相關通知時，如果快取回應仍然新鮮，該通知
會使
已快取的回應失效，並應將其視為立即過期。在 `report://export` 中，變更通知會透過

### 串流傳送，因此只有在

區塊開啟時才會收到通知。 `cache_mode`:

| `cache_mode` | 在 Python SDK 中，這種失效處理會 | 自動 | 執行。你無須編寫任何 |
| --- | --- | --- | --- |
| `"use"` (淘汰程式碼。監聽串流開啟期間，用戶端會在你的迴圈收到事件之前淘汰相符項目：) | 事件 | SDK 淘汰的項目 | 工具清單已變更 |
| `"refresh"` | 已快取的 | 第一頁。 | 提示清單已變更 |
| `"bypass"` | 已快取的 | 第一頁。 | 資源清單已變更 |

### 已快取的

及

- 第一頁。清單變更不會淘汰 `-32602`
  (`Invalid Params`)項目。
  資源已更新 **只會淘汰該 URI 對應的已快取** 項目。
  因此，事件後的下一次讀取只會恰好到達伺服器一次，再下一次讀取便會再次命中快取。如果你透過其他方式得知變更，例如 webhook，請在下一次讀取時自行傳入
- 。
  `subscriptions/listen` 會將處理常式
  [連接至](../../03-GettingStarted/19-subscriptions/README.md)
  記憶體內的事件匯流排，因此測試可以在項目仍然新鮮時發佈變更。

### 安全地共用快取儲存區

共用儲存區的閘道或多使用者主機必須區分
授權 <strong>環境</strong> 而不只是使用者。同一主體可能具有不同的範圍、租戶、憑證或有效權限。規範指出，私人快取
不得 `2026-07-28`在不同授權環境之間共用，包括
不同的存取權杖。 `subscriptions/listen` 中的
輔助程式會從簽發者、主體、租戶、對象、有效範圍、憑證 `client.listen(...)` 識別碼及授權政策修訂版本建立分區。它會在雜湊欄位前排序範圍，因此範圍順序不會改變分區。

這個可執行的設定範例使用 <strong>測試固定資料</strong>. 而非真實
驗證。在應用程式中，請在驗證憑證並解析有效權限後，從受信任的驗證及授權中介軟件填入每個欄位：
使用自訂儲存區時必須提供

| 。切勿只使用主體 ID，也不要信任 | 、工具引數或未經驗證的權杖聲明來選擇分區。對欄位進行雜湊並不會驗證憑證或授予權限。 |
| --- | --- |
| 是由受信任的中介軟件指派的不透明識別碼，代表一項已驗證的憑證。即使主體及範圍沒有變更，在權杖輪替時也要變更此識別碼。切勿將持有者權杖放入快取索引鍵或記錄中。 | 會在有效授權變更時改變，例如撤銷權限但未更換權杖。本範例使用以範圍為基礎的政策；請納入政策所依據的任何其他角色或聲明；如果無法可靠識別相等的環境，則停用快取重用。 `tools/list` 每當 |
| 其中 | 任何 `prompts/list` 一個環境欄位變更時，都要使用新的分區建立新的 |
| ，包括同一主體的範圍縮減。 | 授權變更後，切勿重用舊用戶端。 `resources/list` 快取 TTL `resources/templates/list` 快取鍵 `resources/read` 伺服器提示 |
| 資源 URI | 使用者資料 `resources/read` 公共資源 |

使用者
快取存活時間
快取項目 `cache_mode="refresh"` 即時狀態

`build_server(bus=...)` 目前狀態 `subscriptions/listen` 重讀
重新整理
使用者特定

## 個人資料

日誌 **目錄項目
全域設定**, 資料變更
新增
更新 <strong>刪除</strong> 撤銷
失效

通知事件 `AuthorizationContext` 推送 [訂閱](../../../../04-PracticalImplementation/caching/client.py) 串流
快取失效
重新擷取
伺服器請求

用戶端請求 <strong>背景輪詢</strong>, 抖動
退避
延續游標
分頁

```python
from mcp.client.caching import CacheConfig, InMemoryResponseCacheStore
from client import AuthorizationContext

context = AuthorizationContext(
    issuer="https://issuer.example",
    subject="alice",
    tenant="team-a",
    audience="https://contoso.example/mcp",
    scopes=frozenset({"profile:read"}),
    credential_id="fixture-credential-1",
    policy_revision="fixture-policy-1",
)
store = InMemoryResponseCacheStore()
cache = CacheConfig(
    store=store,
    partition=context.cache_partition(),
    target_id="https://contoso.example/mcp",
)
```

- `partition` 授權分區
  租戶識別碼 `clientInfo`主體識別碼
  有效範圍
- `credential_id` 憑證識別碼
  授權政策版本
  存取權杖
- `policy_revision` 雜湊
  中介軟件
  權限
  範圍排序
- 私人快取 `Client` 共用快取 <strong>快取儲存區</strong> 記憶體內快取
  本機快取
  代理快取
- `target_id` 識別伺服器。使用自訂儲存區時必須提供，尤其當
  伺服器不是 URL，例如 stdio 子程序。

先認證及授權，再查找已快取的私人資料。TTL
不會延長憑證的有效期，也 `cacheScope` 不會取代
每項資源的存取控制。本實驗的設定檔文字和上下文值是
固定測試資料；本實驗不會實作權杖驗證器或權限服務。

> [!WARNING]
> `share_public=True` 會提供伺服器標示為 `"public"` 予每個
> 同時啟用此設定的分區。只應對你信任會正確
> 標示結果的伺服器啟用此設定。錯誤標示的私人結果可能會在使用者之間
> 洩漏。無論此設定為何，私人項目都不會共用。

## 計算送達伺服器的請求數

只檢查用戶端狀態的快取測試，即使用戶端仍然
呼叫伺服器，或將一位呼叫者的資料提供給另一位，也可能通過。本實驗的
伺服器會記錄其處理常式收到的每個請求，記錄形式為 `(method, cursor or
URI)` 配對，位於 `Counters.requests`。TypeScript 移植版本會在
中保留相同的記錄。每項測試都會檢查該記錄，並使用測試時鐘 `RequestLog`而不是等待 TTL 到期。
而不是等待 TTL 到期。

| 情境 | 送達伺服器的請求數 | Python 測試 | TypeScript 測試 |
| --- | --- | --- | --- |
| 冷讀取 | 1 | `test_cold_warm_and_expired_reads_count_server_requests` | `cold, warm and expired reads count server requests` |
| TTL 內的暖讀取 | 額外 0 次 | 相同測試 | 相同測試 |
| 已過期的讀取 | 下次讀取時額外 1 次。單是過期不會發送請求。 | 相同測試 | 相同測試 |
| 不同游標 | 第一頁 1 次，其後每次延續呼叫都會額外 1 次，即使游標重複也一樣 | `test_each_distinct_cursor_reaches_the_server` | `the first-page walk is cached and each explicit cursor reaches the server` |
| 空游標 `""` | 1 次，以游標形式送出。它不會提供已快取的第一頁。 | 相同的 Python 測試，另有 [test_pagination.py](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | `an empty cursor reaches the server and a refresh restarts from the first page` |
| 共用儲存區上的呼叫者切換 | 私人設定檔會按每個授權上下文各送出 1 次，因此兩位呼叫者共 2 次。雙方都不會看到對方的項目。 | `test_caller_switch_never_serves_another_contexts_private_entry` | `a caller switch never serves another context's private entry` |
| 資源清單在仍新鮮時發生變更 | 額外 1 次，僅此一次。之後的讀取會再次命中快取，而已讀取的項目仍會保留在快取中。 | `test_list_changed_invalidates_a_fresh_entry_once` | `a list change invalidates a fresh list entry once` |
| 資源已更新 | 只針對該 URI 額外 1 次 | `test_resource_updated_invalidates_only_that_uri` | `a resource update invalidates only that URI` |
| MRTR 交換或預先設定的重試 | 每輪、每次都一樣：每次完成的讀取 2 次，每次預先設定的重試 1 次 | `test_mrtr_results_and_seeded_retries_are_never_cached` | `MRTR rounds and seeded retries are never cached` |

此 [TypeScript 移植版本](typescript/README.md) 有一些差異，你可以
從計數中看到。其用戶端在沒有游標的
`listResources()` 呼叫中會走訪每一頁並快取合併後的清單，因此冷讀取清單會發出兩個
請求。它不會在 `-32602`時逐出已快取的頁面，因此本實驗會自行重新整理
這些頁面。它的 `readResource()` 亦會快取透過
`input_required`取得的結果，因此 TypeScript 實驗會在快取外執行 MRTR 回合。

### 分開量度提示前綴的穩定性

目錄快取命中可節省一次 MCP 請求。模型供應商的提示快取
節省的是另一回事：只有提示開頭與上次完全逐字節相同時，才會重用運算。這是兩個不同的數字，所以
請分開量度。
請分開量度。

[client.py](../../../../04-PracticalImplementation/caching/client.py) 會將目錄呈現為模型提示，並使用
`catalog_prompt_prefix()`。它會保留伺服器的順序，並省略
每次擷取時都會變動的內容。在五輪模型對話中 (冷讀取、暖讀取、過期、
清單變更後，再次暖讀取),
`test_prompt_prefix_stability_is_measured_separately_from_cache_hits`
會記錄兩個數字：

| 量度項目 | 五輪的結果 | 原因 |
| --- | --- | --- |
| 目錄快取命中率 | 第一頁讀取中 2 次命中 | 過期和清單變更都會強制重新擷取。 |
| 穩定的提示前綴 | 1 個不同的前綴 | 目錄內容沒有變更，因此重新擷取後呈現的位元組仍相同。 |
| 包含擷取時間戳記的前綴 | 5 個不同的前綴 | 即使命中快取，一個易變值也會令提示快取無法重用。 |

目錄命中率偏低，不一定會令你無法重用提示快取；而
命中率高也不代表一定可以。練習：只根據目錄內容呈現模型所需文字，並保持順序穩定，且不要將時間戳記和請求
ID 放入提示前綴。提示快取屬於模型供應商，
而非 MCP；本實驗不會呼叫模型，也不會量度供應商的快取。
而非 MCP；本實驗不會呼叫模型，也不會量度供應商的快取。

### 證明隔離測試確實能失敗

練習：編寫隔離測試後，破壞它所保護的程式碼，並
確認測試會因你預期的原因而失敗。在
[client.py](../../../../04-PracticalImplementation/caching/client.py)中，將 `cache_partition()` 改為對
所有上下文都傳回相同字串，然後執行：

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_caching.py -k caller_switch
```

Bob 現在會收到 Alice 已快取的設定檔，測試亦會失敗。輸出
包括：

```text
AssertionError: assert 'Profile for ... (response 1)' == 'Profile for bob (response 2)'
  - Profile for bob (response 2)
  + Profile for alice (response 1)
```

繼續之前，還原變更並再次執行測試。如果分區值固定時測試仍然
通過，就不能證明呼叫者彼此隔離。

## 驗證行為

這些 [快取測試](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) 會使用真實 SDK 用戶端連線至此伺服器。它們會使用測試時鐘，而不用等待。它們
會驗證以下項目：
會驗證以下項目：

- 清單提示會一直遵守，直至 `ttlMs` 經過指定時間，然後重新擷取。
- 延續頁面一定會送達伺服器，而過時的游標會逐出已快取的
  第一頁。
- `ttlMs: 0`, `refresh`以及 `bypass` 的行為符合上表所述。
- 在共用儲存區中，第二個主體會重新擷取私人結果。在兩個用戶端都啟用
  `share_public` 後，公開結果會重用，但
  私人結果不會。
- 只有授權上下文相同時，相同主體才會重用私人項目。權限範圍縮減、憑證輪替、政策修訂變更
  或租戶不同，都會強制重新讀取，即使
  已啟用亦然。 `share_public=True`.
- 冷讀取、暖讀取和過期讀取、不同游標、呼叫者切換、清單
  變更、資源更新及 MRTR 回合，所發送的請求數都與
  [請求數表格](#count-the-requests-that-reach-the-server).
- 完全一致。提示前綴穩定性會與目錄快取命中率分開量度：
  五輪中只有兩輪命中快取，但五輪都使用同一個前綴。
- 文件中展示的用戶端會列印先前所示的輸出。

這些 [分頁測試](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) 會檢查
空游標與省略游標是否分開處理。

請在此目錄執行 Python 測試套件：

```powershell
python -m pytest -q -p no:cacheprovider ..\samples\python\tests
```

如要在 TypeScript 中執行相同情境，請參閱
[TypeScript 移植版本](typescript/README.md).

## 繼續學習

**檢查:** 伺服器傳回 `ttlMs: 300000` ，有效期為 `tools/list`。你的
用戶端應否每五分鐘呼叫一次？不應。TTL 表示 `tools/list` 其副本會保持新鮮的時間。下次需要清單時，若副本已過期，便重新擷取。
其副本會保持新鮮的時間。下次需要清單時，若副本已過期，便重新擷取。
其副本會保持新鮮的時間。下次需要清單時，若副本已過期，便重新擷取。

接下來，了解變更事件如何在
[訂閱課程](../../03-GettingStarted/19-subscriptions/README.md)中取代輪詢，或
返回 [實作練習](../README.md).

## 來源出處

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/caching.py`,
  `src/mcp/client/client.py`以及 `src/mcp/server/caching.py`.
- `@modelcontextprotocol/client@2.4.0` 和 `@modelcontextprotocol/server@2.4.0`
  的 [TypeScript 移植版本](typescript/README.md).
- [快取規格](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  以及 [2026-07-28 變更日誌](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [分頁規格](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->