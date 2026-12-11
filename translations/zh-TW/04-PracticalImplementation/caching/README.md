# 快取目錄，但不共用租戶資料

本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **預估時間:** 45–60 分鐘，不含設定
與下載。請使用 CPython `3.13.17` 以及官方 `mcp` SDK `2.3.0`.

開始前，請先完成 [分頁課程](../pagination/README.md).
本課程使用相同的目錄概念與指令。

了解伺服器如何告知用戶端結果的新鮮期限，以及誰可以
重複使用結果。接著觀察 SDK 用戶端如何從快取提供重複讀取。可執行的
伺服器 [伺服器](../../../../04-PracticalImplementation/caching/server.py) 和 [用戶端](../../../../04-PracticalImplementation/caching/client.py) 使用官方 SDK。
TypeScript [移植版本](typescript/README.md) 以
TypeScript SDK 執行相同情境。

## 學習目標

- 在結果上設定 `ttlMs` 與 `cacheScope` ，或從伺服器層級提示填入這些值。
- 預測哪些用戶端呼叫會送達伺服器，哪些會由快取提供，
  並藉由計算請求數量加以證明。
- 為單次呼叫選擇 `cache_mode` 值： `use`, `refresh`，或 `bypass`.
- 當快取儲存區共用時，將私人結果限制在單一授權情境內
  。
- 收到變更通知時使仍新鮮的項目失效，絕不快取
  多次往返 (MRTR) 重試。
- 分別測量提示前綴穩定性與目錄快取命中率。

## 為什麼要快取？

用戶端通常會多次要求相同的清單或資源：每次
模型回合之前、重新連線之後，或使用者開啟面板時。如果答案
沒有變更，每次請求都會浪費時間與伺服器資源。
[快取規範](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
(SEP-2549) 允許伺服器在完整結果上附加兩個提示：

| 欄位 | 意義 | 本課程中的範例 |
| --- | --- | --- |
| `ttlMs` | 用戶端可將結果視為新鮮的毫秒數。 `0` 代表立即過期。 | 目錄清單： `60000`。即時狀態： `0`. |
| `cacheScope` | `"public"` 若結果不含使用者專屬資料， `"private"` 若含有使用者專屬資料。 | 目錄項目： `public`。個人資料： `private`. |

伺服器 <strong>必須</strong> 在以下項目的完整結果中包含這些提示：
`server/discover`、四種清單方法，以及 `resources/read`。來自
`input_required` 多次往返交換的結果
[多次往返交換](../../03-GettingStarted/18-multi-round-trip/README.md)
不可快取。

### TTL 不是輪詢間隔

請將 `ttlMs` 視為賞味期限，而非鬧鐘。用戶端會在需要資料時檢查
新鮮度，只有副本過期時才會重新擷取。
規範指出，用戶端 <strong>不應</strong> 將 TTL 視為會觸發自動背景重新擷取的輪詢間隔
。選擇進行輪詢的實作
輪詢時 <strong>必須</strong> 套用抖動與退避。

冷啟動、暖快取與過期測試會驗證這一點：項目過期後，
在你的程式碼再次讀取該項目之前，請求數量不會改變。

## 執行完整範例

在此目錄中，使用 Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

用戶端會以子處理程序啟動伺服器，重複讀取部分資源，
並列印回傳內容。每個伺服器回應都帶有一個數字，
每次送達伺服器的讀取都會使數字遞增。數字重複表示
該次讀取由用戶端的快取提供：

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

實際輸出會縮排成更多行。請依以下方式判讀：

- 第二次讀取項目是快取命中，因此重複回應 1。
- 即時狀態的 `ttlMs: 0`，因此兩次讀取都會送達伺服器。
- 第三次讀取個人資料時使用 `cache_mode="refresh"`。它會擷取回應 5
  並儲存，因此第四次讀取會重用回應 5。

如果 PowerShell 封鎖啟用作業，請在每個指令中使用 `.\.venv\Scripts\python.exe` 取代
。 `python` 。

## 了解伺服器

[server.py](../../../../04-PracticalImplementation/caching/server.py) 使用低階 SDK `Server` ，並以兩種
方式設定提示：

- **伺服器層級提示.** `cache_hints={"resources/list": CacheHint(ttl_ms=60000, scope="public")}`
  會為每個 `resources/list` 分頁填入兩個欄位。規範要求
  同一清單的每個分頁都使用相同的 `cacheScope`，伺服器層級提示
  可確保這一點。
- **每個結果各自設定值.** 處理常式會 `resources/read` 回傳 `ttl_ms` 和
  `cache_scope` ，每個 `ReadResourceResult`都會設定不同的值。處理常式設定的欄位永遠優先於伺服器層級
  提示。
  。

| 資源 | `ttlMs` | `cacheScope` | 原因 |
| --- | --- | --- | --- |
| `catalog://items/001`–`003` | `300000` | `public` | 所有人看到的內容相同，而且很少變更。 |
| `account://profile` | `30000` | `private` | 內容取決於請求者。 |
| `status://live` | `0` | `private` | 每次讀取都會變更。 |
| `report://export` | `30000` | `private` | 會先透過多次往返交換要求格式。無論提示如何設定，用戶端都不會快取。 |

`resources/list` 每次傳回六個資源，分成三個一組，因此第二個
頁面會有游標 `catalog-v1:3`。個人資料與報告文字會指出
接收內容的呼叫者。此引數代表 `build_server(caller=...)` 你的驗證中介軟體解析出的身分；預設為「已
登入的使用者」。
。

只有在結果完全不含呼叫者專屬資訊時，才選擇 `public` 。
共用閘道或 Proxy 可以將公開結果提供給任何使用者，即使
原始請求已通過驗證也一樣。

## 了解用戶端

SDK `Client` 預設會快取。 `Client(server, mode="2026-07-28")` 它會使用
該用戶端專屬的記憶體內儲存區，並遵循伺服器的提示。即使沒有
共用儲存區，在用戶端的生命週期內也應固定其授權情境。傳入
即可關閉快取。 `cache=None` 。

用戶端只會快取：

- 清單的 <strong>第一頁</strong> ，包括 `tools/list`, `prompts/list`, `resources/list`與
  `resources/templates/list`。帶有游標的後續頁面一定會送達伺服器。空字串游標也算是游標，並非
  第一頁。
  。
- `resources/read` 結果，並以 URI 作為索引鍵。

傳入 `meta` 的呼叫一定會送達伺服器，接著取代
快取項目。

### 絕不快取 MRTR 重試

一次 [多次往返交換](../../03-GettingStarted/18-multi-round-trip/README.md)
會先以 `resultType: "input_required"`回應請求，接著用戶端再以
重試 `inputResponses` 以及 `requestState`。規範指出，含有
的中間 `resultType: "input_required"` 結果不可快取，也不帶有快取提示。規範也指出，透過多次往返請求機制重試請求所產生的結果，也就是帶有
或
的請求，
`inputResponses` 以及 `requestState`—<strong>絕不可</strong> 快取，因為這類結果取決於不屬於快取索引鍵的
輸入。

`report://export` 說明了原因。它的最終結果帶有 `ttlMs: 30000` 與
`cacheScope: "private"`，但文字內容取決於使用者選擇的格式。
如果用戶端只以 URI 為索引鍵快取結果，下次讀取就會重用
先前的答案，而不會再次詢問。

Python SDK 用戶端會替你遵守這項規則。它絕不會快取透過
取得的結果；而以 `input_required`或
`input_responses` 做為初始值的呼叫 `request_state` 一定會送達伺服器，不會讀取或寫入快取。
每一輪都算是真正的請求：讀取
兩次 `report://export` 會送達伺服器四次。

### 選擇快取模式

每個可快取的呼叫都接受一個 `cache_mode`:

| `cache_mode` | 讀取快取？ | 寫入快取？ | 適用情況 |
| --- | --- | --- | --- |
| `"use"` (預設) | 是 | 是 | 一般讀取。 |
| `"refresh"` | 否 | 是 | 你知道資料已變更，例如完成自己的寫入操作後。 |
| `"bypass"` | 否 | 否 | 你需要一次即時的新答案，但不想影響快取。 |

### 項目遭到逐出時

TTL 並非項目變成過期的唯一原因。用戶端也會逐出：

- 當後續游標傳回 `-32602`
  (`Invalid Params`)時，清單的第一頁。規範指出，如果游標變成
  無效，用戶端 <strong>應</strong> 捨棄所有快取頁面，並從
  開頭重新擷取。
- 在
  `subscriptions/listen` 串流上收到符合條件的變更事件時，逐出清單或資源。
  [訂閱課程](../../03-GettingStarted/19-subscriptions/README.md)
  會介紹串流本身。

### 收到變更通知時使快取失效

規範指出，當相關通知送達時，若快取回應仍然新鮮，該通知
會使快取 **回應失效，並應立即視為過期。在** 中，變更
通知會透過 `2026-07-28`串流傳送，因此只有在
區塊開啟時，才會收到通知。 `subscriptions/listen` 。
。 `client.listen(...)` 。

在 Python SDK 中，這項失效處理會 <strong>自動</strong>. 完成。你不需要撰寫任何
逐出程式碼。當監聽串流保持開啟時，用戶端會在你的迴圈收到事件之前，逐出符合條件的
項目：

| 事件 | SDK 逐出的項目 |
| --- | --- |
| 工具清單已變更 | 快取的 `tools/list` 第一頁。 |
| 提示清單已變更 | 快取的 `prompts/list` 第一頁。 |
| 資源清單已變更 | 快取的 `resources/list` 與 `resources/templates/list` 第一頁。清單變更不會逐出 `resources/read` 項目。 |
| 資源已更新 | 只會逐出該 URI 的快取 `resources/read` 項目。 |

因此，事件後的下一次讀取只會恰好送達伺服器一次，而
再下一次讀取就會再次命中暖快取。如果你透過其他方式得知變更，
例如 Webhook，請在下一次讀取時自行傳入 `cache_mode="refresh"` 。

`build_server(bus=...)` 會將 `subscriptions/listen` 處理常式連接至
記憶體內事件匯流排，因此測試可以在項目仍新鮮時
發布變更。

## 安全地共用快取儲存區

共用儲存區的閘道或多使用者主機必須區隔 **授權
情境**, 而不只是使用者。同一個主體可能具有不同範圍、
租戶、認證或有效權限。規範指出，私人
快取 <strong>不得</strong> 跨授權情境共用，包括使用
不同存取權杖的情況。

中的 `AuthorizationContext` 輔助函式 [client.py](../../../../04-PracticalImplementation/caching/client.py) 會根據簽發者、主體、租戶、受眾、有效範圍、認證
身分與授權原則修訂版建立分區。它會在雜湊處理
欄位前先排序範圍，因此範圍順序不會改變分區。
。

這個可執行的設定範例使用 <strong>測試固定資料</strong>, ，而非真實的
驗證。在應用程式中，應在憑證通過驗證且解析出有效權限後，從可信任的
驗證與授權中介軟體填入所有欄位：
。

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
  選擇分區。對欄位進行雜湊不等於驗證憑證或授予權限。
- `credential_id` 是由可信任的中介軟體指派給
  單一已驗證憑證的不透明識別碼。即使主體與範圍未變，權杖
  輪替時也要變更此值。不要將 Bearer 權杖放進快取索引鍵或記錄中。
- `policy_revision` 當有效授權變更時也會變更，例如未簽發新權杖但撤銷了
  權限。本範例使用以範圍為基礎的原則；請納入原則所依據的任何
  其他角色或宣告；若無法可靠識別等效情境，請停用快取重用。
  。
- 當分區有所變更時，請使用新的分區 `Client` 建立新的 **，只要這些** 中的任何一項
  情境欄位變更，包括同一主體的範圍縮減。
  授權變更後，請勿重用舊用戶端。
- `target_id` 識別伺服器。使用自訂儲存區時，若
  伺服器不是 URL（例如 stdio 子程序），就必須提供此值。

查詢快取的私人資料前，請先驗證身分並授權。TTL
不會延長憑證的有效期限，也 `cacheScope` 無法取代
每個資源的存取控制。本實驗室的設定檔文字和情境值是
測試資料；本實驗室不會實作權杖驗證器或權限服務。

> [!WARNING]
> `share_public=True` 會將伺服器標記為 `"public"` 的項目提供給每個
> 也啟用此功能的分區。只有在你信任伺服器會正確
> 標記結果時才啟用。若私人結果被錯誤標記，就會在使用者之間
> 外洩。無論此設定為何，私人項目都不會共用。

## 計算送達伺服器的請求數

只檢查用戶端狀態的快取測試，即使通過，也可能是因為用戶端仍在
呼叫伺服器，或是將一位呼叫者的資料提供給另一位。本實驗室的
伺服器會記錄其處理常式收到的每個請求，並以 `(method, cursor or
URI)` 配對形式記錄於 `Counters.requests`。TypeScript 移植版會將相同記錄保存在
中。每個測試都會檢查這筆記錄，並使用測試時鐘 `RequestLog`而不是等待 TTL 到期。
而不是等待 TTL 到期。

| 情境 | 送達伺服器的請求 | Python 測試 | TypeScript 測試 |
| --- | --- | --- | --- |
| 冷讀取 | 1 | `test_cold_warm_and_expired_reads_count_server_requests` | `cold, warm and expired reads count server requests` |
| TTL 內的暖讀取 | 再多 0 次 | 相同測試 | 相同測試 |
| 過期讀取 | 下次讀取時再多 1 次。光是到期不會送出請求。 | 相同測試 | 相同測試 |
| 不同游標 | 第一頁 1 次，之後每次呼叫取得後續頁面都再 1 次，即使重複使用游標也一樣 | `test_each_distinct_cursor_reaches_the_server` | `the first-page walk is cached and each explicit cursor reaches the server` |
| 空游標 `""` | 1 次，以游標形式送出。這不會提供快取中的第一頁。 | 相同的 Python 測試，且 [test_pagination.py](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | `an empty cursor reaches the server and a refresh restarts from the first page` |
| 共用儲存區上的呼叫者切換 | 私人設定檔的每個授權情境各 1 次，因此兩位呼叫者共 2 次。任一呼叫者都不會看到另一位的項目。 | `test_caller_switch_never_serves_another_contexts_private_entry` | `a caller switch never serves another context's private entry` |
| 清單仍有效時，資源清單發生變更 | 再多 1 次，僅一次。之後的讀取會再次命中快取，已讀取的項目仍保留在快取中。 | `test_list_changed_invalidates_a_fresh_entry_once` | `a list change invalidates a fresh list entry once` |
| 資源已更新 | 該 URI 僅再多 1 次 | `test_resource_updated_invalidates_only_that_uri` | `a resource update invalidates only that URI` |
| MRTR 交換或植入式重試 | 每一輪、每次都會送出：每次完成讀取 2 次，每次植入式重試 1 次 | `test_mrtr_results_and_seeded_retries_are_never_cached` | `MRTR rounds and seeded retries are never cached` |

此 [TypeScript 移植版](typescript/README.md) 有幾處差異，你可以從
計數中看出。其用戶端在未提供游標的
`listResources()` 呼叫中會逐頁走訪所有頁面並快取合併後的清單，因此冷讀取清單會送出兩次
請求。它不會在發生 `-32602`時清除快取頁面，因此本實驗室會自行重新整理
這些頁面。它的 `readResource()` 也會快取透過
`input_required`取得的結果，因此 TypeScript 實驗室會在快取外執行 MRTR 輪次。

### 分開測量提示前綴的穩定性

目錄快取命中可省下一個 MCP 請求。模型提供者的提示快取
則能節省其他成本：只有在提示開頭與上次完全逐位元組相同時，才會重複使用已完成的工作。這是兩種不同的數值，因此
請分開測量。
請分開測量。

[client.py](../../../../04-PracticalImplementation/caching/client.py) 會將目錄呈現為模型提示文字，並使用
`catalog_prompt_prefix()`。它會保留伺服器的順序，並排除
每次擷取時都會變動的內容。在五輪模型對話中 (依序為冷讀取、暖讀取、過期讀取、
清單變更後，再次暖讀取),
`test_prompt_prefix_stability_is_measured_separately_from_cache_hits`
同時記錄兩種數值：

| 測量項目 | 五輪的結果 | 原因 |
| --- | --- | --- |
| 目錄快取命中率 | 5 次第一頁讀取中命中 2 次 | 到期和清單變更都會強制重新擷取。 |
| 穩定的提示前綴 | 1 個不同的前綴 | 目錄內容沒有變，因此重新擷取後呈現的位元組仍相同。 |
| 含擷取時間戳記的前綴 | 5 個不同的前綴 | 一個易變值就會中斷提示快取的重複使用，即使快取命中也一樣。 |

目錄命中率偏低，不代表提示快取也一定無法重複使用，而
命中率高也不保證一定能重複使用。練習：只根據目錄內容產生面向模型的文字，並維持順序穩定；時間戳記和請求
ID 不要放進提示前綴。提示快取屬於模型提供者，
而非 MCP；本實驗室不會呼叫模型，也不會測量提供者的快取。
而非 MCP；本實驗室不會呼叫模型，也不會測量提供者的快取。

### 驗證隔離測試確實能失敗

練習：寫好隔離測試後，破壞該測試所保護的程式碼，並
確認測試是否因預期的原因而失敗。在
[client.py](../../../../04-PracticalImplementation/caching/client.py)中，讓 `cache_partition()` 對所有情境都傳回相同字串，然後執行：
對所有情境都傳回相同字串，然後執行：

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_caching.py -k caller_switch
```

Bob 現在會收到 Alice 快取中的設定檔，而測試會失敗。輸出
包含：

```text
AssertionError: assert 'Profile for ... (response 1)' == 'Profile for bob (response 2)'
  - Profile for bob (response 2)
  + Profile for alice (response 1)
```

還原變更，並在繼續之前再次執行測試。若分區固定不變時測試仍然
通過，就無法證明呼叫者彼此隔離。

## 驗證行為

這些 [快取測試](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) 會使用實際的 SDK 用戶端連線至此伺服器。測試使用測試時鐘，而非等待。它們
會驗證以下事項：
會驗證以下事項：

- 清單提示會一直生效，直到經過恰好 `ttlMs` 為止，然後才會重新擷取。
- 後續頁面一律會送達伺服器，而過期游標會使快取中的第一頁失效。
  後續頁面一律會送達伺服器，而過期游標會使快取中的第一頁失效。
- `ttlMs: 0`, `refresh`以及 `bypass` 的行為符合上表所述。
- 在共用儲存區中，第二個主體會重新擷取私人結果。若兩個用戶端都啟用
  `share_public` ，就會重複使用公開結果，但
  不會重複使用私人結果。
- 只有在授權情境相同時，同一主體才會重複使用私人項目。權限範圍縮減、憑證輪替、政策修訂版本變更
  或租用戶不同，都會強制重新讀取，即使已啟用
  也是如此。 `share_public=True`.
- 冷讀取、暖讀取與過期讀取、不同游標、呼叫者切換、清單
  變更、資源更新和 MRTR 輪次，送出的請求數都與
  [請求計數表](#count-the-requests-that-reach-the-server).
- 提示前綴穩定性會與目錄快取命中
  率分開測量：五輪中只有兩輪命中快取，但五輪都使用同一個前綴。
- 文件中的用戶端會輸出前面所示的內容。

這些 [分頁測試](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) 會檢查
空游標和未提供游標的情況是否分別處理。

請在此目錄執行 Python 測試套件：

```powershell
python -m pytest -q -p no:cacheprovider ..\samples\python\tests
```

若要在 TypeScript 中執行相同情境，請依照
[TypeScript 移植版](typescript/README.md).

## 繼續學習

**請思考:** 伺服器傳回 `ttlMs: 300000` 的有效期為 `tools/list`。你的
用戶端是否應每五分鐘呼叫一次？不需要。TTL 告訴用戶端 `tools/list` 其副本在多久內仍屬於新鮮資料。下次需要清單時，若副本已過期，再重新擷取即可。
其副本在多久內仍屬於新鮮資料。下次需要清單時，若副本已過期，再重新擷取即可。
其副本在多久內仍屬於新鮮資料。下次需要清單時，若副本已過期，再重新擷取即可。

接下來，請在
[訂閱教學](../../03-GettingStarted/19-subscriptions/README.md)中了解變更事件如何取代輪詢，或
返回 [實作指南](../README.md).

## 來源出處

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/caching.py`,
  `src/mcp/client/client.py`和 `src/mcp/server/caching.py`.
- `@modelcontextprotocol/client@2.4.0` 以及 `@modelcontextprotocol/server@2.4.0`
  的 [TypeScript 移植版](typescript/README.md).
- [快取規格](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  以及 [2026-07-28 變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [分頁規格](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->