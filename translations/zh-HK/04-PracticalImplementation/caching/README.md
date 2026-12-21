# 快取目錄，而不共享租戶資料

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **預計時間:** 45–60 分鐘（不包括設定）
及下載。請使用 CPython `3.13.17` 及官方 `mcp` SDK `2.3.0`.

開始前，請先完成 [分頁課程](../pagination/README.md).
課程使用相同的目錄概念和相同的指令。

了解伺服器如何告知用戶端結果可保持新鮮多久，以及誰可以
重複使用結果。然後看看 SDK 用戶端如何從快取提供重複讀取。可執行的
伺服器 [和](../../../../04-PracticalImplementation/caching/server.py) 用戶端 [都使用官方 SDK。](../../../../04-PracticalImplementation/caching/client.py) 。
同一情境亦有 [TypeScript 版本](typescript/README.md) ，並使用
TypeScript SDK。

## 學習目標

- 為結果設定 `ttlMs` 及 `cacheScope` ，或從伺服器全域提示填入這些值。
- 預測哪些用戶端呼叫會到達伺服器，哪些會由快取提供，
  並透過計算請求數目證明。
- 為單一呼叫選擇 `cache_mode` 值： `use`, `refresh`，或 `bypass`.
- 在共用快取儲存區時，將私人結果限制在同一授權環境內。
  。
- 收到變更通知時使仍然新鮮的項目失效，而且絕不快取
  多次往返 (（MRTR）) 重試。
- 分開量度提示前綴穩定性和目錄快取命中率。

## 為何要快取？

用戶端往往會多次要求相同的清單或資源：每次模型回合之前、
重新連線之後，或用戶開啟面板時。如果答案
沒有改變，每次請求都會浪費時間和伺服器資源。
[快取規格](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
(SEP-2549) 允許伺服器在完整結果中附上兩個提示：

| 欄位 | 意思 | 本課程中的範例 |
| --- | --- | --- |
| `ttlMs` | 用戶端可將結果視為新鮮的毫秒數。 `0` 代表立即過期。 | 目錄清單： `60000`。即時狀態： `0`. |
| `cacheScope` | `"public"` 如果結果沒有任何用戶專屬資料，則為 `"private"` ；如果有，則為 | 。目錄項目： `public`。個人資料： `private`. |

伺服器 <strong>必須</strong> 在以下項目的完整結果中加入這些提示：
`server/discover`、四個清單方法，以及 `resources/read`。
`input_required` 結果若來自
[多次往返交換](../../03-GettingStarted/18-multi-round-trip/README.md)
便不可快取。

### TTL 並非輪詢間隔

將 `ttlMs` 視為最佳食用日期，而不是鬧鐘。用戶端在需要資料時才檢查
新鮮程度，只有副本過期時才會再次擷取。
規格指出，用戶端 <strong>不應</strong> 將 TTL 視為會觸發自動背景重新擷取的輪詢間隔
。選擇進行輪詢的實作
則 <strong>必須</strong> 採用隨機抖動和退避。

冷、暖和過期測試會驗證這一點：項目過期時，
只有在你的程式碼再次讀取該項目後，請求數目才會改變。

## 執行完整範例

請在此目錄中使用 Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

用戶端會將伺服器作為子程序啟動，多次讀取某些資源，
並列印返回的內容。每個伺服器回應都帶有一個數字，該數字
會在每次到達伺服器的讀取時遞增。數字重複表示該次讀取由
用戶端快取提供：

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

實際輸出會縮排並分成更多行。可按以下方式理解：

- 第二次讀取項目時命中快取，因此重複回應 1。
- 即時狀態的 `ttlMs: 0`值為
- ，因此兩次讀取都會到達伺服器。 `cache_mode="refresh"`第三次讀取個人資料時使用
  。它會擷取回應 5 並儲存，因此第四次讀取會重用回應 5。

如果 PowerShell 阻止啟用環境，請在每個指令中使用 `.\.venv\Scripts\python.exe` 代替
。 `python` 。

## 了解伺服器

[server.py](../../../../04-PracticalImplementation/caching/server.py) 使用低階 SDK `Server` ，並以兩種方式設定提示：
：

- **伺服器全域提示.** `cache_hints={"resources/list": CacheHint(ttl_ms=60000, scope="public")}`
  會為每個 `resources/list` 頁面填入兩個欄位。規格要求
  同一清單的每個頁面都使用相同的 `cacheScope`，而伺服器全域提示
  可確保這一點。
- **每個結果各自設定值.** 每個 `resources/read` 處理常式都會傳回 `ttl_ms` 及
  `cache_scope` ，並在每個 `ReadResourceResult`中設定，因為每個 URI 所需的
  值各不相同。處理常式設定的欄位永遠優先於伺服器全域
  提示。

| 資源 | `ttlMs` | `cacheScope` | 原因 |
| --- | --- | --- | --- |
| `catalog://items/001`–`003` | `300000` | `public` | 所有人都相同，而且甚少變更。 |
| `account://profile` | `30000` | `private` | 內容取決於提出請求的人。 |
| `status://live` | `0` | `private` | 每次讀取都會變更。 |
| `report://export` | `30000` | `private` | 會先透過多次往返交換要求格式。無論提示如何設定，用戶端都不會快取它。 |

`resources/list` 會一次傳回這六個資源中的三個，因此第二
頁會有游標 `catalog-v1:3`。個人資料和報告文字會指出
接收內容的呼叫者 `build_server(caller=...)` 。此參數代表
由你的驗證中介軟件解析出的身分；預設為「已
登入的用戶」。

只有在結果完全不含呼叫者專屬內容時，才選擇 `public` 。
即使原始請求已通過驗證，共用閘道或代理伺服器仍可能向任何用戶提供公開結果。
。

## 了解用戶端

SDK 預設會 `Client` 快取。 `Client(server, mode="2026-07-28")` 它會使用
該用戶端的私人記憶體內儲存區，並遵從伺服器的提示。即使沒有共用
儲存區，在用戶端的整個生命週期內也要固定其授權環境。傳入
即可關閉快取。 `cache=None` 。

用戶端只會快取：

- 清單的 <strong>第一頁</strong> ，即 `tools/list`, `prompts/list`, `resources/list`，以及
  `resources/templates/list`。帶有游標的續頁一律會到達伺服器。空字串游標也算是游標，而不是
  第一頁。
  。
- `resources/read` 按 URI 索引的結果。

傳入 `meta` 的呼叫一律會到達伺服器，然後取代
快取項目。

### 絕不快取 MRTR 重試

一次 [多次往返交換](../../03-GettingStarted/18-multi-round-trip/README.md)
會先以 `resultType: "input_required"`回應請求，然後用戶端會以
、 `inputResponses` 及 `requestState`重試。規格指出，中間
帶有 `resultType: "input_required"` 的結果不可快取，也不附帶快取提示。規格亦指出，透過
多次往返請求機制重試請求所產生的結果，也就是帶有
或
`inputResponses` 的請求， `requestState`—<strong>絕不可</strong> 快取，因為這些結果取決於
不屬於快取鍵的輸入。

`report://export` 說明了原因。其最終結果帶有 `ttlMs: 30000` 及
`cacheScope: "private"`，但文字內容取決於用戶選擇的格式。
如果用戶端只以 URI 作為索引來快取它，下次讀取便會重用
先前的答案，而不會再次查詢。

Python SDK 用戶端會替你遵守這項規則。它絕不會快取透過
取得的結果；而以 `input_required`或
`input_responses` 預先填入的呼叫， `request_state` 一律會到達伺服器，不會讀取或寫入快取。
每一回合都算作真正的請求：兩次讀取
會到達伺服器四次。 `report://export` 。

### 選擇快取模式

每個可快取的呼叫都接受一個 `cache_mode`:

| `cache_mode` | 讀取快取？ | 寫入快取？ | 適用情況 |
| --- | --- | --- | --- |
| `"use"` (預設) | 是 | 是 | 一般讀取。 |
| `"refresh"` | 否 | 是 | 你知道資料已變更，例如剛完成自己的寫入操作。 |
| `"bypass"` | 否 | 否 | 你需要一次性的最新答案，而且不想影響快取。 |

### 項目被逐出時

TTL 並非令項目過期的唯一方式。用戶端亦會逐出：

- 當續接游標傳回 `-32602`
  (`Invalid Params`)時，清單的第一頁。規格指出，如果游標變成
  無效，用戶端 <strong>應</strong> 捨棄所有已快取頁面，並從
  開頭重新擷取。
- 在
  `subscriptions/listen` 串流上收到符合條件的變更事件時，會逐出清單或資源。
  [訂閱課程](../../03-GettingStarted/19-subscriptions/README.md)
  會介紹串流本身。

### 收到變更通知時使快取失效

規格指出，當收到相關通知時，如果已快取的回應仍然新鮮，該通知
會使 <strong>快取的</strong> 回應失效，並令它即時過期。在
中，變更 `2026-07-28`通知會在
串流上送達，因此只有在 `subscriptions/listen` 區塊開啟時，你才會收到通知。
。 `client.listen(...)` 。

在 Python SDK 中，這項失效處理會 <strong>自動進行</strong>. 。你不必編寫任何
逐出程式碼。監聽串流開啟期間，用戶端會在你的迴圈收到事件之前，逐出符合條件的
項目：

| 事件 | SDK 會逐出的項目 |
| --- | --- |
| 工具清單已變更 | 已快取的 `tools/list` 第一頁。 |
| 提示清單已變更 | 已快取的 `prompts/list` 第一頁。 |
| 資源清單已變更 | 已快取的 `resources/list` 及 `resources/templates/list` 第一頁。清單變更不會逐出 `resources/read` 項目。 |
| 資源已更新 | 該 URI 對應的已快取 `resources/read` 項目。 |

因此，事件後的下一次讀取只會到達伺服器一次，而
再下一次讀取便會再次命中暖快取。如果你透過其他方式得知變更，
例如 webhook，請在下一次讀取時自行傳入 `cache_mode="refresh"` 。

`build_server(bus=...)` 會把 `subscriptions/listen` 處理常式連接至
記憶體內事件匯流排，讓測試可以在項目仍然新鮮時
發佈變更。

## 安全地共用快取儲存區

共用儲存區的閘道或多用戶主機必須區分 **授權
環境**, 而不只是用戶。同一主體可能有不同範圍、
租戶、憑證或有效權限。規格指出，私人
快取 <strong>絕不可</strong> 跨授權環境共用，包括使用
不同存取權杖的情況。

中的 `AuthorizationContext` 輔助程式 [client.py](../../../../04-PracticalImplementation/caching/client.py) 會根據簽發者、主體、租戶、對象、有效範圍、憑證
身分和授權政策修訂版本建立分區。它會在雜湊
欄位前排序範圍，因此範圍次序不會改變分區。
。

這個可執行的設定範例使用 <strong>測試固定資料</strong>, ，而非真實
驗證資料。在應用程式中，請在憑證通過驗證並解析出有效權限後，從可信任的
驗證和授權中介軟件填入所有欄位：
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
  ID，也不可相信 `clientInfo`、工具參數或未經驗證的權杖聲明來
  選擇它。雜湊欄位不會驗證憑證，也不會授予權限。
- `credential_id` 是由可信任的中介軟件指派給
  一個已驗證憑證的不透明識別碼。即使主體和範圍沒有改變，
  權杖輪替時也要變更它。不要將持有人權杖放入快取鍵或記錄中。
- `policy_revision` 會在有效授權變更時改變，例如
  權限在沒有新權杖的情況下被撤銷。此範例使用以範圍為基礎的
  政策；請加入政策所依賴的任何其他角色或聲明，或在無法可靠識別
  相同環境時停用快取重用。
- 建立新的 `Client` ，並在以下情況使用新的分區： <strong>上述</strong> 任何
  環境欄位發生變更，包括同一主體的範圍縮減。
  授權變更後，不要重用舊用戶端。
- `target_id` 用以識別伺服器。使用自訂儲存區時，若
  伺服器不是 URL，例如 stdio 子程序，便需要此項。

在查找快取中的私人資料前，先完成驗證及授權。TTL
不會延長憑證的有效期，而且 `cacheScope` 亦不會取代
每項資源的存取控制。此實驗室的設定檔文字及 context 值是
測試資料；此實驗室不會實作 token 驗證程式或權限服務。

> [!WARNING]
> `share_public=True` 會提供伺服器標記為 `"public"` 的項目予每個
> 亦啟用此功能的分區。只應為你信任其能正確
> 標記結果的伺服器啟用此功能。錯誤標記的私人結果會在使用者
> 之間洩漏。無論此設定為何，私人項目絕不會共用。

## 計算到達伺服器的請求

只檢查用戶端狀態的快取測試，即使不合格也可能通過：用戶端仍然會
呼叫伺服器，或者把一位呼叫者的資料提供給另一位。此實驗室的
伺服器會記錄其處理常式收到的每個請求，並以 `(method, cursor or
URI)` 配對形式記錄於 `Counters.requests`。TypeScript 移植版本會以相同方式記錄
於 `RequestLog`。每項測試都會檢查這些記錄，並使用測試時鐘
而非等待 TTL 到期。

| 情境 | 到達伺服器的請求 | Python 測試 | TypeScript 測試 |
| --- | --- | --- | --- |
| 冷讀取 | 1 | `test_cold_warm_and_expired_reads_count_server_requests` | `cold, warm and expired reads count server requests` |
| TTL 內的暖讀取 | 額外 0 個 | 相同測試 | 相同測試 |
| 到期後讀取 | 下次讀取時額外 1 個。到期本身不會發送任何請求。 | 相同測試 | 相同測試 |
| 不同游標 | 第一頁 1 個，其後每次續頁呼叫均為 1 個，即使重複使用游標也一樣 | `test_each_distinct_cursor_reaches_the_server` | `the first-page walk is cached and each explicit cursor reaches the server` |
| 空游標 `""` | 1 個，以游標形式傳送。這不會提供快取中的第一頁。 | 相同的 Python 測試，以及 [test_pagination.py](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | `an empty cursor reaches the server and a refresh restarts from the first page` |
| 共用儲存區中的呼叫者切換 | 私人設定檔的每個授權 context 各 1 個，兩位呼叫者合共 2 個。任何一位呼叫者都不會看到另一位的項目。 | `test_caller_switch_never_serves_another_contexts_private_entry` | `a caller switch never serves another context's private entry` |
| 清單仍新鮮時資源清單有所變更 | 額外 1 個，只發送一次。之後的讀取會再次命中快取，而已讀取的項目會繼續保留在快取中。 | `test_list_changed_invalidates_a_fresh_entry_once` | `a list change invalidates a fresh list entry once` |
| 資源已更新 | 只為該 URI 額外發送 1 個 | `test_resource_updated_invalidates_only_that_uri` | `a resource update invalidates only that URI` |
| MRTR 交換或已植入的重試 | 每一輪、每次都一樣：每次完成讀取發送 2 個，每次已植入的重試發送 1 個 | `test_mrtr_results_and_seeded_retries_are_never_cached` | `MRTR rounds and seeded retries are never cached` |

此 [TypeScript 移植版本](typescript/README.md) 有幾項差異，可從計數中
看出來。其用戶端在沒有游標的呼叫中會逐頁讀取並快取合併後的清單，因此冷讀取清單會發送兩個
`listResources()` 請求。它不會在
時逐出快取頁面，因此此實驗室會自行重新整理 `-32602`這些頁面。其
亦會快取透過 `readResource()` 取得的結果，因此 TypeScript 實驗室會在快取以外進行 MRTR 輪次。
`input_required`分開量度提示詞前綴的穩定性

### 目錄快取命中可節省一個 MCP 請求。模型供應商的提示詞快取

節省的是另一種資源：只有在提示詞開首部分與上次
逐字節完全相同時，才會重用運算結果。這是兩個不同的數字，因此
應分開量度。
client.py

[會使用](../../../../04-PracticalImplementation/caching/client.py) 將目錄轉換成模型提示詞。它會保留伺服器的順序，並省略
`catalog_prompt_prefix()`每次擷取時都會變動的內容。在五輪模型互動中
冷讀取、暖讀取、到期後讀取、 (清單變更後，再次暖讀取
會同時記錄兩個數字：),
`test_prompt_prefix_stability_is_measured_separately_from_cache_hits`
量度項目

| 五輪互動的結果 | 原因 | 目錄快取命中率 |
| --- | --- | --- |
| 5 次第一頁讀取中命中 2 次 | 到期及清單變更都會強制重新擷取。 | 穩定的提示詞前綴 |
| 1 個不同的前綴 | 目錄內容沒有變更，因此重新擷取後產生的字節仍然相同。 | 包含擷取時間戳記的前綴 |
| 5 個不同的前綴 | 一個易變值就會破壞提示詞快取重用，即使快取命中也一樣。 | 目錄快取命中率低，不一定會令你失去提示詞快取重用；而 |

命中率高亦不代表一定可以重用。練習：只根據目錄內容，以穩定的
順序產生面向模型的文字，並避免把時間戳記及請求
ID 放入提示詞前綴。提示詞快取屬於模型供應商的功能，
而非 MCP；此實驗室不會呼叫模型，亦不會量度供應商的快取。
證明隔離測試確實能失敗

### 練習：寫好隔離測試後，破壞該測試所保護的程式碼，並

確認測試會因你預期的原因而失敗。在
client.py
[中，令](../../../../04-PracticalImplementation/caching/client.py)對所有 context `cache_partition()` 都傳回相同字串，然後執行：
現在 Bob 會收到 Alice 的快取設定檔，而測試會失敗。輸出

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_caching.py -k caller_switch
```

會包括：
還原變更，並在繼續前再次執行測試。如果分區值固定，測試仍然

```text
AssertionError: assert 'Profile for ... (response 1)' == 'Profile for bob (response 2)'
  - Profile for bob (response 2)
  + Profile for alice (response 1)
```

通過，就不能證明呼叫者之間已互相隔離。
驗證行為

## 此

快取測試 [會使用真正的 SDK](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) 用戶端連接此伺服器。測試會使用測試時鐘，而非等待。它們
會驗證以下各項：
清單提示會一直獲遵從，直至恰好經過

- 為止，然後才重新擷取。 `ttlMs` 續頁一律會連到伺服器，而過期游標會令快取中的第一頁失效。
- 及
  的行為符合上表所述。
- `ttlMs: 0`, `refresh`在共用儲存區中，第二個主體會重新擷取私人結果。如果兩個用戶端都啟用了 `bypass` ，便會重用公開結果，但
- 不會重用私人結果。
  `share_public` 只有在授權 context 相同時，同一主體才會重用私人項目。範圍縮減、憑證輪替、政策修訂版本變更
  或租戶不同，都會強制重新讀取，即使已啟用
- 也一樣。
  冷讀取、暖讀取及到期後讀取、不同游標、呼叫者切換、清單
  變更、資源更新及 MRTR 輪次所發送的請求數量，均與 `share_public=True`.
- 請求計數表
  所列完全相同。
  [提示詞前綴穩定性會與目錄快取命中](#count-the-requests-that-reach-the-server).
- 率分開量度：五輪互動共用一個前綴，其中只有兩輪命中快取。
  所示輸出由文件說明的用戶端印出。
- 此

分頁測試 [會檢查](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) 空游標與省略游標會分開處理。
在此目錄中執行 Python 測試套件：

如要在 TypeScript 中執行相同情境，請按照

```powershell
python -m pytest -q -p no:cacheprovider ..\samples\python\tests
```

TypeScript 移植版本
[繼續學習](typescript/README.md).

## 檢查

**伺服器會傳回:** 作為 `ttlMs: 300000` 。你的用戶端應否每五分鐘呼叫 `tools/list`一次？不用。TTL 會告訴用戶端其副本
會保持新鮮多久。下次需要清單時，若副本已過期，便重新擷取。 `tools/list` 接下來可在
訂閱課程
學習變更事件如何取代輪詢，或

返回
[實用實作](../../03-GettingStarted/19-subscriptions/README.md)。
來源出處 [及](../README.md).

## 和

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/caching.py`,
  `src/mcp/client/client.py`TypeScript 移植版本 `src/mcp/server/caching.py`.
- `@modelcontextprotocol/client@2.4.0` 快取規格 `@modelcontextprotocol/server@2.4.0`
  以及 [2026-07-28 變更記錄](typescript/README.md).
- [分頁規格](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  分頁規格 [分頁規格](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [分頁規格](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->