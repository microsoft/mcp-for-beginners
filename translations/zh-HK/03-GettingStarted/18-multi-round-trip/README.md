# 多輪往返使用者輸入

本課的目標是 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

請使用者選擇筆記樣式，而不先行提供原本的工具請求
開啟。伺服器會傳回 `input_required`；用戶端取得決定後，會
以新的請求 ID 重試。此工具只會預覽文字：它不會呼叫
模型、儲存檔案或執行任何現實世界操作。

## 學習目標

- 在每個請求的用戶端功能中宣告支援表單式引導。
- 識別 `input_required`, `inputRequests`，以及受保護的 `requestState`.
- 原樣回傳狀態，並使用 `inputResponses` 新的 JSON-RPC ID。
- 處理接受、拒絕、取消、格式錯誤的答案及已過期的狀態。
- 將延續狀態綁定至呼叫者和引數，但不要聲稱可防止
  重播，亦不要將使用者輸入視為授權。
- 拒絕 `resultType` 用戶端無法識別的
  ，而不要將其視為已完成。
- 使用 URL 模式引導收集機密資料：顯示確切目的地、徵求同意、切勿預先擷取，並重試原始請求以取得結果。
  並重試原始請求以取得結果。

## 先決條件

完成 [用戶端課程](../02-client/README.md) 以及
[無狀態請求](../17-stateless-core/README.md)。選擇一種實作：

| 語言 | 執行環境 | 指定版本的 SDK | 說明 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解決方案](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | 模組化套件 2.4.0；Node 配接器 2.1.2 | [TypeScript 解決方案](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404， `net10.0` | `ModelContextProtocol` 以及 ASP.NET Core 整合 2.4.1 | [C# 解決方案](solution/dotnet/README.md) |

不需要雲端資源或模型憑證。這些是儲存庫
指定的版本，而非最早支援此功能的版本；請參閱
[支援下限表](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java 只有 URL 模式用戶端；請參閱
[功能對照練習 (Java)](#parity-exercise-java)。此處未實作 Rust；
不能據此推斷 SDK 功能有所限制。

## 執行並觀察交換過程

按照你的語言 README 操作。用戶端預設會啟動真正的 STDIO 伺服器。
如要使用 HTTP，請以 `--http`啟動伺服器，然後將
`--url http://127.0.0.1:8018/mcp` 傳入用戶端。

| 階段 | 實際行為 |
| --- | --- |
| 輸入前 | 用戶端呼叫 `preview_note` 時會帶上 `topic: "MCP"` 及表單引導功能中繼資料。 |
| 需要輸入 | 伺服器會以 `resultType: "input_required"`完成該請求，這是 `style` 方法為 `elicitation/create`的輸入請求，並包含受保護的延續狀態。 |
| 使用者決定 | 用戶端會詢問使用者要 `brief`, `detailed`, `decline`，還是 `cancel`。無法識別的輸入不代表同意。伺服器不會推送任何伺服器至用戶端請求。 |
| 重試 | 用戶端會使用相同工具及相同引數呼叫，並採用新的 JSON-RPC ID、原封不動的 `requestState`，以及 `inputResponses.style`。所有必要的中繼資料都會再次傳送。 |
| 完成 | 伺服器驗證狀態和答案後，會傳回 `resultType: "complete"`。接受 `brief` 會產生 `brief note about MCP`；拒絕/或取消則會產生錯誤結果，不會提供筆記。 |

Python 和 TypeScript 會明確展示兩次呼叫。C# 會使用其 SDK 的
引導處理常式和自動重試；線路測試會驗證新的 ID、
原封不動的狀態、引數和輸入回應，而非假設它們正確。

若未具備該功能，用戶端卻請求表單輸入，便會傳回 `-32021`。Python 和 C#
會在每次工具呼叫時明確檢查。TypeScript 的引導輔助程式會在傳回輸入請求時檢查，
包括答案缺失後重新提示的情況。
若預覽已完成，則不需要引導。三個
SDK 用戶端在重試時都會繼續宣告表單功能。

### 在採取行動前 `resultType` 先檢查

基本 [通訊協定](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
為結果訂下三項規則：

- 結果 **MUST** 包含 `resultType`。在修訂版 2026-07-28 上，
  若伺服器遺漏此項，傳回的結果便無效。
- 用戶端無法識別的 `resultType` 值 **MUST** 視為
  無效。支援的集合包括核心值、 `complete` 及
  `input_required`，以及透過
  功能所宣告的擴充值。此用戶端沒有宣告任何擴充值。
- 用戶端 **MUST** 將缺少 `resultType` 視為 `complete` 僅適用於
  向較早通訊協定修訂版的伺服器提供向下相容性；這些伺服器
  不會傳送此欄位。

Python SDK 會在 2026-07-28 `resultType` 連線上，拒絕缺少
的工具結果，但會接受例如 `"mystery"`這類未知字串。Python
用戶端會以簡單的 `known()` 檢查補足這個缺口，若不符合便會引發錯誤
，而不是列印結果。 `test_result_type.py` 會以真正的伺服器驗證這兩種情況。
會以真正的伺服器驗證這兩種情況。

## 保護延續狀態

> [!WARNING]
> HTTP 模式會使用教學用途的公開身分 `Bearer local-alice` 及
> `Bearer local-bob`。它們並非正式環境的驗證方式：其他本機使用者可以冒充任何一方。
> 監聽器會綁定至迴圈位址、限制 Host，
> 並拒絕瀏覽器 Origin 標頭。切勿公開或建立通道轉送。

伺服器會在這個本機邊界推導身分，絕不會從 `clientInfo`
或工具引數取得。STDIO 則使用程序邊界，並 `local-process`.
正式部署需要經獨立驗證的憑證，以及每次呼叫的
授權。

| 實作 | 狀態保護 |
| --- | --- |
| Python | `RequestStateSecurity` 使用隨機的程序本機金鑰、到期時間、SDK 請求綁定，以及呼叫者綁定回呼。 |
| TypeScript | `createRequestStateCodec` 使用隨機金鑰和到期時間；簽署方法/呼叫者綁定，以及在重試時核對受保護的工具/主題值。權杖已簽署， <strong>但未加密</strong>. |
| C# | 使用 ASP.NET Core 暫時性、具時限的資料保護；在重試時核對受保護的呼叫者、方法、工具及主題。金鑰不會寫入使用者設定檔。 |

狀態會在十分鐘後到期。測試會將 `SAMPLE_STATE_TTL_SECONDS=1` 設為
，以便無需長時間等待便能測試到期情況。所有實作都會在
重新啟動時遺失金鑰。真正的多執行個體部署需要安全共用金鑰，並使用
一致的身分邊界。

權杖對用戶端應保持不透明，亦不要在其中放入機密資料。完整性和
到期時間並不會令權杖只能使用一次。測試刻意重播有效的
延續狀態，並收到相同的無害預覽。會修改資料的工具則
需要具持久性的呼叫者綁定冪等機制，或以交易方式消耗 nonce。
輸入驗證和使用者同意不能取代授權。

## 驗證行為

每種語言都會使用其真正的 SDK 伺服器執行相同的五項測試。測試涵蓋
兩種傳輸方式、實際的 SDK 用戶端、已宣告的功能、接受/拒絕/
取消、無效樣式、缺少答案、竄改、呼叫者/主題變更、
到期及安全重播。轉送 HTTP 記錄器會檢查 SDK 用戶端重試時使用的新 ID，以及原封不動的狀態回傳。測試只會向由測試啟動的
用戶端提供確定性答案；一般用戶端會等待使用者選擇。
用戶端會等待使用者選擇。

使用 Inspector 2.18.0 的現代模式來探索每個伺服器及列出 `preview_note`.
記錄中的 Inspector 2.17.0 檢查涵蓋 **工具探索，**, 而非互動式 MRTR
完成流程；完整的輸入交換請使用 SDK 用戶端或測試。

HTTP 測試只會在伺服器回應真正的 `server/discover`
請求後才開始。共用的 `readiness.py` 輔助程式會以退避方式重試，最長 20
秒，然後以最後一個錯誤失敗，因此即使機器速度較慢，也不會
誤報失敗。伺服器亦會先開始監聽，才列印其 URL。

## 在瀏覽器中詢問，且不暴露憑證

表單就像大聲回答接待員的問題：接待員會聽到你的答案，再轉達出去。
URL 模式則像接待員指示你前往銀行的私人小室。你在
小室內輸入 PIN 碼，接待員不會聽到。你回來後，
接待員會再次詢問銀行，而銀行會告知你是否已完成。
接待員會再次詢問銀行，而銀行會告知你是否已完成。

在本實驗中，接待員是 MCP 用戶端；小室是伺服器託管的
小型頁面，位於 `127.0.0.1`；再次詢問則是重試原本的工具
呼叫。 `demo_forecast` 工具需要一個虛構的 API 金鑰，才能傳回
虛構的天氣預報。金鑰不會傳到用戶端、其記錄或模型。
此部分只以 Python 實作。

### 選擇表單模式或 URL 模式

| | 表單模式 (`preview_note`) | URL 模式 (`demo_forecast`) |
| --- | --- | --- |
| 伺服器傳送 | `mode: "form"`, `message`，以及 `requestedSchema` | `mode: "url"`, `message`，以及 `url`；不含欄位 |
| 使用者回答 | 在用戶端自己的介面中 | 在伺服器頁面上的瀏覽器中 |
| 用戶端傳回 | `accept` ，並附上 `content`, `decline`，或 `cancel` | `accept` (僅表示同意), `decline`，或 `cancel`；不含內容 |
| 誰會看到答案 | 用戶端，然後是伺服器 | 只有伺服器 |
| 適用於 | 不敏感的選擇，例如筆記樣式 | 密碼、API 金鑰、存取權杖、付款憑證 |
| 用戶端選擇加入 | `elicitation.form` (空的 `elicitation` 物件也表示表單模式) | `elicitation.url` |

> [!IMPORTANT]
> 伺服器 **MUST NOT** 使用表單模式索取密碼、API 金鑰、存取
> 權杖或付款憑證，並且 **MUST** 使用 URL 模式索取這些資料
> ([引導：使用者互動模型](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> 即使是示範，也絕不要在表單中加入密碼欄位。

### 跟隨交換流程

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
   `_meta["io.modelcontextprotocol/clientCapabilities"]`。伺服器 **MUST NOT**
   傳送用戶端不支援的模式
   ([功能](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   若沒有 `url`，伺服器會傳回錯誤 `-32021` ，並附上
   `data.requiredCapabilities` ，且不會建立連結。沒有表單模式作後備，
   因為機密資料不能使用表單模式。只要你傳入任何
   ，Python SDK 就會同時宣告兩種模式，因此 `elicitation_callback`會取消 `url_client.py` 它不會顯示的表單請求。
   它不會顯示的表單請求。
2. **以不透明方式關聯.** 連結的結尾是隨機的 32 字元 ID。當中不會包含
   使用者名稱、城市或金鑰。伺服器會在自己的記憶體中保存擁有者和到期時間，並將相同的 ID 放入
   ，而 `requestState`會將其封存，讓 `MCPServer` 用戶端無法讀取或更改。
   用戶端無法讀取或更改。
3. **徵求同意.** 用戶端會顯示提出要求的伺服器、原因、
   完整 URL 及醒目標示的主機，並就 Punycode、文字
   欺騙 `@`及非 HTTPS 頁面顯示警告。只有 `open` 會開啟瀏覽器；任何其他
   答案都會取消請求。用戶端絕不會擷取 URL 或其中繼資料。
4. **在帶外完成.** 頁面只會接受由同一位
   發起請求的人所提供的金鑰，而且只會接受來自其自身來源的金鑰，並且只接受一次。
5. **重試以取得結果.** `accept` 代表「我已同意」，而非「我已完成」。
   用戶端會重試原本的 `tools/call` ，並使用新的 JSON-RPC ID、
   相同的引數、原封不動的 `requestState`，以及 `inputResponses.connect`.
   。伺服器會檢查自己的儲存資料。如果頁面尚未完成，伺服器會
   再次傳回 `input_required` 及相同的連結，而用戶端不會
   再次徵求同意
   ([URL 模式請求](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

修訂版 2026-07-28 移除了 `notifications/elicitation/complete` 以及
`elicitationId` 欄位。用戶端會透過重試原本的請求得知結果；需要關聯重試的伺服器則會將自己的識別碼放入
需要關聯重試的伺服器則會將自己的識別碼放入
`requestState` ([變更記錄項目 11](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
不要等待完成通知。

### 執行 URL 模式實驗

喺 `solution/python`入面，使用
[Python solution](solution/python/README.md) 所提供的環境：

```powershell
python -W error url_client.py
```

輸入 `open`。預設瀏覽器會開啟該頁面。以 `local-process`,
輸入一個虛構的金鑰，例如 `demo-key-12345` (8 至 64 個字母、數字、連字號或
底線)，然後選取 **Connect**. 返回終端機並按 Enter。
每次執行的埠號和連結 ID 都不同：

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

如果你未完成就按 Enter，會看到第二個
`input_required` 行，以及 `The server says the browser step isn't finished yet.`
再次執行並輸入 `decline` 即可看到清晰的非成功結果：

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

使用 `--no-browser` 以列印 URL，而不是開啟瀏覽器。若使用 HTTP，
在一個終端機中執行 `python -W error url_server.py --http` ，並在另一個終端機中執行
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` 。
客戶端會傳送 `Bearer local-alice`，因此請以 `local-alice`.
這些教學用登入資料是公開的；真實頁面會使用自己的登入方式，例如
OpenID Connect 工作階段。

### 實驗如何符合安全規則

除非另有註明，所有規則均來自
[elicitation 頁面](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
。

| 規則 | 強度 | 本實驗中的做法 |
| --- | --- | --- |
| 顯示哪個伺服器正在要求資料 | 客戶端 **MUST** | 提示會指出伺服器及其傳輸方式。 |
| 提供清晰的拒絕和取消選項 | 客戶端 **MUST** | `decline` 和 `cancel` 會在提示中顯示； `cancel` 則會在等待期間顯示。 |
| 不要預先擷取 URL 或其中繼資料 | 客戶端 **MUST NOT** | 客戶端絕不會連線至該頁面；測試會計算每次頁面要求。 |
| 未經明確同意，不要開啟 URL | 客戶端 **MUST NOT** | 只有 `open` 會啟動瀏覽器。 |
| 在取得同意前顯示完整 URL | 客戶端 **MUST** | `Full URL:` 行會顯示 URL，並轉義非 ASCII 字元。 |
| 標示網域；對 Punycode 發出警告 | 客戶端 **SHOULD** | `Destination: >>> host <<<` 和警告。 |
| 開啟 URL，避免客戶端和模型看到內容或輸入資料 | 客戶端 **MUST** | 會由系統瀏覽器開啟；客戶端絕不會讀取該頁面。 |
| URL 中不得包含終端使用者資料或預先驗證的存取權 | 伺服器 **MUST NOT** | 連結只包含隨機 ID；該頁面仍要求登入。 |
| 完成步驟的使用者必須是啟動步驟的使用者 | 伺服器 **MUST** | 頁面登入的使用者必須與建立連結的呼叫者相符。 |
| 將 elicitation 綁定至客戶端和使用者身分 | 伺服器 **MUST** | 連結和密封的 `requestState` 都會綁定至呼叫者。 |
| 憑證不會經過客戶端傳輸；伺服器不會將憑證傳送給客戶端 | **MUST** ([OAuth 流程一節](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | 工具結果只會指出金鑰仍留在伺服器上。 |
| 處理拒絕和取消 | 伺服器 **MUST** | 伺服器會丟棄連結並傳回錯誤結果。 |
| 在開發環境以外使用 HTTPS | 伺服器 **SHOULD** | 本實驗只會在迴圈本機使用 HTTP。 |

這些做法是練習用途，並非協定規則：每個連結只能使用一次，並且
會在十分鐘後隨要求狀態一同到期；頁面亦會檢查 `Host`
和 `Origin` ，並傳送 `no-store` 以及限制性內容安全政策。
URL 模式會連線至第三方服務；這並非登入 MCP 伺服器。
伺服器 **MUST NOT** 依賴 URL 模式來授權使用者存取伺服器本身。

### 驗證 URL 模式

在 `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

預期 `Ran 27 tests` 和 `OK`。測試會透過注入的回呼代表使用者作答，並以本機 HTTP 客戶端模擬瀏覽器，故不會開啟真正的瀏覽器。
測試會透過注入的回呼代表使用者作答，並以本機 HTTP 客戶端模擬瀏覽器，故不會開啟真正的瀏覽器。
開啟。

| 已驗證的內容 | 中的測試 `test_url_mode.py` 除非另有註明 |
| --- | --- |
| 本機自願啟用 | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| 目的地和同意內容完全相符 | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| 不會預先擷取 | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| 不透明的關聯識別 | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| 密碼不會離開客戶端 | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| 重試以取得結果；不會 `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| 表單與 URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| 拒絕會產生清晰的非成功結果 | `test_decline_discards_the_link_and_a_replay_starts_over` |
| 由同一使用者啟動並完成 | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| 未知的 `resultType` 無效 | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### 一致性練習 (Java)

使用 Java SDK 的現代 API，將 URL 模式客戶端移植過去
(`io.modelcontextprotocol.modern`)。完整範例解答位於
[Java URL-mode client](solution/java/README.md)。這只是客戶端；它會與 Python
通訊 `url_server.py`.

1. 在每個要求的客戶端功能中宣告 `elicitation.url` 。
2. 當工具以 URL 模式要求傳回 `input_required` 時，列印
   伺服器名稱、完整 URL 和主機，然後讀取 `open`, `decline`或
   `cancel`.
3. 只有在 `open`之後才開啟 URL，並且 `java.awt.Desktop.browse` 或透過
   列印出來。不要從客戶端向該 URL 傳送任何 HTTP 要求。
4. 重試原本的 `tools/call` ，使用新的要求 ID、相同的
   引數、完全相同的 `requestState`，以及 `inputResponses.connect`.
5. 拒絕任何 `resultType` 以外的值，除了 `complete` 或 `input_required`.
6. 將它指向 `url_server.py --http` ，並檢查其列印內容是否與 Python 客戶端的相同
   `complete:` 和 `error: decline:` 行。

完整範例解答包含 4 個 JUnit 測試，而 `parity_check.py` 會執行 6 個情境
逐行比較 Java 和 Python 的輸出記錄。仍有一項差異：
Java SDK 2.2.0 會將缺少 `resultType` 的結果接受為 `complete`，即使該結果來自
2026-07-28 伺服器，一致性測試亦有記錄此情況。開啟真正的瀏覽器一事
<strong>未經驗證</strong>; 自動化檢查會使用 `--no-browser`.

## 此方案取代的內容

Elicitation 使用目前的
[MRTR 模式](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
它不會將已棄用的 Sampling 或 Roots payload 轉變成建議使用的 API。
如要生成模型內容，請使用現有的
[直接連接供應商的客戶端](../03-llm-client/README.md) 或
[直接呼叫模型 (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
如需上下文，請使用 [允許清單中的文件引數](../17-stateless-core/README.md).
請參閱 [課程 3.14 將](../14-sampling/README.md) 和
[移至已棄用的登錄表](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## 來源出處

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  和 `src/mcp/server/mcpserver/tools/base.py`;
  [MRTR 指南](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  和 `packages/server/src/server/requestStateCodec.ts`
  ([來源](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  和 `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([來源](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- URL 模式使用已安裝的 `mcp==2.3.0` 類型 `ElicitRequestURLParams` 以及
  `InputRequiredResult` (`mcp_types/_types.py`)。客戶端功能來自
  ，其會在設定 `ClientSession` (`mcp/client/session.py`)時一併宣告表單和 URL
  模式。 `elicitation_callback` 。
- 規格： [elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [multi round-trip requests (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` 規則](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  以及 [變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

記錄的執行結果和限制載於 [遷移報告](../../working/mcp-2026-07-28-migration.md).
返回 [模組學習路徑](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->