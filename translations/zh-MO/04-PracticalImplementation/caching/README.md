# 為目錄快取，但不共享租戶資料

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **預計時間:** 45–60 分鐘，不包括設定
及下載。使用 CPython `3.13.17` 及官方 `mcp` SDK `2.3.0`.

開始前，請先完成 [分頁課程](../pagination/README.md).
本課程使用相同的目錄概念和指令。

了解伺服器如何告知用戶端結果的有效時間，以及哪些人可以
重用結果。然後查看 SDK 用戶端如何從快取提供重複讀取的結果。可執行的
伺服器 [伺服器](../../../../04-PracticalImplementation/caching/server.py) 及 [用戶端](../../../../04-PracticalImplementation/caching/client.py) 均使用官方 SDK。
一個 [TypeScript 移植版本](typescript/README.md) 使用
TypeScript SDK 執行相同的情境。

## 學習目標

- 為結果設定 `ttlMs` 及 `cacheScope` 值，或從伺服器層級提示填入這些值。
- 預測哪些用戶端呼叫會到達伺服器，哪些會從快取提供，
  並透過計算要求次數來證明。
- 為單次呼叫選擇 `cache_mode` 值： `use`, `refresh`或 `bypass`.
- 在共用快取儲存區時，將私人結果限制在單一授權內容中。
  共享。
- 收到變更通知時，使仍然有效的項目失效，並且絕不快取
  多輪往返 (MRTR) 重試。
- 分別量度提示前綴穩定性和目錄快取命中率。

## 為甚麼要快取？

用戶端通常會多次要求相同的清單或資源：每次模型回合之前、
重新連線之後，或用戶開啟面板時。如果答案
沒有變更，每次要求都會浪費時間和伺服器容量。
[快取規格](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
(SEP-2549) 允許伺服器在完整結果上附加兩項提示：

| 欄位 | 意思 | 本課程中的範例 |
| --- | --- | --- |
| `ttlMs` | 用戶端可將結果視為有效的毫秒數。 `0` 表示即時過期。 | 目錄清單： `60000`。即時狀態： `0`. |
| `cacheScope` | `"public"` 若結果不含任何特定用戶的資料，則為 `"private"` 若包含，則為此值。 | 目錄項目： `public`。個人檔案： `private`. |

伺服器 <strong>必須</strong> 在以下各項的完整結果中包含這些提示：
`server/discover`、四種清單方法，以及 `resources/read`。
`input_required` 來自
[多輪往返交換](../../03-GettingStarted/18-multi-round-trip/README.md)
的結果不可快取。

### TTL 並非輪詢間隔

請將 `ttlMs` 視為「最佳食用期限」，而非鬧鐘。用戶端在需要資料時才檢查
新鮮度，只有副本過期時才會重新擷取。
規格指出，用戶端 <strong>不應</strong> 將 TTL 視為會觸發自動背景重新擷取的輪詢間隔
。選擇進行輪詢的實作
則 <strong>必須</strong> 套用抖動和退避。

冷快取、暖快取和過期測試會檢查這一點：項目過期時，
在你的程式碼再次讀取該項目之前，要求次數不會改變。

## 執行完整範例

在此目錄中，使用 Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

用戶端會將伺服器作為子程序啟動，多次讀取部分資源，
並列印取得的內容。每個伺服器回應都帶有一個數字，該數字
會在每次到達伺服器的讀取時遞增。數字重複表示用戶端
從快取提供了該次讀取：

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

實際輸出會縮排分佈在更多行。可以這樣理解：

- 第二次讀取項目是快取命中，因此重複了回應 1。
- 即時狀態的 `ttlMs: 0`值為此值，因此兩次讀取都會到達伺服器。
- 第三次個人檔案讀取使用 `cache_mode="refresh"`。它擷取回應 5
  並將其儲存，因此第四次讀取會重用回應 5。

如果 PowerShell 阻止啟用，請在每個指令中 `.\.venv\Scripts\python.exe` 使用此項
代替 `python` 。

## 了解伺服器

[server.py](../../../../04-PracticalImplementation/caching/server.py) 使用低階 SDK `Server` 並以兩種
方式設定提示：

- **伺服器層級提示.** `cache_hints={"resources/list": CacheHint(ttl_ms=60000, scope="public")}`
  會為每個 `resources/list` 分頁填入兩個欄位。規格要求
  同一清單的每個分頁都使用相同的 `cacheScope`，而伺服器層級提示
  可確保這一點。
- **每個結果的值.** 此 `resources/read` 處理常式會在每個 `ttl_ms` 上傳回
  `cache_scope` 及 `ReadResourceResult`，因為每個 URI 都需要
  不同的值。處理常式設定的欄位一律優先於伺服器層級
  提示。

| 資源 | `ttlMs` | `cacheScope` | 原因 |
| --- | --- | --- | --- |
| `catalog://items/001`–`003` | `300000` | `public` | 對所有人都相同，而且很少變更。 |
| `account://profile` | `30000` | `private` | 內容取決於要求者。 |
| `status://live` | `0` | `private` | 每次讀取都會變更。 |
| `report://export` | `30000` | `private` | 先透過多輪往返交換要求一種格式。無論提示內容為何，用戶端都不會快取此項。 |

`resources/list` 每次傳回六個資源，分三個一批，因此第二個
分頁會有游標 `catalog-v1:3`。個人檔案和報告文字會指出
接收結果的 `build_server(caller=...)` 呼叫者。此參數代表
你的驗證中介軟件解析出的身分；預設為「已登入的
用戶」。

只有在結果不含任何呼叫者專屬內容時，才選擇 `public` 。
共用閘道或代理伺服器可向任何用戶提供公開結果，即使
原始要求已通過驗證亦然。

## 了解用戶端

SDK 預設會 `Client` 快取。 `Client(server, mode="2026-07-28")` 使用
該用戶端的私人記憶體內儲存區，並遵從伺服器的提示。即使沒有
共用儲存區，用戶端的整個生命週期也應保持其授權內容固定。傳入
即可關閉快取。 `cache=None` 用戶端只會快取：

清單的

- 第一頁 **（** ） `tools/list`, `prompts/list`, `resources/list`，以及
  `resources/templates/list`。帶有游標的延續分頁一律會到達
  伺服器。空字串游標也算是游標，而不是第一
  頁。
- `resources/read` 資源則按 URI 作為鍵值。

傳入 `meta` 的呼叫一律會到達伺服器，然後取代
快取項目。

### 切勿快取 MRTR 重試

一次 [多輪往返交換](../../03-GettingStarted/18-multi-round-trip/README.md)
會先以 `resultType: "input_required"`回應要求，然後用戶端再以
重試 `inputResponses` 和 `requestState`。規格指出，帶有
的中間 `resultType: "input_required"` 結果不可快取，也不會帶有快取提示。規格亦指出，透過
多輪往返要求機制重試要求而產生的結果，也就是帶有
或
`inputResponses` 的要求， `requestState`—<strong>絕不可</strong> 快取，因為這些結果取決於
並非快取鍵一部分的輸入。

`report://export` 會說明原因。其最終結果帶有 `ttlMs: 30000` 及
`cacheScope: "private"`，但文字內容取決於用戶選擇的格式。
如果用戶端只按 URI 快取，下一次讀取就會重用
先前的答案，而不會再次提出要求。

Python SDK 用戶端會替你遵守此規則。它絕不會快取透過
取得的結果；而以 `input_required`或
`input_responses` 預先填入的呼叫， `request_state` 一律會到達伺服器，不會讀取或寫入快取。
每一輪都算作真正的要求：兩次讀取
會讓 `report://export` 到達伺服器四次。

### 選擇快取模式

每個可快取的呼叫都接受一個 `cache_mode`:

| `cache_mode` | 讀取快取？ | 寫入快取？ | 適用情況 |
| --- | --- | --- | --- |
| `"use"` (預設) | 是 | 是 | 一般讀取。 |
| `"refresh"` | 否 | 是 | 你知道資料已變更，例如在你自行寫入之後。 |
| `"bypass"` | 否 | 否 | 你需要一次性的最新答案，但不想影響快取。 |

### 項目被移除時

TTL 並非令項目過期的唯一原因。用戶端亦會移除：

- 當延續游標傳回 `-32602`
  (`Invalid Params`)時，清單的第一頁。規格指出，如果游標變成
  無效，用戶端 <strong>應</strong> 捨棄所有已快取分頁，並從
  開頭重新擷取。
- 在
  `subscriptions/listen` 串流上收到相符的變更事件時，移除清單或資源。
  [訂閱課程](../../03-GettingStarted/19-subscriptions/README.md)
  會示範串流本身。

### 收到變更通知時使快取失效

規格指出，當收到相關通知時，如果快取回應仍然有效，
該通知 <strong>會使</strong> 已快取的
回應失效，並應將其視為即時過期。在 `2026-07-28`中，變更
通知會透過 `subscriptions/listen` 串流傳送，因此只有在
區塊開啟期間，你才會收到通知。 `client.listen(...)` 區塊

在 Python SDK 中，這項失效處理會 <strong>自動</strong>. 執行。你不必編寫任何
移除程式碼。當監聽串流開啟時，用戶端會在你的迴圈收到事件之前
移除相符的項目：

| 事件 | SDK 移除的項目 |
| --- | --- |
| 工具清單已變更 | 已快取的 `tools/list` 第一頁。 |
| 提示清單已變更 | 已快取的 `prompts/list` 第一頁。 |
| 資源清單已變更 | 已快取的 `resources/list` 及 `resources/templates/list` 第一頁。清單變更不會移除 `resources/read` 項目。 |
| 資源已更新 | 已快取的 `resources/read` 僅限該 URI 的項目。 |

因此，事件發生後的下一次讀取只會恰好到達伺服器一次，而再
下一次讀取又會重新命中快取。如果你透過其他方式得知變更，
例如透過 webhook，請在下一次讀取時自行傳入 `cache_mode="refresh"` 。

`build_server(bus=...)` 會將 `subscriptions/listen` 處理常式連接至
記憶體內事件匯流排，讓測試可以在項目仍然有效時
發佈變更。

## 安全地共用快取儲存區

共用儲存區的閘道或多用戶主機，必須將 **授權
內容**, 區分開來，而不只是區分用戶。同一主體可能具有不同的範圍、
租戶、憑證或有效權限。規格指出，私人
快取 <strong>絕不可</strong> 跨授權內容共用，包括
不同的存取權杖。

此 `AuthorizationContext` 輔助程式位於 [client.py](../../../../04-PracticalImplementation/caching/client.py) ，會根據發行者、主體、租戶、對象、有效範圍、憑證
身分及授權政策修訂版本建立分區。它會在計算欄位雜湊值之前排序
範圍，因此範圍順序不會改變分區。
此可執行的設定範例使用

測試資料 <strong>而非真實的</strong>, 驗證。應用程式則應在憑證通過驗證並解析出有效權限後，從受信任的
驗證及授權中介軟件填入每個欄位：
。
使用自訂儲存區時，必須提供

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

- `partition` 。切勿只使用主體 ID，亦不要信任
  、工具參數或未經驗證的權杖聲明來 `clientInfo`選擇分區。對欄位進行雜湊並不會驗證憑證或授予權限。
  是由受信任的中介軟件指派給
- `credential_id` 單一已驗證憑證的不透明識別碼。即使主體
  和範圍不變，權杖輪換時也要更新此識別碼。不要將持有者權杖放入快取鍵或記錄中。
  會在有效授權變更時更新，例如在沒有新權杖的情況下撤銷
- `policy_revision` 權限。此範例使用以範圍為基礎的政策；如你的政策取決於其他角色
  或聲明，也要將其納入；若無法可靠地識別等同的內容，則停用快取重用。
  每當上述內容欄位中
  任何一項
- 變更時，包括同一主體的範圍縮減，都要使用新的分區 `Client` 建立新的 **。** 授權變更後，切勿重用舊用戶端。
  包括同一主體的範圍縮減。
  授權變更後，切勿重用舊用戶端。
- `target_id` 識別伺服器。使用自訂儲存區時，若
  伺服器不是 URL，例如 stdio 子程序，就必須提供此項。

查閱快取的私人資料前，請先驗證身分並授權。TTL
不會延長憑證的有效期，而且 `cacheScope` 也不能取代
每項資源的存取控制。本實驗的設定檔文字及上下文值只是
測試資料；本實驗不會實作權杖驗證器或權限服務。

> [!WARNING]
> `share_public=True` 會提供伺服器標記為 `"public"` 的項目予每個
> 同樣啟用此功能的分區。只有在信任伺服器會正確
> 標記結果時才啟用此功能。若私人結果被錯誤標記，便會在使用者之間
> 洩漏。無論此設定為何，私人項目絕不會共用。

## 統計送達伺服器的請求數量

只檢查用戶端狀態的快取測試即使通過，用戶端仍可能繼續呼叫
伺服器，或將某位呼叫者的資料提供給另一位呼叫者。本實驗的
伺服器會記錄其處理常式收到的每個請求，以 `(method, cursor or
URI)` 組形式儲存於 `Counters.requests`。TypeScript 移植版會以相同格式記錄
於 `RequestLog`。每項測試都會檢查此記錄，並使用測試時鐘
而非等待 TTL 到期。

| 情境 | 送達伺服器的請求 | Python 測試 | TypeScript 測試 |
| --- | --- | --- | --- |
| 首次讀取 | 1 | `test_cold_warm_and_expired_reads_count_server_requests` | `cold, warm and expired reads count server requests` |
| TTL 內的再次讀取 | 額外 0 次 | 相同測試 | 相同測試 |
| 過期後讀取 | 下次讀取時額外 1 次。過期本身不會發送任何請求。 | 相同測試 | 相同測試 |
| 不同游標 | 第一頁 1 次，之後每次續頁呼叫都會額外 1 次，即使重複使用游標亦然 | `test_each_distinct_cursor_reaches_the_server` | `the first-page walk is cached and each explicit cursor reaches the server` |
| 空游標 `""` | 1 次，以游標形式傳送。系統不會提供快取中的第一頁。 | 相同的 Python 測試，以及 [test_pagination.py](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | `an empty cursor reaches the server and a refresh restarts from the first page` |
| 共用儲存區中的呼叫者切換 | 私人設定檔會按每個授權上下文各發送 1 次請求；兩位呼叫者便會發送 2 次。任何一位呼叫者都不會看到另一位的項目。 | `test_caller_switch_never_serves_another_contexts_private_entry` | `a caller switch never serves another context's private entry` |
| 清單仍新鮮時資源清單有所變更 | 額外 1 次，只發送一次。之後的讀取會再次命中快取，而已讀取的項目會繼續留在快取中。 | `test_list_changed_invalidates_a_fresh_entry_once` | `a list change invalidates a fresh list entry once` |
| 資源已更新 | 僅針對該 URI 額外 1 次 | `test_resource_updated_invalidates_only_that_uri` | `a resource update invalidates only that URI` |
| MRTR 交換或已植入的重試 | 每一輪都會發送，每次皆然：每次已完成的讀取 2 次，每次已植入的重試 1 次 | `test_mrtr_results_and_seeded_retries_are_never_cached` | `MRTR rounds and seeded retries are never cached` |

此 [TypeScript 移植版](typescript/README.md) 有幾處差異，可從請求數量中
看出。用戶端在沒有游標的
`listResources()` 呼叫中會逐頁讀取並快取合併後的清單，因此首次讀取清單會發送兩個
請求。它不會在 `-32602`時逐出快取頁面，因此本實驗會自行
更新頁面。它的 `readResource()` 亦會快取經由
`input_required`取得的結果，因此 TypeScript 實驗會在快取以外執行 MRTR 各輪。

### 分開量度提示前綴的穩定性

命中目錄快取可節省一次 MCP 請求。模型供應商的提示快取
節省的是另一項成本：只有提示開頭部分與上次完全相同時，才會重用處理結果。這是兩個不同的數值，因此
請分開量度。
分開量度。

[client.py](../../../../04-PracticalImplementation/caching/client.py) 會使用
`catalog_prompt_prefix()`將目錄內容整理成模型提示。它會保留伺服器傳回的順序，並排除
每次擷取都會變動的內容。在五次模型回合中 (依次為冷啟動、暖快取、過期、
清單變更後，以及再次暖快取),
`test_prompt_prefix_stability_is_measured_separately_from_cache_hits`
同時記錄這兩個數值：

| 量度項目 | 五次回合的結果 | 原因 |
| --- | --- | --- |
| 目錄快取命中率 | 5 次第一頁讀取中命中 2 次 | 過期及清單變更都會觸發重新擷取。 |
| 穩定的提示前綴 | 1 個不同的前綴 | 目錄內容沒有變更，因此重新擷取後整理出的位元組仍然相同。 |
| 包含擷取時間戳記的前綴 | 5 個不同的前綴 | 即使命中快取，一個易變值仍會令提示快取無法重用。 |

目錄快取命中率低，不一定會令你無法重用提示快取；而命中率
高也不代表一定可以。練習：只根據目錄內容整理面向模型的文字，並採用穩定順序；將時間戳記及請求
ID 排除在提示前綴之外。提示快取屬於模型供應商的功能，
而非 MCP；本實驗不會呼叫模型或量度供應商的快取。
提示快取屬於模型供應商的功能，而非 MCP；本實驗不會呼叫模型或量度供應商的快取。

### 驗證隔離測試確實能失敗

練習：寫好隔離測試後，破壞測試所保障的程式碼，
並確認測試會因預期的原因而失敗。在
[client.py](../../../../04-PracticalImplementation/caching/client.py)中，將 `cache_partition()` 改成在
所有上下文中都傳回同一字串，然後執行：

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_caching.py -k caller_switch
```

此時 Bob 會收到 Alice 的快取設定檔，測試也會失敗。輸出
包括：

```text
AssertionError: assert 'Profile for ... (response 1)' == 'Profile for bob (response 2)'
  - Profile for bob (response 2)
  + Profile for alice (response 1)
```

繼續之前，請還原變更並再次執行測試。若分區值固定時測試仍然
通過，就不能證明呼叫者彼此隔離。

## 驗證行為

以下 [快取測試](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) 會使用真實 SDK 用戶端連接此伺服器。測試會使用測試時鐘，而非等待。它們
會驗證以下事項：
它們會驗證以下事項：

- 清單提示會一直生效，直至 `ttlMs` 時間完整過去，然後才重新擷取。
- 續頁一律會送達伺服器，而過期的游標會逐出
  快取中的第一頁。
- `ttlMs: 0`, `refresh`，以及 `bypass` 的行為符合上表所述。
- 共用儲存區中，第二個主體會重新擷取私人結果。在兩個用戶端都啟用
  `share_public` 時，公開結果會重用，但
  私人結果則不會。
- 只有授權上下文相同，主旨才會重用同一個私人項目。
  權限範圍縮小、憑證輪替、政策修訂版本變更，
  或租戶不同，都會觸發重新讀取，即使啟用了 `share_public=True`.
- 冷啟動、暖快取及過期後的讀取、不同游標、呼叫者切換、清單變更、資源更新及 MRTR 各輪，所發送的請求數量都與
  請求數量表
  [完全一致。](#count-the-requests-that-reach-the-server).
- 提示前綴穩定性會與目錄快取命中率分開量度：
  五次回合中只有兩次命中快取，但前綴只有一個。
- 文件所述的用戶端會列印先前展示的輸出。

這些 [分頁測試](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) 會檢查
空游標與未提供游標會分開處理。

請在此目錄執行 Python 測試套件：

```powershell
python -m pytest -q -p no:cacheprovider ..\samples\python\tests
```

如要在 TypeScript 中執行相同情境，請參閱
[TypeScript 移植版](typescript/README.md).

## 繼續學習

**問題:** 伺服器傳回 `ttlMs: 300000` 的 TTL `tools/list`。你的用戶端應否
每五分鐘呼叫一次？不應該。TTL 會告訴用戶端 `tools/list` 其副本會保持新鮮多久。下次需要清單時，如果副本已過期，便重新擷取。
其副本會保持新鮮多久。下次需要清單時，如果副本已過期，便重新擷取。
其副本會保持新鮮多久。下次需要清單時，如果副本已過期，便重新擷取。

接下來，請在
[訂閱教學](../../03-GettingStarted/19-subscriptions/README.md)中了解變更事件如何取代輪詢，或
返回 [實作指南](../README.md).

## 來源出處

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/caching.py`,
  `src/mcp/client/client.py`，以及 `src/mcp/server/caching.py`.
- `@modelcontextprotocol/client@2.4.0` 和 `@modelcontextprotocol/server@2.4.0`
  的 [TypeScript 移植版](typescript/README.md).
- [快取規格](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  以及 [2026-07-28 變更日誌](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [分頁規格](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->