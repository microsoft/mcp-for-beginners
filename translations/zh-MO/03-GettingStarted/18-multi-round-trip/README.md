# 多輪往返使用者輸入

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

要求使用者選擇筆記樣式，但不保留原始工具請求
開啟。伺服器會傳回 `input_required`；用戶端取得選擇後，並
以新的請求 ID 重試。此工具只會預覽文字：不會呼叫
模型、儲存檔案或執行任何現實世界操作。

## 學習目標

- 在每個請求的用戶端能力中宣告表單引導功能。
- 識別 `input_required`, `inputRequests`，以及受保護的 `requestState`.
- 以原樣回傳狀態，並使用 `inputResponses` 新的 JSON-RPC ID。
- 處理接受、拒絕、取消、格式錯誤的答案及已過期狀態。
- 將延續狀態繫結至呼叫者及引數，但不要聲稱可防止
  重播，亦不要將使用者輸入視為授權。
- 拒絕 `resultType` 用戶端不認識的值，而不是將其視為
  已完成。
- 使用 URL 模式引導收集機密：顯示確切目的地、徵求
  同意、切勿預先擷取，並重試原始請求以取得結果。

## 先決條件

完成 [用戶端課程](../02-client/README.md) 及
[無狀態請求](../17-stateless-core/README.md)。選擇一種實作：

| 語言 | 執行環境 | 固定版本 SDK | 說明 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解決方案](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | 模組化套件 2.4.0；Node 配接器 2.1.2 | [TypeScript 解決方案](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404、 `net10.0` | `ModelContextProtocol` 及 ASP.NET Core 整合 2.4.1 | [C# 解決方案](solution/dotnet/README.md) |

不需要雲端資源或模型憑證。這些是儲存庫
指定的版本，而非最早支援版本；請參閱
[支援最低版本表](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java 只有 URL 模式用戶端；請參閱
[相容性練習 (Java)](#parity-exercise-java)。此處未實作 Rust；
未實作不代表 SDK 功能有所限制。

## 執行並觀察交互

按照所用語言的 README 操作。用戶端預設會啟動真正的 STDIO 伺服器。
如要使用 HTTP，請以 `--http`啟動伺服器，然後將
`--url http://127.0.0.1:8018/mcp` 傳入用戶端。

| 階段 | 實際行為 |
| --- | --- |
| 輸入前 | 用戶端呼叫 `preview_note` ，並帶有 `topic: "MCP"` 及表單引導能力中繼資料。 |
| 需要輸入 | 伺服器以 `resultType: "input_required"`完成該請求，並傳回一個 `style` 輸入請求，其方法為 `elicitation/create`，且包含受保護的延續狀態。 |
| 使用者決定 | 用戶端會詢問使用者要 `brief`, `detailed`, `decline`，還是 `cancel`。無法識別的輸入不代表批准。伺服器不會推送請求至用戶端。 |
| 重試 | 用戶端以相同工具及相同引數呼叫，使用新的 JSON-RPC ID、原樣傳回 `requestState`，以及 `inputResponses.style`。所有必要中繼資料都會再次傳送。 |
| 完成 | 伺服器驗證狀態及答案，然後傳回 `resultType: "complete"`。接受會 `brief` 產生 `brief note about MCP`；拒絕/或取消則會傳回錯誤結果，不含筆記。 |

Python 和 TypeScript 會明確展示這兩次呼叫。C# 則使用其 SDK 的
引導處理常式及自動重試；線路測試會驗證新的 ID、
原樣回傳的狀態、引數及輸入回應，而非假設它們正確。

若用戶端未提供該能力便要求表單輸入，會傳回 `-32021`。Python 和 C#
會在每次工具呼叫時明確檢查。TypeScript 的引導輔助程式會在傳回
輸入請求時進行檢查，包括因缺少答案而重新提示的情況。
若傳回的是已完成的預覽，則不需要引導功能。所有三種
SDK 用戶端在重試時都會繼續宣告表單能力。

### 檢查 `resultType` 再採取行動

《 [基本通訊協定](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
》對結果訂下三項規則：

- 結果 <strong>必須</strong> 包含 `resultType`。在修訂版 2026-07-28 上的伺服器
  若省略此欄位，即傳回無效結果。
- 用戶端不認識的 `resultType` 值 <strong>必須</strong> 視為
  無效。支援的集合包括核心值、 `complete` 及
  `input_required`，以及透過
  能力宣告的擴充值。此用戶端沒有宣告任何擴充能力。
- 用戶端 <strong>必須</strong> 將缺少 `resultType` 視為 `complete` 只適用於
  與較早通訊協定修訂版伺服器向後相容的情況，因為這些伺服器
  不會傳送此欄位。

在 2026-07-28 版 `resultType` 連線上，Python SDK 會拒絕缺少
的工具結果，但會接受例如 `"mystery"`這類未知字串。Python
用戶端會透過一項簡單的 `known()` 檢查來彌補此差異，並在不符合時引發錯誤
，而非列印結果。 `test_result_type.py` 會針對真正的伺服器驗證這兩種情況。
。

## 保護延續狀態

> [!WARNING]
> HTTP 模式使用公開的教學用身分 `Bearer local-alice` 及
> `Bearer local-bob`。它們並非正式環境的驗證機制：其他本機
> 使用者可以冒充其中任何一方。監聽器會繫結至迴路位址、限制 Host，
> 並拒絕瀏覽器 Origin 標頭。切勿將它們公開或建立通道轉送。

伺服器會在此本機邊界推導身分，絕不會從 `clientInfo`
或工具引數取得身分。STDIO 使用程序邊界，而 `local-process`.
正式環境部署需要經獨立驗證的憑證，以及每次呼叫的
授權。

| 實作 | 狀態保護 |
| --- | --- |
| Python | `RequestStateSecurity` 使用隨機的程序本機金鑰、有效期限、SDK 請求繫結及呼叫者繫結回呼。 |
| TypeScript | `createRequestStateCodec` 使用隨機金鑰及有效期限；簽署方法/呼叫者繫結，以及受保護的工具/主題值會在重試時檢查。權杖經過簽署， <strong>但未加密</strong>. |
| C# | 使用 ASP.NET Core 暫時性、限時資料保護；受保護的呼叫者、方法、工具及主題會在重試時檢查。金鑰不會寫入使用者設定檔。 |

狀態會在十分鐘後過期。測試會將 `SAMPLE_STATE_TTL_SECONDS=1` 設為
，以便無須長時間等待即可測試過期情況。所有實作在
重新啟動後都會失去金鑰。真正的多執行個體部署需要安全共用金鑰，並採用
一致的身分邊界。

請讓用戶端無法讀取權杖內容，亦不要在其中放入機密資料。完整性及
有效期限並不會令權杖只能使用一次。測試會刻意重播有效的
延續狀態，並收到相同的無害預覽。會修改資料的工具則
需要持久、繫結呼叫者的冪等性，或以交易方式消耗 nonce。
輸入驗證及使用者同意不能取代授權。

## 驗證行為

每種語言都會使用真正的 SDK 伺服器執行相同的五項測試。測試涵蓋
兩種傳輸方式、實際 SDK 用戶端、已宣告的能力、接受/拒絕/
取消、無效樣式、缺少答案、竄改、呼叫者/主題變更、
過期及安全重播。轉送 HTTP 記錄器會檢查 SDK 用戶端的
新重試 ID 及原樣傳回的狀態。測試只會向由測試啟動的用戶端提供確定性答案；
一般用戶端則會等待使用者選擇。

使用 Inspector 2.18.0 的現代模式探索各伺服器，並列出 `preview_note`.
記錄中的 Inspector 2.17.0 檢查涵蓋 **工具探索，**, 而非互動式 MRTR
完成流程；請使用 SDK 用戶端或測試來完成整個輸入交互。

HTTP 測試只會在伺服器回應真正的 `server/discover`
請求後才啟動。共用的 `readiness.py` 輔助程式會以退避方式重試，最長等待
20 秒，然後以最後一個錯誤失敗，因此速度較慢的電腦不會造成
錯誤的失敗結果。伺服器亦會在列印 URL 前開始監聽。

## 在瀏覽器中詢問，無須暴露憑證

表單就像當面回答接待員的問題：接待員會聽到你的答案，再轉告他人。
URL 模式則像接待員指引你到銀行的私人隔間。你在
隔間內輸入 PIN，接待員完全聽不到。你回來後，接待員會再次詢問
銀行，而銀行會告訴接待員你是否已完成。
。

在本實驗中，接待員就是 MCP 用戶端，隔間則是伺服器在
上託管的小型頁面，重新詢問則是重試原始工具 `127.0.0.1`呼叫。
該工具 `demo_forecast` 需要一個虛構的 API 金鑰，才會傳回
虛構的天氣預報。金鑰絕不會傳送至用戶端、其記錄檔或模型。
此部分只以 Python 實作。

### 選擇表單模式或 URL 模式

| | 表單模式 (`preview_note`) | URL 模式 (`demo_forecast`) |
| --- | --- | --- |
| 伺服器傳送 | `mode: "form"`, `message`，以及 `requestedSchema` | `mode: "url"`, `message`，以及 `url`；不含欄位 |
| 使用者回答 | 在用戶端自己的介面中 | 在伺服器頁面上的瀏覽器中 |
| 用戶端傳回 | `accept` ，並帶有 `content`, `decline`，或 `cancel` | `accept` (僅表示同意), `decline`，或 `cancel`；不含內容 |
| 誰會看到答案 | 用戶端，然後是伺服器 | 只有伺服器 |
| 適用於 | 非敏感選項，例如筆記樣式 | 密碼、API 金鑰、存取權杖、付款憑證 |
| 用戶端選擇加入 | `elicitation.form` (空的 `elicitation` 物件亦表示表單模式) | `elicitation.url` |

> [!IMPORTANT]
> 伺服器 <strong>不得</strong> 使用表單模式要求密碼、API 金鑰、存取
> 權杖或付款憑證，並且 <strong>必須</strong> 為這些資料使用 URL 模式
> ([引導：使用者互動模型](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> 即使是示範，也絕不可在表單中加入密碼欄位。

### 跟隨整個交互流程

```mermaid
sequenceDiagram
    participant Person
    participant Browser
    participant Client as MCP client (url_client.py)
    participant Server as MCP server (url_server.py)
    participant Page as Connect page on 127.0.0.1

    Client->>Server: tools/call demo_forecast, id 1, opts in to elicitation.url
    Server-->>Client: input_required: connect (mode url, url), requestState
    Note over Client: Request id 1 has ended
    Client->>Person: Show server, reason, full URL, highlighted host
    Person-->>Client: open
    Client->>Browser: Open the URL (the client never fetches it)
    Browser->>Page: GET /connect/random-link-id
    Person->>Page: Sign in and enter the API key
    Page->>Server: Store the key for this user (out of band)
    Person-->>Client: Press Enter to retry
    Client->>Server: tools/call demo_forecast, new id 2, same arguments and requestState, connect: accept
    Server-->>Client: complete: forecast text (no key)
```

1. **選擇加入.** 用戶端會在每個請求的
   `{"elicitation": {"form": {}, "url": {}}}` 中宣告
   `_meta["io.modelcontextprotocol/clientCapabilities"]`。伺服器 <strong>不得</strong>
   傳送用戶端不支援的模式
   ([能力](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   若沒有 `url`，伺服器會傳回錯誤 `-32021` ，並帶有
   `data.requiredCapabilities` ，亦不會建立連結。沒有表單後備方式，
   因為機密資料不能使用表單模式。只要傳入任何
   ，Python SDK 就會宣告兩種模式，於是 `elicitation_callback`便會取消 `url_client.py` 它不會呈現的表單請求。
   。
2. **以不透明方式關聯.** 連結末端會附有一個隨機的 32 字元 ID。當中不含
   使用者名稱、城市或金鑰。伺服器會在自身記憶體中儲存擁有者及有效期限，並將相同的 ID 放入
   ，而 `requestState`會封裝相關資料，因此 `MCPServer` 用戶端無法讀取或修改。
   。
3. **徵求同意.** 用戶端會顯示提出請求的伺服器、原因、
   完整 URL 及醒目顯示的主機名稱，並在出現 Punycode、網址前有文字
   以及 `@`非 HTTPS 頁面時顯示警告。只有 `open` 會開啟瀏覽器；任何其他
   答案都會取消請求。用戶端絕不會擷取 URL 或其中繼資料。
4. **透過其他管道完成.** 頁面只會接受最初啟動請求的同一位使用者提供的金鑰，
   只接受來自其自身來源的金鑰，且只接受一次。
5. **重試以取得結果.** `accept` 代表「我已同意」，而非「我已完成」。
   用戶端會重試原始 `tools/call` 請求，並使用新的 JSON-RPC ID、
   相同的引數、原樣傳回的 `requestState`，以及 `inputResponses.connect`.
   。伺服器會檢查自身的儲存資料。如果頁面尚未完成，伺服器會
   傳回另一個 `input_required` 及相同連結，而用戶端不會
   再次徵求同意
   ([URL 模式請求](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

修訂版 2026-07-28 已移除 `notifications/elicitation/complete` 及
`elicitationId` 欄位。用戶端會透過重試原始請求得知結果
，而需要關聯重試的伺服器會將自己的識別碼放入
`requestState` ([變更記錄項目 11](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
。不要等待完成通知。

### 執行 URL 模式實驗室

在 `solution/python`中，並啟用來自
[Python 解決方案](solution/python/README.md) 的環境：

```powershell
python -W error url_client.py
```

輸入 `open`。預設瀏覽器會開啟該頁面。以 `local-process`,
的身份登入，並輸入一個虛構的金鑰，例如 `demo-key-12345` (由 8 至 64 個字母、數字、連字符或
底線)，然後選擇 <strong>連線</strong>. 返回終端機並按 Enter。
每次執行時，連接埠和連結 ID 都會不同：

```text
input_required: original request has ended
Server "Demo forecast" (STDIO: url_server.py) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```

如果在完成前按 Enter，會看到第二行
`input_required` 行和 `The server says the browser step isn't finished yet.`
再次執行並輸入 `decline` ，即可看到明確的非成功結果：

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

使用 `--no-browser` 以輸出 URL，而非開啟瀏覽器。對於 HTTP，
在一個終端機中執行 `python -W error url_server.py --http` ，並在另一個終端機中
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` 。
用戶端會傳送 `Bearer local-alice`，因此請以 `local-alice`.
的身份登入該頁面
這些教學用登入資料是公開的；實際頁面會使用自己的登入方式，例如

### 實驗室如何符合安全規則

除非另有註明，所有規則均來自
[引導頁面](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
。

| 規則 | 強度 | 本實驗室中的做法 |
| --- | --- | --- |
| 顯示哪個伺服器正在要求提供資訊 | 用戶端 <strong>必須</strong> | 提示中會指出伺服器及其傳輸方式。 |
| 提供清晰的拒絕和取消選項 | 用戶端 <strong>必須</strong> | `decline` 以及 `cancel` 在提示中； `cancel` 在等待期間。 |
| 不要預先擷取 URL 或其中繼資料 | 用戶端 <strong>不得</strong> | 用戶端絕不會連線至該頁面；測試會計算每次頁面請求。 |
| 未經明確同意，不要開啟 URL | 用戶端 <strong>不得</strong> | 只有 `open` 會啟動瀏覽器。 |
| 在取得同意前顯示完整 URL | 用戶端 <strong>必須</strong> | `Full URL:` 行會顯示 URL，並逸出非 ASCII 字元。 |
| 醒目標示網域；對 Punycode 發出警告 | 用戶端 <strong>應</strong> | `Destination: >>> host <<<` 及警告。 |
| 開啟 URL，令用戶端和模型無法看到內容或輸入資料 | 用戶端 <strong>必須</strong> | 由系統瀏覽器開啟；用戶端絕不會讀取該頁面。 |
| URL 中不得包含終端使用者資料或預先驗證的存取權 | 伺服器 <strong>不得</strong> | 連結只包含隨機 ID；該頁面仍要求登入。 |
| 完成步驟的使用者必須是啟動步驟的使用者 | 伺服器 <strong>必須</strong> | 該頁面的登入使用者必須與建立連結的呼叫者相符。 |
| 將引導流程綁定至用戶端和使用者身分 | 伺服器 <strong>必須</strong> | 連結和已封存的 `requestState` 會綁定至呼叫者。 |
| 憑證不會經由用戶端傳送；伺服器不會將憑證傳送給用戶端 | <strong>必須</strong> ([OAuth 流程一節](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | 工具結果只會表示金鑰仍留在伺服器上。 |
| 處理拒絕和取消 | 伺服器 <strong>必須</strong> | 伺服器會丟棄連結並傳回錯誤結果。 |
| 開發環境以外請使用 HTTPS | 伺服器 <strong>應</strong> | 迴路位址 HTTP 僅供本實驗室使用。 |

這些做法是練習用途，並非協定規則：每個連結只能使用一次，而且
會在十分鐘後隨請求狀態一同到期，頁面亦會檢查 `Host`
及 `Origin` 並傳送 `no-store` 以及限制性內容安全政策。
URL 模式會連線至第三方服務；這並非登入 MCP 伺服器。
伺服器 <strong>不得</strong> 依賴 URL 模式為自身授權使用者。

### 驗證 URL 模式

在 `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

預期會有 `Ran 27 tests` 和 `OK`。測試會透過注入的回呼代替使用者作答，並以本機 HTTP 用戶端模擬瀏覽器，因此不會有實際瀏覽器
開啟。
已驗證的項目

| 測試位於 | 中，除非另有註明 `test_url_mode.py` 除非另有註明 |
| --- | --- |
| 本機選擇加入 | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| 目的地準確且已取得同意 | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| 不會預先擷取 | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| 不透明的關聯識別 | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| 密碼不會傳送至用戶端 | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| 重試以取得結果；不會 `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| 表單與 URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| 拒絕會明確地呈現為非成功結果 | `test_decline_discards_the_link_and_a_replay_starts_over` |
| 由同一位使用者開始和完成 | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| 未知的 `resultType` 無效 | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### 對等功能練習 (Java)

將 URL 模式用戶端移植至 Java SDK 的新式 API
(`io.modelcontextprotocol.modern`)。完整範例答案位於
[Java URL 模式用戶端](solution/java/README.md)。它只是用戶端；會與 Python
進行通訊 `url_server.py`.

1. 在每個請求的用戶端功能中宣告 `elicitation.url` 。
2. 工具傳回 `input_required` 並附有 URL 模式請求時，請列印
   伺服器名稱、完整 URL 和主機，然後讀取 `open`, `decline`或
   `cancel`.
3. 只有在 `open`之後才開啟 URL，並可 `java.awt.Desktop.browse` 或透過
   列印 URL。不要從用戶端向該 URL 傳送任何 HTTP 請求。
4. 重試原本的 `tools/call` 並使用新的請求 ID、相同的
   引數、完全相同的 `requestState`，以及 `inputResponses.connect`.
5. 拒絕任何 `resultType` 不屬於 `complete` 或 `input_required`.
6. 的值 `url_server.py --http` 將其指向
   `complete:` ，並檢查列印出的 `error: decline:` 和 Python 用戶端的行是否相同。

完整範例答案包含 4 個 JUnit 測試，而 `parity_check.py` 會執行 6 個情境
，逐行比較 Java 和 Python 的對話記錄。仍有一個缺口：
Java SDK 2.2.0 會接受缺少 `resultType` 的結果，並將其視為 `complete`，即使該結果來自
2026-07-28 的伺服器；對等測試也記錄了這一點。開啟實際瀏覽器的功能
<strong>尚未驗證</strong>; 自動化檢查會使用 `--no-browser`.

## 此方案取代的內容

引導功能使用目前的
[MRTR 模式](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
它不會將已棄用的 Sampling 或 Roots 載荷轉變成建議使用的 API。
如要生成模型，請使用現有的
[直接供應商用戶端](../03-llm-client/README.md) 或
[直接呼叫模型 (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
如要取得內容，請使用 [列入允許清單的文件引數](../17-stateless-core/README.md).
請參閱 [第 3.14 課移至何處](../14-sampling/README.md) 以及
[已棄用的登錄表](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## 來源溯源

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  以及 `src/mcp/server/mcpserver/tools/base.py`;
  [MRTR 指南](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  以及 `packages/server/src/server/requestStateCodec.ts`
  ([來源](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  以及 `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([來源](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- URL 模式使用已安裝的 `mcp==2.3.0` 類型 `ElicitRequestURLParams` 及
  `InputRequiredResult` (`mcp_types/_types.py`)。用戶端功能來自
  ，該處宣告表單和 URL `ClientSession` (`mcp/client/session.py`)模式會一併啟用，只要設定了
  便會如此。 `elicitation_callback` 。
- 規格： [引導](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [多輪往返請求 (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` 規則](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  及 [變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

記錄的執行結果和限制載於 [遷移報告](../../working/mcp-2026-07-28-migration.md).
返回 [模組學習路徑](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->