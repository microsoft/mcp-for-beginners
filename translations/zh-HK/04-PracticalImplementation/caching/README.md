# 快取目錄而不共享租戶資料

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **預計時間:** 45–60 分鐘，不包括設定
及下載。使用 CPython `3.13.17` 及官方 `mcp` SDK `2.3.0`.

開始前，請先完成 [分頁課程](../pagination/README.md).
這課程會使用相同的目錄概念和指令。

了解伺服器如何告知用戶端結果的有效時間，以及哪些人可以
重複使用結果。然後觀察 SDK 用戶端如何從快取提供重複讀取。可執行的
伺服器 [和](../../../../04-PracticalImplementation/caching/server.py) 用戶端 [使用官方 SDK。](../../../../04-PracticalImplementation/caching/client.py) 的
TypeScript 移植版本 [會使用](typescript/README.md) TypeScript SDK 執行相同情境。
學習目標

## 在結果上設定

- 和 `ttlMs` ，或使用伺服器範圍提示填入這些值。 `cacheScope` 預測哪些用戶端呼叫會送達伺服器、哪些會從快取提供，
- 並透過計算請求數量加以證明。
  為單一呼叫選擇
- 值： `cache_mode` 、或 `use`, `refresh`。 `bypass`.
- 當快取儲存區由多人共用時，將私人結果限制在同一授權環境中。
  使快取項目在收到變更通知時失效，並且絕不快取
- 多次往返
  重試。 (MRTR) 分別量度提示前綴穩定性和目錄快取命中率。
- 為何要快取？

## 用戶端往往會多次要求相同的清單或資源：每次模型回合前、重新連線後，或使用者開啟面板時。如果答案

沒有變更，每次請求都會浪費時間和伺服器容量。
快取規格
SEP-2549
[允許伺服器在完整結果上附加兩項提示：](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
(欄位) 含義

| 本課程中的範例 | 結果保持新鮮的毫秒數，期間用戶端可以將結果視為有效。 | 表示結果即時過期。 |
| --- | --- | --- |
| `ttlMs` | 目錄清單： `0` 。即時狀態： | 若結果不含使用者專屬資料， `60000`若包含則為 `0`. |
| `cacheScope` | `"public"` 。 `"private"` 目錄項目： | 。個人資料： `public`。 `private`. |

伺服器 <strong>必須</strong> 在以下項目的完整結果中包含這些提示：
`server/discover`、四種清單方法，以及 `resources/read`。
`input_required` 多次往返交換產生的
[結果](../../03-GettingStarted/18-multi-round-trip/README.md)
不可快取。

### TTL 並非輪詢間隔

請將 `ttlMs` 視為「此日期前最佳」的日期，而非鬧鐘。用戶端會在需要資料時檢查
新鮮度，並只會在副本過期時重新擷取。
規格指出，用戶端 <strong>不應</strong> 將 TTL 視為觸發自動背景重新擷取的輪詢間隔。選擇
輪詢
的實作方式 <strong>必須</strong> 套用抖動和退避。

冷、暖和過期測試會檢查這一點：項目過期時，
在程式碼再次讀取該項目前，請求數量不會改變。

## 執行完整範例

在此目錄中，使用 Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

用戶端會以子程序方式啟動伺服器，多次讀取部分資源，並列印收到的內容。每個伺服器回應都帶有一個數字，
每次有讀取送達伺服器時，數字就會遞增。數字相同表示
用戶端從快取提供該次讀取：
實際輸出會分成更多行縮排。可按以下方式理解：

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

第二次讀取項目命中快取，因此重複顯示回應 1。

- 即時狀態的
- 值為 `ttlMs: 0`，因此兩次讀取都會送達伺服器。
- 第三次讀取個人資料使用 `cache_mode="refresh"`。它會擷取回應 5
  並儲存，因此第四次讀取會重用回應 5。

如果 PowerShell 封鎖了啟用程序，請在每個指令中使用 `.\.venv\Scripts\python.exe` 代替
。 `python` 了解伺服器

## server.py

[使用低階 SDK](../../../../04-PracticalImplementation/caching/server.py) ，並以兩種 `Server` 方式設定提示：
伺服器範圍提示

- **會為每個.** `cache_hints={"resources/list": CacheHint(ttl_ms=60000, scope="public")}`
  頁面填入兩個欄位。規格要求 `resources/list` 同一清單的每個頁面都使用相同的
  ，而伺服器範圍提示 `cacheScope`可確保這一點。
  每個結果的值
- **處理常式會傳回.** ，並在每個 `resources/read` 上設定 `ttl_ms` 和
  `cache_scope` ，因為每個 URI 需要 `ReadResourceResult`不同的值。處理常式設定的欄位一律優先於伺服器範圍
  提示。
  資源

| 原因 | `ttlMs` | `cacheScope` | 人人相同，而且很少變更。 |
| --- | --- | --- | --- |
| `catalog://items/001`–`003` | `300000` | `public` | 內容取決於請求者。 |
| `account://profile` | `30000` | `private` | 每次讀取都會變更。 |
| `status://live` | `0` | `private` | 會先透過多次往返交換要求格式。無論提示如何設定，用戶端都不會快取此格式。 |
| `report://export` | `30000` | `private` | 會每次傳回三個資源，因此第二 |

`resources/list` 頁面會有游標
。個人資料和報告文字會指出 `catalog-v1:3`接收內容的呼叫者。此引數代表你的驗證中介軟件所解析的
身份；預設為「已 `build_server(caller=...)` 登入的使用者」。
只有在結果不含任何呼叫者專屬內容時，才選擇
。

共享閘道或代理伺服器可能會向任何使用者提供公開結果，即使 `public` 原始請求已通過驗證。
了解用戶端
SDK 預設會

## 快取。

會為該用戶端使用 `Client` 私人記憶體儲存區，並遵從伺服器的提示。即使沒有共用儲存區，也要在用戶端的生命週期內固定其授權環境。傳入 `Client(server, mode="2026-07-28")` 即可關閉快取。
用戶端只會快取：
的
第一頁 `cache=None` 以及

。帶有游標的續頁一律會送達

- 伺服器。空字串游標也算是游標，而非第一 **頁。** 結果，並以 URI 為索引鍵。 `tools/list`, `prompts/list`, `resources/list`傳入
  `resources/templates/list`的呼叫一律會送達伺服器，然後取代
  快取項目。
  絕不快取 MRTR 重試
- `resources/read` 多次往返交換

以 `meta` 回應請求，然後用戶端會以
和

### 重試。規格指出，帶有

的中間 [結果不可快取，也不會附帶](../../03-GettingStarted/18-multi-round-trip/README.md)
快取提示。規格亦指出，透過多次往返請求機制重試請求所產生的結果，即帶有 `resultType: "input_required"`或
的請求， `inputResponses` 絕不可 `requestState`快取，因為它們取決於
並非快取索引鍵一部分的輸入。 `resultType: "input_required"` 會說明原因。其最終結果帶有
和
，但文字取決於使用者選擇的格式。
`inputResponses` 如果用戶端只以 URI 作為索引鍵快取結果，下一次讀取便會重用 `requestState`—**先前的答案，而不會再次詢問。** Python SDK 用戶端會代你遵守這項規則。它絕不會快取經由
取得的結果，而以

`report://export` 或 `ttlMs: 30000` 預先填入的呼叫，一律會直接送達伺服器，不會
`cacheScope: "private"`讀取或寫入快取。每一輪都算作實際請求：讀取
兩次會送達伺服器四次。
選擇快取模式

每個可快取呼叫都接受一個
會讀取快取？ `input_required`會寫入快取？
`input_responses` 適用情況 `request_state` 預設
是
是 `report://export` 一般讀取。

### 否

是 `cache_mode`:

| `cache_mode` | 你知道資料已變更，例如在自己的寫入操作之後。 | 否 | 否 |
| --- | --- | --- | --- |
| `"use"` (你需要一次性的最新答案，但不想影響快取。) | 項目遭到逐出時 | TTL 並非項目過期的唯一原因。用戶端亦會逐出： | 清單的第一頁（當續頁游標傳回 |
| `"refresh"` | 時）。規格指出，如果游標變成 | 無效，用戶端 | 應 |
| `"bypass"` | 捨棄所有已快取頁面，並從 | 開頭重新擷取。 | 在 |

### 串流上收到相符變更事件時，逐出清單或資源。

訂閱課程

- 會介紹串流本身。 `-32602`
  (`Invalid Params`)收到變更通知時失效
  規格指出，當相關通知在已快取回應仍然新鮮時收到，該通知會 <strong>使</strong> 已快取的
  回應失效，並應將其視為即時過期。在
- 中，變更
  `subscriptions/listen` 通知會透過
  [串流送達，因此只有在](../../03-GettingStarted/19-subscriptions/README.md)
  區塊開啟時才會收到。

### 在 Python SDK 中，這項失效處理會

自動
進行。你無須編寫任何 **逐出程式碼。當監聽串流開啟時，用戶端會在你的迴圈收到事件之前逐出相符的** 項目：
事件 `2026-07-28`SDK 逐出的項目
工具清單已變更 `subscriptions/listen` 已快取的
第一頁。 `client.listen(...)` 提示清單已變更

已快取的 **第一頁。**. 資源清單已變更
已快取的
和

| 第一頁。清單變更不會逐出 | 項目。 |
| --- | --- |
| 資源已更新 | 該 URI 的已快取 `tools/list` 項目。 |
| 因此，事件後的下一次讀取只會送達伺服器一次，而再下一次讀取便會再次命中快取。如果你透過其他方式得知變更， | 例如 webhook，請在下一次讀取時自行傳入 `prompts/list` 。 |
| 會將 | 處理常式連接到 `resources/list` 記憶體內事件匯流排，讓測試可以在項目仍然新鮮時發佈變更。 `resources/templates/list` 安全地共用快取儲存區 `resources/read` 共用儲存區的閘道或多使用者主機必須將 |
| 授權 | 環境 `resources/read` 分隔開來，而不只是區分使用者。同一主體可能具有不同的範圍、租戶、認證或有效權限。規格指出，私人 |

快取
絕不可
在不同授權環境之間共用，包括 `cache_mode="refresh"` 不同的存取權杖。

`build_server(bus=...)` 位於 `subscriptions/listen` 的
輔助程式會根據簽發者、主體、租戶、目標對象、有效範圍、認證
身份和授權政策修訂版本建立分區。它會在雜湊欄位前先排序範圍，

## 因此範圍順序不會改變分區。

這個可執行的設定範例使用 **測試固定資料，
而非真實**, 驗證資料。在應用程式中，請在認證中介軟件驗證認證資料並解析有效權限後，從可信來源填入所有欄位：
使用自訂儲存區時必須提供
。絕不可只使用主體 **ID，亦不可信任** 、工具引數或未經驗證的權杖聲明來
選擇它。雜湊欄位不會驗證認證資料，也不會授予權限。

是由可信中介軟件指派給 `AuthorizationContext` 一項已驗證認證資料的不透明識別碼。即使主體和範圍沒有變更，權杖輪換時也要更新它。切勿將承載權杖放入快取索引鍵或記錄中。 [會在有效授權變更時改變，例如在沒有新權杖的情況下撤銷權限。此範例使用以範圍為基礎的政策；請納入政策所依賴的任何額外角色或聲明，否則如無法可靠識別等效環境，便應停用快取重用。](../../../../04-PracticalImplementation/caching/client.py) 每當其中
任何
一項
環境欄位變更時（包括同一主體的範圍縮減），都要使用新的分區建立新的

。 **授權變更後，不要重用舊用戶端。**, 要快取目錄而不共享租戶資料
本課程以
MCP 規格 2026-07-28
程度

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

- `partition` 中級。
  預計時間 `clientInfo`45–60 分鐘，不包括設定
  及下載。使用 CPython
- `credential_id` 及官方
  SDK
  開始前，請先完成
- `policy_revision` 分頁課程
  這課程會使用相同的目錄概念和指令。
  了解伺服器如何告知用戶端結果的有效時間，以及哪些人可以
  重複使用結果。然後觀察 SDK 用戶端如何從快取提供重複讀取。可執行的
- 伺服器 `Client` 和 <strong>用戶端</strong> 使用官方 SDK。
  TypeScript 移植版本
  會使用 TypeScript SDK 執行相同情境。
- `target_id` 用來識別伺服器。使用自訂儲存區時，若
  伺服器並非 URL，例如 stdio 子程序，便必須提供此項設定。

在查找快取的私人資料前，先進行身份驗證和授權。TTL
不會延長憑證的有效期，而且 `cacheScope` 不能取代
每項資源的存取控制。本實驗中的設定檔文字和內容值只是
測試資料；本實驗不會實作 token 驗證器或權限服務。

> [!WARNING]
> `share_public=True` 會向伺服器標記為 `"public"` 的項目提供給所有
> 同樣啟用此設定的分區。只應對你信任會正確
> 標記結果的伺服器啟用此設定。若私人結果被錯誤標記，便會在使用者之間
> 洩漏。無論此設定如何，私人項目都不會共用。

## 計算到達伺服器的請求數

若快取測試只檢查用戶端狀態，即使用戶端仍然
呼叫伺服器，或將一位呼叫者的資料提供給另一位，測試仍可能通過。本實驗的
伺服器會記錄其處理常式收到的每個請求，並以 `(method, cursor or
URI)` 配對形式記錄在 `Counters.requests`中。
TypeScript 移植版會將相同記錄保存在 `RequestLog`中。
每項測試都會檢查該記錄，並使用測試時鐘，而

| 情境 | 到達伺服器的請求數 | Python 測試 | TypeScript 測試 |
| --- | --- | --- | --- |
| 首次讀取 | 1 | `test_cold_warm_and_expired_reads_count_server_requests` | `cold, warm and expired reads count server requests` |
| TTL 內的快取讀取 | 額外 0 次 | 相同測試 | 相同測試 |
| 快取過期後讀取 | 下次讀取時額外 1 次。快取過期本身不會發送請求。 | 相同測試 | 相同測試 |
| 不同游標 | 第一頁發送 1 次，其後每次呼叫以取得後續頁面都發送 1 次，即使游標重複也一樣 | `test_each_distinct_cursor_reaches_the_server` | `the first-page walk is cached and each explicit cursor reaches the server` |
| 空游標 `""` | 發送 1 次，並作為游標傳送。它不會提供快取中的第一頁。 | 相同的 Python 測試，以及 [test_pagination.py](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | `an empty cursor reaches the server and a refresh restarts from the first page` |
| 共用儲存區上的呼叫者切換 | 私人設定檔會就每個授權內容發送 1 次，因此兩位呼叫者共 2 次。兩位呼叫者都不會看到對方的項目。 | `test_caller_switch_never_serves_another_contexts_private_entry` | `a caller switch never serves another context's private entry` |
| 清單仍新鮮時資源清單有所變更 | 額外 1 次，只發送一次。之後的讀取會再次命中快取，已讀取的項目仍會保留在快取中。 | `test_list_changed_invalidates_a_fresh_entry_once` | `a list change invalidates a fresh list entry once` |
| 資源已更新 | 只針對該 URI 額外發送 1 次 | `test_resource_updated_invalidates_only_that_uri` | `a resource update invalidates only that URI` |
| MRTR 交換或已植入的重試 | 每一輪、每次都一樣：每次完成讀取發送 2 次，每次已植入的重試發送 1 次 | `test_mrtr_results_and_seeded_retries_are_never_cached` | `MRTR rounds and seeded retries are never cached` |

這個 [TypeScript 移植版](typescript/README.md) 有幾項差異，你可以
從請求數中看出來。用戶端會在沒有游標的
`listResources()` 呼叫中逐頁讀取，並快取合併後的清單，因此冷啟動清單會發送兩個
請求。它不會在 `-32602`時逐出快取頁面，因此本實驗會自行重新整理
這些頁面。它的 `readResource()` 也會快取透過
`input_required`取得的結果，因此 TypeScript 實驗會在快取之外執行 MRTR 輪次。

### 分開量度提示前綴的穩定性

命中目錄快取可節省一次 MCP 請求。模型供應商的提示快取
節省的是另一回事：只有在提示開頭與上次完全逐位元組相同時，才會重用運算結果。這是兩種不同的數值，因此
要分開量度。
分別量度。

[client.py](../../../../04-PracticalImplementation/caching/client.py) 會使用
`catalog_prompt_prefix()`為模型提示內容呈現目錄。它會保留伺服器的順序，並排除
每次擷取都會變動的內容。在五輪模型對話中， (依次是冷啟動、暖快取、過期、
清單變更後，再次暖快取，),
`test_prompt_prefix_stability_is_measured_separately_from_cache_hits`
記錄這兩項數值：

| 量度項目 | 五輪結果 | 原因 |
| --- | --- | --- |
| 目錄快取命中率 | 5 次第一頁讀取中命中 2 次 | 過期和清單變更都會強制重新擷取。 |
| 穩定的提示前綴 | 1 個不同的前綴 | 目錄內容沒有變更，因此重新擷取後呈現的位元組仍然相同。 |
| 包含擷取時間戳記的前綴 | 5 個不同的前綴 | 即使命中快取，一個易變值也會妨礙重用提示快取。 |

目錄快取命中率低，不一定會令你無法重用提示快取；而
命中率高也不能保證做到這一點。練習：只根據目錄內容呈現面向模型的文字，
並保持順序穩定；不要將時間戳記和請求 ID 放進提示前綴。提示快取屬於
模型供應商，而非 MCP；本實驗不會呼叫模型，也不會量度供應商的快取。
提示快取屬於模型供應商，而非 MCP；本實驗不會呼叫模型，也不會量度供應商的快取。

### 證明隔離測試確實能失敗

練習：寫好隔離測試後，破壞它所保護的程式碼，然後
確認測試會因你預期的原因而失敗。在
[client.py](../../../../04-PracticalImplementation/caching/client.py)中，將 `cache_partition()` 改為對每個內容都
傳回相同字串，然後執行：

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_caching.py -k caller_switch
```

現在 Bob 會收到 Alice 快取中的設定檔，測試亦會失敗。輸出
會包括：

```text
AssertionError: assert 'Profile for ... (response 1)' == 'Profile for bob (response 2)'
  - Profile for bob (response 2)
  + Profile for alice (response 1)
```

繼續之前，還原變更並再次執行測試。如果分區值固定，測試仍然
通過，就不能證明呼叫者彼此隔離。

## 驗證行為

這些 [快取測試](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) 會使用真實 SDK 用戶端連接此伺服器。測試使用測試時鐘，不必等待。它們
會驗證以下各項：
會驗證以下各項：

- 清單提示會一直生效，直至 `ttlMs` 時間過去，然後重新擷取。
- 後續頁面一律會到達伺服器，而過期游標會逐出
  快取中的第一頁。
- `ttlMs: 0`, `refresh`和 `bypass` 的行為與上表所述一致。
- 在共用儲存區中，第二個主體會重新擷取私人結果。如果兩個用戶端都啟用
  `share_public` ，公開結果會重用，但
  私人結果不會。
- 只有在授權內容相同的情況下，同一個主體才會重用私人項目。
  權限範圍縮減、憑證輪替、政策修訂版本變更，
  或租戶不同，都會強制重新讀取，即使已啟用 `share_public=True`.
- 冷啟動、暖快取和過期後的讀取、不同游標、呼叫者切換、清單變更、資源更新和 MRTR 輪次，發送的請求數都會與
  請求數表
  [完全一致。](#count-the-requests-that-reach-the-server).
- 提示前綴穩定性會與目錄快取命中率分開量度：
  五輪中只出現一個前綴，只有其中兩輪命中快取。
- 文件所述的用戶端會列印出前文所示的輸出。

這些 [分頁測試](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) 會檢查
空游標和未提供游標會分開處理。

在此目錄中執行 Python 測試套件：

```powershell
python -m pytest -q -p no:cacheprovider ..\samples\python\tests
```

如要在 TypeScript 中執行相同情境，請按照
[TypeScript 移植版](typescript/README.md).

## 繼續學習

**檢查:** 伺服器會為 `ttlMs: 300000` 傳回 `tools/list`。你的
用戶端是否應每五分鐘呼叫 `tools/list` 一次？不用。TTL 表示用戶端所保存的副本會在多長
時間內保持新鮮。下次需要清單時，如果副本已過期，便重新擷取。
時間內保持新鮮。下次需要清單時，如果副本已過期，便重新擷取。

接下來，請在
[訂閱課程](../../03-GettingStarted/19-subscriptions/README.md)中學習變更事件如何取代輪詢，或
返回 [實作指南](../README.md).

## 來源出處

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/caching.py`,
  `src/mcp/client/client.py`以及 `src/mcp/server/caching.py`.
- `@modelcontextprotocol/client@2.4.0` 和 `@modelcontextprotocol/server@2.4.0`
  TypeScript 移植版的 [TypeScript 移植版](typescript/README.md).
- [快取規格](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  及 [2026-07-28 變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [分頁規格](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->