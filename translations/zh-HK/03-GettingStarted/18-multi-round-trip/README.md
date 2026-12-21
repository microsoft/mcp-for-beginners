# 多輪往返使用者輸入

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

要求使用者選擇筆記樣式，但不要保留原始工具要求
開啟。伺服器會傳回 `input_required`；用戶端取得決定後，並
以新的要求 ID 重試。此工具只會預覽文字：不會呼叫
模型、儲存檔案或執行任何現實世界操作。

## 學習目標

- 在每個要求的用戶端功能中宣告支援表單徵詢。
- 識別 `input_required`, `inputRequests`，以及受保護的 `requestState`.
- 原樣回傳狀態，並使用 `inputResponses` 新的 JSON-RPC ID。
- 處理接受、拒絕、取消、格式錯誤的答案及已過期狀態。
- 將延續狀態綁定至呼叫者及其引數，但不要聲稱能防止
  重播，也不要將使用者輸入視為授權。
- 拒絕 `resultType` 用戶端不認識的內容，而不是將其視為
  已完成。
- 使用 URL 模式徵詢收集秘密資料：顯示確切目的地、徵求同意、絕不預先擷取，並重試原始要求以取得結果。
  以及重試原始要求以取得結果。

## 先決條件

完成 [用戶端課程](../02-client/README.md) 和
[無狀態要求](../17-stateless-core/README.md)。選擇一種實作：

| 語言 | 執行環境 | 指定 SDK 版本 | 指引 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解決方案](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Modular packages 2.4.0；Node adapter 2.1.2 | [TypeScript 解決方案](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404、 `net10.0` | `ModelContextProtocol` 以及 ASP.NET Core integration 2.4.1 | [C# 解決方案](solution/dotnet/README.md) |

不需要雲端資源或模型憑證。這些是此儲存庫
指定的版本，而非最早支援的版本；請參閱
[支援版本下限表](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java 只支援 URL 模式用戶端；請參閱
[相容性練習 (Java)](#parity-exercise-java)。此處未實作 Rust；
不能由此推斷 SDK 功能有所限制。

## 執行並觀察交換過程

按照所用語言的 README 操作。用戶端預設會啟動真正的 STDIO 伺服器。
如使用 HTTP，請以 `--http`啟動伺服器，然後將
`--url http://127.0.0.1:8018/mcp` 傳給用戶端。

| 階段 | 實際行為 |
| --- | --- |
| 輸入前 | 用戶端呼叫 `preview_note` ，並附上 `topic: "MCP"` 及表單徵詢功能中繼資料。 |
| 需要輸入 | 伺服器以 `resultType: "input_required"`完成該要求，並傳回 `style` 輸入要求，其方法為 `elicitation/create`，並附上受保護的延續狀態。 |
| 使用者決定 | 用戶端會詢問 `brief`, `detailed`, `decline`或 `cancel`。無法識別的輸入不會視為批准。伺服器不會推送任何請求給用戶端。 |
| 重試 | 用戶端以相同引數呼叫相同工具，使用新的 JSON-RPC ID、完全相同的 `requestState`，以及 `inputResponses.style`。所有必要中繼資料都會再次傳送。 |
| 完成 | 伺服器驗證狀態及答案，然後傳回 `resultType: "complete"`接受會 `brief` 產生 `brief note about MCP`；拒絕或/取消則會傳回錯誤結果，不附帶筆記。 |

Python 和 TypeScript 會明確展示這兩次呼叫。C# 使用其 SDK 的
徵詢處理常式和自動重試；線路測試會驗證新的 ID、
未變更的狀態、引數及輸入回應，而非假定它們正確。

未提供該功能時要求表單輸入會傳回 `-32021`。Python 和 C#
會在每次工具呼叫時明確檢查。TypeScript 的徵詢輔助工具會在傳回輸入要求時檢查
，包括在缺少答案後重新提示時。
若預覽已完成，則不需要徵詢。三個
SDK 用戶端在重試時都會繼續宣告支援表單功能。

### 在採取行動前檢查 `resultType` 再採取行動

《 [基本協定](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
》為結果訂下三項規則：

- 結果 <strong>必須</strong> 包含 `resultType`。採用修訂版 2026-07-28 的伺服器若
  省略此欄位，傳回的結果便無效。
- 用戶端不認識的 `resultType` 值 <strong>必須</strong> 視為
  無效。支援的集合包括核心值、 `complete` 及
  `input_required`，以及透過
  功能宣告的擴充值。此用戶端沒有宣告任何擴充功能。
- 用戶端 <strong>必須</strong> 將缺少的 `resultType` 視為 `complete` 僅適用於
  與較早協定修訂版的伺服器保持向後相容；這些伺服器
  不會傳送此欄位。

在 2026-07-28 的 `resultType` 連線中，Python SDK 會拒絕缺少
的工具結果，但會接受例如 `"mystery"`這類未知字串。Python
用戶端會透過簡單的 `known()` 檢查彌補這個缺口，並在檢查失敗時報錯
，而不是列印結果。 `test_result_type.py` 會使用真正的伺服器驗證這兩種情況。
會使用真正的伺服器驗證這兩種情況。

## 保護延續狀態

> [!WARNING]
> HTTP 模式使用公開的教學用身分 `Bearer local-alice` 及
> `Bearer local-bob`。這些並非正式環境的驗證方式：其他本機使用者
> 可以冒充其中任何一方。監聽器會綁定至 loopback、限制 Host，
> 並拒絕瀏覽器 Origin 標頭。切勿公開或建立通道轉送。

伺服器會在這個本機邊界取得身分，絕不會從 `clientInfo`
或工具引數取得。STDIO 則使用程序邊界，並 `local-process`.
正式環境部署需要經獨立驗證的憑證，以及逐次呼叫
授權。

| 實作 | 狀態保護 |
| --- | --- |
| Python | `RequestStateSecurity` 使用隨機的程序本機金鑰、到期時間、SDK 要求綁定，以及呼叫者綁定回呼。 |
| TypeScript | `createRequestStateCodec` 使用隨機金鑰及到期時間；以簽署方式處理方法/呼叫者綁定和受保護的工具/主題值，並在重試時進行檢查。權杖已簽署， <strong>但未加密</strong>. |
| C# | 使用 ASP.NET Core 暫存且有時限的資料保護；受保護的呼叫者、方法、工具及主題都會在重試時檢查。不會將金鑰寫入使用者設定檔。 |

狀態會在十分鐘後到期。測試會將 `SAMPLE_STATE_TTL_SECONDS=1` 設為
，無需等待太久便可測試到期情況。所有實作在重新啟動後都會失去金鑰。
真正的多執行個體部署需要安全地共用金鑰，並維持一致的
身分邊界。

讓用戶端無法讀取權杖內容，也不要在其中放入秘密資料。完整性和
到期時間不會令權杖只能使用一次。測試會刻意重播有效的
延續狀態，並收到相同的無害預覽。會修改資料的工具則
需要持久且綁定呼叫者的冪等性，或以交易方式消耗 nonce。
輸入驗證及使用者同意不能取代授權。

## 驗證行為

每種語言都會使用真正的 SDK 伺服器執行相同的五項測試。測試涵蓋
兩種傳輸方式、實際 SDK 用戶端、已宣告的功能、接受/拒絕/
取消、無效樣式、缺少答案、竄改、呼叫者/主題變更、
到期時間及安全重播。HTTP 轉送記錄器會檢查 SDK 用戶端重試時使用的新 ID，以及原樣回傳的狀態。測試只會向由測試啟動的用戶端提供確定性答案；一般用戶端會等待使用者作出選擇。
測試只會向由測試啟動的用戶端提供確定性答案；一般用戶端會等待使用者作出選擇。
一般用戶端會等待使用者作出選擇。

使用 Inspector 2.18.0 的現代模式探索每個伺服器並列出 `preview_note`.
記錄中的 Inspector 2.17.0 檢查涵蓋了 <strong>工具探索</strong>, 而非互動式 MRTR
完成；完整輸入交換請使用 SDK 用戶端或測試。

只有在伺服器回應真正的 `server/discover`
要求後，HTTP 測試才會啟動。共用的 `readiness.py` 輔助工具會使用退避策略重試，最長 20
秒，然後以最後一個錯誤失敗，因此機器速度較慢也不會造成
錯誤失敗。伺服器亦會在列印 URL 前開始監聽。

## 在瀏覽器中詢問而不暴露憑證

表單就像大聲回答接待員的問題：接待員
會聽到你的答案並轉達。URL 模式則像接待員指引你到一個屬於銀行的
私人房間。你在房間內輸入 PIN，接待員不會聽到。你回來後，
接待員會再次詢問銀行，而銀行會告知你是否已完成。
接待員會再次詢問銀行，而銀行會告知你是否已完成。

在這個實驗中，接待員就是 MCP 用戶端，房間是一個由伺服器託管於
上的小型頁面 `127.0.0.1`，再次詢問則是重試原始工具
呼叫。這個 `demo_forecast` 工具需要一個虛構的 API 金鑰，才會傳回
虛構的天氣預報。金鑰不會傳給用戶端、寫入其記錄或交給模型。
此部分只以 Python 實作。

### 選擇表單模式或 URL 模式

| | 表單模式 (`preview_note`) | URL 模式 (`demo_forecast`) |
| --- | --- | --- |
| 伺服器傳送 | `mode: "form"`, `message`，以及 `requestedSchema` | `mode: "url"`, `message`，以及 `url`；不含欄位 |
| 使用者回答 | 在用戶端自己的介面中 | 在伺服器頁面上的瀏覽器中 |
| 用戶端傳回 | `accept` 並附上 `content`, `decline`，或 `cancel` | `accept` (只表示同意), `decline`，或 `cancel`；不含內容 |
| 誰會看到答案 | 用戶端，然後是伺服器 | 只有伺服器 |
| 適用於 | 非敏感選擇，例如筆記樣式 | 密碼、API 金鑰、存取權杖、付款憑證 |
| 用戶端選擇加入 | `elicitation.form` (空的 `elicitation` 物件亦代表表單模式) | `elicitation.url` |

> [!IMPORTANT]
> 伺服器 <strong>不得</strong> 使用表單模式要求密碼、API 金鑰、存取
> 權杖或付款憑證，而且 <strong>必須</strong> 對這些資料使用 URL 模式
> ([徵詢：使用者互動模型](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> 即使是示範，也絕不要在表單中加入密碼欄位。

### 依照交換流程操作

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

1. **選擇加入.** 用戶端會在每個要求的
   `{"elicitation": {"form": {}, "url": {}}}` 中宣告
   `_meta["io.modelcontextprotocol/clientCapabilities"]`。伺服器 <strong>不得</strong>
   傳送用戶端不支援的模式
   ([功能](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   若沒有 `url`，伺服器會傳回錯誤 `-32021` 並附上
   `data.requiredCapabilities` ，而且不會建立連結。沒有表單後備方案，
   因為秘密資料不能使用表單模式。只要傳入任何
   ，Python SDK 就會同時宣告兩種模式，因此 `elicitation_callback`會取消 `url_client.py` 不會呈現的表單要求。
   會取消不會呈現的表單要求。
2. **以不透明方式關聯.** 連結尾端會附有隨機的 32 字元 ID。它不包含
   使用者名稱、城市或金鑰。伺服器會在自己的記憶體中保存擁有者和到期時間，並將相同 ID 放入
   ，而 `requestState`會將其封存，令 `MCPServer` 用戶端無法讀取或更改。
   用戶端無法讀取或更改。
3. **徵求同意.** 用戶端會顯示提出要求的伺服器、原因、
   完整 URL 及醒目的主機名稱，並提示 Punycode、
   之前的文字 `@`及非 HTTPS 頁面。只有 `open` 會開啟瀏覽器；任何其他
   答案都會取消。用戶端絕不會擷取 URL 或其中繼資料。
4. **在外部完成.** 頁面只接受發起要求的同一人提供的金鑰，
   只接受來自其自身來源的提交，而且只能提交一次。
5. **重試以取得結果.** `accept` 表示「我已同意」，而非「我已完成」。
   用戶端會重試原始的 `tools/call` ，使用新的 JSON-RPC ID、
   相同的引數、完全相同的 `requestState`，以及 `inputResponses.connect`.
   伺服器會檢查自己的儲存資料。如果頁面尚未完成，伺服器
   會傳回另一個 `input_required` ，附上相同連結，而用戶端不會
   再次徵求同意
   ([URL 模式要求](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

修訂版 2026-07-28 移除了 `notifications/elicitation/complete` 及
`elicitationId` 欄位。用戶端會透過重試原始
要求得知結果；需要關聯重試的伺服器會將自己的識別碼放入
`requestState` ([變更記錄項目 11](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
不要等待完成通知。

### 執行 URL 模式實驗室

在 `solution/python`中，並使用
[Python 解決方案](solution/python/README.md) 所提供的環境：

```powershell
python -W error url_client.py
```

輸入 `open`。預設瀏覽器會開啟頁面。以 `local-process`,
的身分登入，輸入自訂密鑰，例如 `demo-key-12345` (個字母、數字、連字號或
底線)，然後選擇 <strong>連線</strong>. 返回終端機並按 Enter。
每次執行的連接埠和連結 ID 都不同：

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

如果你在完成前按 Enter，會看到第二
`input_required` 行和 `The server says the browser step isn't finished yet.`
再次執行並輸入 `decline` 即可看到明確的非成功結果：

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

使用 `--no-browser` 以輸出 URL 而非開啟瀏覽器。對於 HTTP，
在一個終端機中執行 `python -W error url_server.py --http` ，並在另一個終端機中執行
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` 。
客戶端會傳送 `Bearer local-alice`，因此以 `local-alice`.
這些教學用登入是公開的；實際頁面會使用自己的登入方式，例如
OpenID Connect 工作階段。

### 實驗室如何符合安全規則

所有規則均來自
[資料收集頁面](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
除非另有註明。

| 規則 | 強度 | 本實驗室中的做法 |
| --- | --- | --- |
| 顯示哪個伺服器正在要求資訊 | 客戶端 <strong>必須</strong> | 提示會指出伺服器名稱及其傳輸方式。 |
| 提供清晰的拒絕和取消選項 | 客戶端 <strong>必須</strong> | `decline` 及 `cancel` 在提示中；並在 `cancel` 等待期間。 |
| 不要預先擷取 URL 或其中繼資料 | 客戶端 <strong>不得</strong> | 客戶端絕不會連線到頁面；測試會計算每次頁面請求。 |
| 未經明確同意，不要開啟 URL | 客戶端 <strong>不得</strong> | 只有 `open` 會啟動瀏覽器。 |
| 在取得同意前顯示完整 URL | 客戶端 <strong>必須</strong> | `Full URL:` 行，並將非 ASCII 字元跳脫。 |
| 突顯網域；對 Punycode 發出警告 | 客戶端 <strong>應該</strong> | `Destination: >>> host <<<` 和警告。 |
| 開啟 URL，令客戶端和模型無法看到內容或輸入 | 客戶端 <strong>必須</strong> | 系統瀏覽器會開啟頁面；客戶端絕不會讀取頁面。 |
| URL 中不得包含終端使用者資料或預先驗證的存取權 | 伺服器 <strong>不得</strong> | 連結只包含隨機 ID；頁面仍然要求登入。 |
| 完成步驟的使用者必須是啟動步驟的使用者 | 伺服器 <strong>必須</strong> | 頁面登入的使用者必須與建立連結的呼叫者相符。 |
| 將資料收集綁定至客戶端和使用者身分 | 伺服器 <strong>必須</strong> | 連結和密封的 `requestState` 均綁定至呼叫者。 |
| 認證資料不會經過客戶端傳輸；伺服器不會將其傳送給客戶端 | <strong>必須</strong> ([OAuth 流程一節](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | 工具結果只表示密鑰保留在伺服器上。 |
| 處理拒絕和取消 | 伺服器 <strong>必須</strong> | 伺服器會丟棄連結並傳回錯誤結果。 |
| 在開發環境以外使用 HTTPS | 伺服器 <strong>應該</strong> | 迴路 HTTP 只供本實驗室使用。 |

這些選擇是練習內容，而非協定規則：每個連結只能使用一次，並且
請求狀態會在十分鐘後過期，而頁面會檢查 `Host`
和 `Origin` 並傳送 `no-store` 以及限制性內容安全政策。
URL 模式會連線至第三方服務；它並非登入 MCP 伺服器。
伺服器 <strong>不得</strong> 依賴 URL 模式來授權自身的使用者。

### 驗證 URL 模式

在 `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

預期 `Ran 27 tests` 和 `OK`。測試透過注入的回呼代表使用者作答
，並以本機 HTTP 客戶端模擬瀏覽器，因此不會有真正的瀏覽器
開啟。

| 已證明的內容 | 在 `test_url_mode.py` 中的測試，除非另有註明 |
| --- | --- |
| 本機選擇加入 | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| 精確目的地和同意 | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| 不預先擷取 | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| 不透明的關聯識別 | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| 密碼不會傳到客戶端 | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| 為取得結果而重試；不會有 `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| 表單與 URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| 拒絕會明確地回報非成功 | `test_decline_discards_the_link_and_a_replay_starts_over` |
| 同一使用者開始及完成 | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| 未知的 `resultType` 無效 | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### 對等實作練習 (Java)

將 URL 模式客戶端移植至 Java SDK 的現代 API
(`io.modelcontextprotocol.modern`)。完整示範答案位於
[Java URL 模式客戶端](solution/java/README.md)。它只是客戶端；會連線
至 Python `url_server.py`.

1. 宣告 `elicitation.url` 於每個請求的客戶端功能中。
2. 當工具傳回 `input_required` URL 模式請求時，輸出
   伺服器名稱、完整 URL 和主機，然後讀取 `open`, `decline`，或
   `cancel`.
3. 只有在 `open`後才開啟 URL，並使用 `java.awt.Desktop.browse` 或透過
   輸出。不要從客戶端向其傳送任何 HTTP 請求。
4. 重試原本的 `tools/call` ，使用新的請求 ID、相同的
   引數、完全相同的 `requestState`，以及 `inputResponses.connect`.
5. 拒絕任何不是 `resultType` 或 `complete` 的 `input_required`.
6. 將其指向 `url_server.py --http` 並檢查輸出的
   `complete:` 及 `error: decline:` 行是否與 Python 客戶端相同。

完整示範答案有 4 個 JUnit 測試，而且 `parity_check.py` 會執行 6 個情境
，逐行比較 Java 和 Python 的逐字記錄。仍有一項差異：
Java SDK 2.2.0 接受沒有 `resultType` 的結果作為 `complete`，即使來自
2026-07-28 伺服器，對等測試也記錄了這一點。開啟真正瀏覽器的情況
<strong>未經驗證</strong>; 自動檢查使用 `--no-browser`.

## 這取代了甚麼

資料收集使用現行的
[MRTR 模式](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
它不會將已棄用的 Sampling 或 Roots payload 轉變成建議使用的 API。
如需模型生成，請使用現有的
[直接供應商客戶端](../03-llm-client/README.md) 或
[直接呼叫模型 (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
如需上下文，請使用 [允許清單中的文件引數](../17-stateless-core/README.md).
請參閱 [第 3.14 課移至](../14-sampling/README.md) 以及
[已棄用的登錄表](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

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
- URL 模式使用已安裝的 `mcp==2.3.0` 類型 `ElicitRequestURLParams` 和
  `InputRequiredResult` (`mcp_types/_types.py`)。客戶端功能來自
  ， `ClientSession` (`mcp/client/session.py`)其會在設定
  時同時宣告表單和 URL `elicitation_callback` 模式。
- 規格： [資料收集](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [多回合往返請求 (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` 規則](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  及 [變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

已記錄的執行結果和限制載於 [遷移報告](../../working/mcp-2026-07-28-migration.md).
返回 [模組學習路徑](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->