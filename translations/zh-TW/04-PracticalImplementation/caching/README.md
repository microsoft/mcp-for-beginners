# 快取目錄，但不共用租戶資料

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **預估時間:** 45–60 分鐘，不含設定
與下載。請使用 CPython `3.13.17` 以及官方 `mcp` SDK `2.3.0`.

開始之前，請先完成 [分頁課程](../pagination/README.md).
本課程使用相同的目錄概念和相同的指令。

了解伺服器如何告知用戶端結果可以保持新鮮多久，以及誰可以
重複使用結果。接著觀察 SDK 用戶端如何從快取提供重複讀取。可執行的
伺服器 [伺服器](../../../../04-PracticalImplementation/caching/server.py) 與 [用戶端](../../../../04-PracticalImplementation/caching/client.py) 使用官方 SDK。
一個 [TypeScript 移植版本](typescript/README.md) 使用
TypeScript SDK 執行相同的情境。

## 學習目標

- 在結果上設定 `ttlMs` 與 `cacheScope` ，或從伺服器全域提示填入這些值。
- 預測哪些用戶端呼叫會送達伺服器，哪些會從快取提供，
  並透過計算請求數來證明。
- 為單次呼叫選擇 `cache_mode` 值： `use`, `refresh`，或 `bypass`.
- 共用快取儲存區時，讓私人結果留在單一授權情境內
  。
- 變更通知抵達時使仍新鮮的項目失效，並且絕不快取
  多次往返的 (MRTR) 重試。
- 分別測量提示前綴的穩定性與目錄快取命中率。

## 為何要快取？

用戶端常常會多次要求相同的清單或資源：每次模型回合之前、
重新連線之後，或使用者開啟面板時。如果答案沒有變更，每個請求
都會浪費時間與伺服器容量。
[快取規範](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
(SEP-2549) 允許伺服器在完整結果上附加兩個提示：

| 欄位 | 意義 | 本課程中的範例 |
| --- | --- | --- |
| `ttlMs` | 用戶端可將結果視為新鮮狀態的毫秒數。 `0` 表示立即過期。 | 目錄清單： `60000`。即時狀態： `0`. |
| `cacheScope` | `"public"` 若結果不含使用者專屬資料， `"private"` 若有則使用。 | 目錄項目： `public`。個人資料： `private`. |

伺服器 <strong>必須</strong> 在以下方法傳回的完整結果中包含這些提示：
`server/discover`、四個清單方法，以及 `resources/read`。來自
`input_required` 的結果
[多次往返交換](../../03-GettingStarted/18-multi-round-trip/README.md)
不可快取。

### TTL 不是輪詢間隔

請將 `ttlMs` 視為最佳食用期限，而不是鬧鐘。用戶端會在需要資料時檢查
新鮮度，只有在副本過期時才會重新擷取。
規範指出，用戶端 **SHOULD NOT** 將 TTL 視為輪詢間隔
以觸發自動背景重新擷取。若實作選擇
輪詢， **MUST** 套用抖動與退避。

冷、暖與過期測試會驗證這點：項目到期時，
請求數不會改變，直到程式碼再次讀取該項目為止。

## 執行完整範例

請在此目錄中使用 Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

用戶端會以子程序啟動伺服器、重複讀取一些資源，
並列印傳回的內容。每個伺服器回應都帶有一個數字，該數字會在每次
送達伺服器的讀取時遞增。數字重複表示該次讀取由用戶端的快取提供：
重複的數字表示該次讀取由用戶端快取提供：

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

實際輸出會縮排並分成多行。請這樣閱讀：

- 第二次讀取項目時命中快取，因此重複了回應 1。
- 即時狀態的 `ttlMs: 0`，因此兩次讀取都會送達伺服器。
- 第三次讀取個人資料時使用 `cache_mode="refresh"`。它會擷取回應 5
  並儲存，因此第四次讀取會重用回應 5。

如果 PowerShell 封鎖啟用程序，請在每個指令中使用 `.\.venv\Scripts\python.exe` 取代
。 `python` 。

## 了解伺服器

[server.py](../../../../04-PracticalImplementation/caching/server.py) 使用低階 SDK `Server` 並以兩種
方式設定提示：

- **伺服器全域提示.** `cache_hints={"resources/list": CacheHint(ttl_ms=60000, scope="public")}`
  會在每個 `resources/list` 頁面填入兩個欄位。規範要求
  同一清單的每個頁面都使用相同的 `cacheScope`，而伺服器全域提示
  可確保這點。
- **每個結果各自設定的值.** 此 `resources/read` 處理常式會傳回 `ttl_ms` 和
  `cache_scope` ，並在每個 `ReadResourceResult`上設定，因為每個 URI 都需要
  不同的值。處理常式設定的欄位一律優先於伺服器全域
  提示。

| 資源 | `ttlMs` | `cacheScope` | 原因 |
| --- | --- | --- | --- |
| `catalog://items/001`–`003` | `300000` | `public` | 所有人都相同，而且很少變更。 |
| `account://profile` | `30000` | `private` | 內容取決於提出請求的人。 |
| `status://live` | `0` | `private` | 每次讀取時都會變更。 |
| `report://export` | `30000` | `private` | 會先透過多次往返交換要求格式。無論提示內容為何，用戶端都不會快取。 |

`resources/list` 會一次傳回這六個資源中的三個，因此第二個
頁面會帶有游標 `catalog-v1:3`。個人資料和報告文字會指出
接收內容的 `build_server(caller=...)` 呼叫端。此引數代表
驗證中介軟體解析出的身分；預設值為「已
登入的使用者」。

只有在結果完全不含呼叫端專屬資訊時，才選擇 `public` 。
即使原始請求已驗證，共用閘道或 Proxy 仍可能將公開結果提供給任何使用者。
即使原始請求已通過驗證。

## 了解用戶端

SDK 預設會 `Client` 快取。 `Client(server, mode="2026-07-28")` 它使用
該用戶端專屬的私人記憶體內儲存區，並遵循伺服器提示。即使沒有
共用儲存區，在用戶端存續期間也要維持其授權情境不變。傳入
即可停用快取。 `cache=None` 以停用快取。

用戶端只會快取：

- 的 <strong>第一頁</strong> ，包括 `tools/list`, `prompts/list`, `resources/list`，以及
  `resources/templates/list`。帶有游標的續傳頁面一律會送達
  伺服器。空字串游標也算是游標，而不是第一
  頁。
- `resources/read` 結果，並以 URI 作為索引鍵。

傳入 `meta` 的呼叫一律會送達伺服器，接著取代
快取項目。

### 絕不快取 MRTR 重試

一次 [多次往返交換](../../03-GettingStarted/18-multi-round-trip/README.md)
會先以 `resultType: "input_required"`回應請求，接著用戶端再以
重試，並帶上 `inputResponses` 和 `requestState`。規範指出，帶有
的中間 `resultType: "input_required"` 結果不可快取，也不會帶有
快取提示。規範也指出，透過多次往返請求機制重試請求所產生的結果——也就是帶有
或
`inputResponses` 的請求—— `requestState`—**MUST NOT** 快取，因為這些結果取決於
未納入快取索引鍵的輸入。

`report://export` 說明了原因。它的最終結果帶有 `ttlMs: 30000` 和
`cacheScope: "private"`，但文字內容取決於使用者選擇的格式。
如果用戶端只以 URI 作為索引鍵快取該結果，下次讀取時便會重用
先前的答案，而不會再次提出請求。

Python SDK 用戶端會替你遵循此規則。它不會快取透過
取得的結果 `input_required`，而以
`input_responses` 或 `request_state` 作為初始值的呼叫一律會送達伺服器，不會
讀取或寫入快取。每一回合都會算作實際請求：讀取
兩次 `report://export` 會送達伺服器四次。

### 選擇快取模式

每個可快取的呼叫都接受一個 `cache_mode`:

| `cache_mode` | 讀取快取？ | 寫入快取？ | 適用情況 |
| --- | --- | --- | --- |
| `"use"` (預設) | 是 | 是 | 一般讀取。 |
| `"refresh"` | 否 | 是 | 你知道資料已變更，例如在自己的寫入操作之後。 |
| `"bypass"` | 否 | 否 | 你需要一次取得最新答案，但不想影響快取。 |

### 項目遭到逐出的情況

TTL 不是項目過期的唯一原因。用戶端也會在以下情況逐出項目：

- 當續傳游標傳回時，逐出清單的第一頁 `-32602`
  (`Invalid Params`)。規範指出，如果游標變成
  無效，用戶端 **SHOULD** 捨棄所有快取頁面，並從
  開頭重新擷取。
- 在串流上收到相符的變更事件時，逐出清單或資源
  `subscriptions/listen` 。
  [訂閱課程](../../03-GettingStarted/19-subscriptions/README.md)
  會介紹串流本身。

### 收到變更通知時使快取失效

規範指出，當收到相關通知時，如果快取回應仍然新鮮，該通知
會使 <strong>快取的</strong> 回應失效，並使其立即視為過期。在
中，變更 `2026-07-28`通知會透過
串流送達，因此只有在 `subscriptions/listen` 區塊開啟時才會收到通知。
區塊開啟期間 `client.listen(...)` 。

在 Python SDK 中，此失效處理會 <strong>自動進行</strong>. 你不需要撰寫任何
逐出程式碼。監聽串流開啟時，用戶端會先逐出相符項目，
再由你的迴圈接收事件：

| 事件 | SDK 逐出的項目 |
| --- | --- |
| 工具清單已變更 | 快取的 `tools/list` 第一頁。 |
| 提示清單已變更 | 快取的 `prompts/list` 第一頁。 |
| 資源清單已變更 | 快取的 `resources/list` 和 `resources/templates/list` 第一頁。清單變更不會逐出 `resources/read` 項目。 |
| 資源已更新 | 快取的 `resources/read` 僅限該 URI 的項目。 |

因此，事件發生後的下一次讀取只會送達伺服器一次，再下一次
讀取就會再次命中快取。如果你透過其他方式得知變更，
例如 webhook，請在下一次讀取時自行傳入 `cache_mode="refresh"` 。

`build_server(bus=...)` 會將 `subscriptions/listen` 處理常式連接到
記憶體內事件匯流排，因此測試可以在項目仍然新鮮時發布變更。
。

## 安全地共用快取儲存區

共用儲存區的閘道或多使用者主機必須區隔 **授權
情境**, 而不只是使用者。同一個主體可能有不同的範圍、
租戶、憑證或有效權限。規範指出，私人
快取 <strong>不得</strong> 在不同授權情境之間共用，包括
不同的存取權杖。

此處的 `AuthorizationContext` 輔助函式位於 [client.py](../../../../04-PracticalImplementation/caching/client.py) 會根據簽發者、主體、租戶、對象、有效範圍、憑證
識別資訊與授權政策修訂版本建立分區。它會在雜湊欄位之前先排序
範圍，因此範圍順序不會改變分區。
範圍順序不會影響分區。

此可執行的設定範例使用 **測試裝置，**, 不使用真實的
驗證。在應用程式中，請在驗證憑證
並解析有效權限後，從可信任的驗證與授權中介軟體填入每個欄位：
：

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

- `partition` 使用自訂儲存區時必須提供。絕不可只使用主體
  ID，也不可信任 `clientInfo`、工具引數或未驗證的權杖宣告來
  選擇分區。對欄位進行雜湊並不能驗證憑證，也不會授予權限。
- `credential_id` 是由可信任的中介軟體指派給
  單一已驗證憑證的不透明識別碼。即使主體
  和範圍不變，權杖輪替時也要變更。不要將持有人權杖放進快取索引鍵或記錄中。
- `policy_revision` 有效授權變更時也會變更，例如未簽發新權杖就撤銷權限。
  此範例使用以範圍為基礎的
  政策；請納入政策所依據的任何其他角色或宣告，或者
  如果無法可靠識別等效情境，請停用快取重用。
- 建立新的 `Client` ，每當 <strong>任何</strong> 這些
  情境欄位變更時，都使用新的分區，包括同一主體的範圍縮減情況。
  授權變更後，不要重用舊用戶端。
- `target_id` 識別伺服器。使用自訂儲存區時，若
  伺服器不是 URL（例如 stdio 子程序），就需要提供此識別資訊。

在查詢快取的私人資料前，請先驗證並授權。TTL
不會延長憑證的有效期限，也 `cacheScope` 不會取代
每個資源的存取控制。此實驗室中的設定檔文字和 context 值都是
固定測試資料；此實驗室不會實作權杖驗證器或權限服務。

> [!WARNING]
> `share_public=True` 會將伺服器標記為 `"public"` 的項目提供給所有
> 也啟用此功能的分區。只有在你信任伺服器會正確
> 標記結果時才啟用此功能。若私人結果被錯誤標記，就會在使用者
> 之間外洩。無論此設定為何，私人項目都不會共用。

## 計算送達伺服器的請求數

如果快取測試只檢查用戶端狀態，即使用戶端仍然
呼叫伺服器，或將一位呼叫者的資料提供給另一位，測試仍可能通過。此實驗室的
伺服器會記錄其處理常式收到的每個請求，記錄內容是 `(method, cursor or
URI)` 對 `Counters.requests`。TypeScript 移植版也保留相同的記錄
於 `RequestLog`。每項測試都會檢查此記錄，並使用測試時鐘
而不是等待 TTL 到期。

| 情境 | 送達伺服器的請求 | Python 測試 | TypeScript 測試 |
| --- | --- | --- | --- |
| 冷讀取 | 1 | `test_cold_warm_and_expired_reads_count_server_requests` | `cold, warm and expired reads count server requests` |
| TTL 內的暖讀取 | 額外 0 次 | 相同測試 | 相同測試 |
| 過期讀取 | 下次讀取時額外 1 次。單是到期不會送出任何請求。 | 相同測試 | 相同測試 |
| 不同的游標 | 第一頁 1 次，之後每次呼叫續傳都會再送 1 次，即使游標重複也一樣 | `test_each_distinct_cursor_reaches_the_server` | `the first-page walk is cached and each explicit cursor reaches the server` |
| 空游標 `""` | 1 次，以游標形式送出。它不會提供快取中的第一頁。 | 相同的 Python 測試，以及 [test_pagination.py](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | `an empty cursor reaches the server and a refresh restarts from the first page` |
| 共用儲存區中的呼叫者切換 | 私人設定檔每個授權 context 各 1 次，因此兩位呼叫者共 2 次。兩位呼叫者都不會看到對方的項目。 | `test_caller_switch_never_serves_another_contexts_private_entry` | `a caller switch never serves another context's private entry` |
| 清單仍有效時，資源清單發生變更 | 額外 1 次，僅一次。之後的讀取會再次命中快取，讀取項目也會繼續保留在快取中。 | `test_list_changed_invalidates_a_fresh_entry_once` | `a list change invalidates a fresh list entry once` |
| 資源已更新 | 僅針對該 URI 額外 1 次 | `test_resource_updated_invalidates_only_that_uri` | `a resource update invalidates only that URI` |
| MRTR 交換或預先設定的重試 | 每一輪、每一次都一樣：每次完成讀取送出 2 次，每次預先設定的重試送出 1 次 | `test_mrtr_results_and_seeded_retries_are_never_cached` | `MRTR rounds and seeded retries are never cached` |

這個 [TypeScript 移植版](typescript/README.md) 在計數上有幾處差異，你可以
從計數中看出來。它的用戶端在未提供游標的
`listResources()` 呼叫中會逐頁遍歷並快取合併後的清單，因此冷讀取清單會送出兩次
請求。它不會因為 `-32602`而清除快取頁面，因此實驗室會自行重新整理
這些頁面。它的 `readResource()` 也會快取透過
`input_required`取得的結果，因此 TypeScript 實驗室會在快取之外執行 MRTR 輪次。

### 另外衡量提示前綴的穩定性

目錄快取命中可省下一次 MCP 請求。模型提供者的提示快取
節省的是另一種成本：只有提示開頭與上次完全逐位元組相同時，才會重用運算結果。這是兩個不同的數值，因此
請分別衡量。
另行衡量。

[client.py](../../../../04-PracticalImplementation/caching/client.py) 會將目錄轉換成模型提示，並使用
`catalog_prompt_prefix()`。它會保留伺服器提供的順序，並排除
每次擷取時都會變動的內容。在五輪模型對話中 (分別是冷讀取、暖讀取、過期讀取，
清單變更後再暖讀取一次),
`test_prompt_prefix_stability_is_measured_separately_from_cache_hits`
會記錄這兩個數值：

| 衡量項目 | 五輪的結果 | 原因 |
| --- | --- | --- |
| 目錄快取命中率 | 第一頁讀取中有 2 次命中 | 到期和清單變更都會強制重新擷取。 |
| 穩定的提示前綴 | 1 個不同的前綴 | 目錄內容沒有變更，因此重新擷取後產生的位元組相同。 |
| 包含擷取時間戳記的前綴 | 5 個不同的前綴 | 即使命中快取，一個易變值也會使提示快取無法重用。 |

目錄快取命中率低，不代表提示快取就一定無法重用；而
命中率高也不保證提示快取能重用。練習：只根據目錄內容產生模型可見文字，
並維持順序穩定；不要將時間戳記和請求
ID 放進提示前綴。提示快取屬於模型提供者，
而非 MCP；此實驗室不會呼叫模型，也不會衡量提供者的快取。

### 證明隔離測試確實能失敗

練習：撰寫隔離測試後，破壞測試所保護的程式碼，
並確認測試因預期的原因而失敗。在
[client.py](../../../../04-PracticalImplementation/caching/client.py)中，將 `cache_partition()` 改成對
所有 context 都回傳相同字串，然後執行：

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_caching.py -k caller_switch
```

Bob 現在會收到 Alice 的快取設定檔，測試因此失敗。輸出
內容包含：

```text
AssertionError: assert 'Profile for ... (response 1)' == 'Profile for bob (response 2)'
  - Profile for bob (response 2)
  + Profile for alice (response 1)
```

繼續之前，請還原變更並再次執行測試。如果分區一律使用常數，測試仍然
通過，就無法證明呼叫者彼此隔離。

## 驗證行為

這些 [快取測試](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) 會使用真正的 SDK
用戶端連線至此伺服器。測試會使用測試時鐘，而不必等待。它們
會驗證以下事項：

- 清單提示會一直受到遵循，直到恰好經過 `ttlMs` 為止，之後才會重新擷取。
- 續傳頁面一律會送達伺服器，而過期的游標會清除
  快取中的第一頁。
- `ttlMs: 0`, `refresh`以及 `bypass` 的行為符合上表所述。
- 在共用儲存區中，第二個主體會重新擷取私人結果。若兩個用戶端都啟用
  `share_public` ，公開結果會重用，但
  私人結果不會。
- 只有在授權 context 相同時，同一主體才會重用私人項目。降低範圍、
  輪替憑證、變更政策修訂版本
  或更換租戶，都會強制重新讀取，即使 `share_public=True`.
- 冷讀取、暖讀取和過期讀取、不同游標、呼叫者切換、清單
  變更、資源更新和 MRTR 輪次所送出的請求數，都與
  [請求計數表](#count-the-requests-that-reach-the-server).
- 中記載的一致。提示前綴穩定性會與目錄快取命中率
  分開衡量：五輪中只有兩輪命中快取，但五輪使用的前綴都相同。
- 文件所示的用戶端會印出前面顯示的輸出。

這些 [分頁測試](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) 會檢查
空游標和未提供游標是否分開處理。

請在此目錄中執行 Python 測試套件：

```powershell
python -m pytest -q -p no:cacheprovider ..\samples\python\tests
```

若要在 TypeScript 中執行相同情境，請參閱
[TypeScript 移植版](typescript/README.md).

## 繼續學習

**請確認:** 伺服器回傳 `ttlMs: 300000` 的 `tools/list`。你的
用戶端是否應該呼叫 `tools/list` 每五分鐘一次？不需要。TTL 會告訴用戶端
其副本能保持有效多久。下次需要清單時，如果副本已過期，才重新擷取。
副本已過期。

接下來，請在
[訂閱教學](../../03-GettingStarted/19-subscriptions/README.md)中學習變更事件如何取代輪詢，或
返回 [實作指南](../README.md).

## 來源與出處

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/caching.py`,
  `src/mcp/client/client.py`以及 `src/mcp/server/caching.py`.
- `@modelcontextprotocol/client@2.4.0` 和 `@modelcontextprotocol/server@2.4.0`
  TypeScript 移植版的 [相關內容](typescript/README.md).
- [快取規格](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  以及 [2026-07-28 變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [分頁規格](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->