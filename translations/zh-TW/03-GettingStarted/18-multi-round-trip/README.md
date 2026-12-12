# 多輪往返使用者輸入

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

請使用者選擇筆記樣式，但不要保留原始工具請求
開啟。伺服器會回傳 `input_required`；用戶端取得決定後，
以新的請求 ID 重試。此工具只會預覽文字：不會呼叫
模型、儲存檔案或執行實際操作。

## 學習目標

- 在每個請求的用戶端功能中宣告表單引導功能。
- 辨識 `input_required`, `inputRequests`以及受保護的 `requestState`.
- 原樣回傳狀態，並使用 `inputResponses` 新的 JSON-RPC ID。
- 處理接受、拒絕、取消、格式錯誤的答案及過期狀態。
- 將延續狀態綁定至呼叫者和引數，但不要聲稱可防止重播
  或將使用者輸入視為授權。
- 拒絕 `resultType` 用戶端無法辨識的項目，而不是將其視為
  已完成。
- 使用 URL 模式引導收集祕密：顯示確切目的地、徵求同意、絕不預先擷取，並重試原始請求以取得結果。
  徵求同意，絕不預先擷取，並重試原始請求以取得結果。

## 先備條件

完成 [用戶端課程](../02-client/README.md) 以及
[無狀態請求](../17-stateless-core/README.md)。選擇一種實作方式：

| 語言 | 執行環境 | 鎖定版本的 SDK | 說明 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解決方案](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | 模組化套件 2.4.0；Node 配接器 2.1.2 | [TypeScript 解決方案](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404、 `net10.0` | `ModelContextProtocol` 以及 ASP.NET Core 整合 2.4.1 | [C# 解決方案](solution/dotnet/README.md) |

不需要雲端資源或模型憑證。這些是儲存庫
指定的版本，而非最早支援的版本；請參閱
[最低支援版本表](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java 僅有 URL 模式用戶端；請參閱
[相容性練習 (Java)](#parity-exercise-java)。此處未實作 Rust；
這並不表示 SDK 有功能限制。

## 執行並觀察交換過程

依照各語言的 README 操作。用戶端預設會啟動真正的 STDIO 伺服器。
若使用 HTTP，請以 `--http`啟動伺服器，然後將
`--url http://127.0.0.1:8018/mcp` 傳給用戶端。

| 階段 | 實際行為 |
| --- | --- |
| 輸入前 | 用戶端呼叫 `preview_note` 並附上 `topic: "MCP"` 以及表單引導功能中繼資料。 |
| 需要輸入 | 伺服器以 `resultType: "input_required"`完成該請求，回傳一個 `style` 方法為 `elicitation/create`的輸入請求，以及受保護的延續狀態。 |
| 使用者決定 | 用戶端會詢問使用者要 `brief`, `detailed`, `decline`、還是 `cancel`。無法辨識的輸入不代表同意。伺服器不會推送用戶端請求。 |
| 重試 | 用戶端以相同工具和相同引數呼叫，但使用新的 JSON-RPC ID、完全相同的 `requestState`以及 `inputResponses.style`。所有必要的中繼資料都會再次傳送。 |
| 完成 | 伺服器驗證狀態和答案後，回傳 `resultType: "complete"`。接受 `brief` 會產生 `brief note about MCP`；拒絕/或取消則會回傳不含筆記的錯誤結果。 |

Python 和 TypeScript 會明確展示這兩次呼叫。C# 則使用其 SDK 的
引導處理常式與自動重試；線路測試會驗證新 ID、
未變更的狀態、引數及輸入回應，而非自行假設。

未提供該功能時要求表單輸入會回傳 `-32021`。Python 和 C#
會在每次工具呼叫時明確檢查。TypeScript 的引導輔助函式會在回傳輸入請求時檢查
，包括因缺少答案而重新提示的情況。
若已回傳完成的預覽，則不要求引導。三種
SDK 用戶端在重試時都會繼續宣告表單功能。

### 在採取行動前，先檢查 `resultType` 。

《 [基本通訊協定](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
》為結果訂定三項規則：

- 結果 <strong>必須</strong> 包含 `resultType`。在修訂版 2026-07-28 中，伺服器若
  未包含此欄位，即送出了無效結果。
- 用戶端無法辨識的 `resultType` 值 <strong>必須</strong> 視為
  無效。支援的集合包含核心值、 `complete` 和
  `input_required`，以及透過
  功能所宣告的擴充值。此用戶端未宣告任何擴充值。
- 用戶端 <strong>必須</strong> 將缺少 `resultType` 視為 `complete` 僅適用於
  與較早通訊協定修訂版伺服器的向下相容性，因為這些伺服器
  不會傳送此欄位。

在 2026-07-28 的 `resultType` 連線中，Python SDK 會拒絕缺少
的工具結果，但會接受像 `"mystery"`這樣的未知字串。Python
用戶端以簡單的 `known()` 檢查補足此缺口，並在檢查失敗時引發錯誤
，而不是印出結果。 `test_result_type.py` 會針對真正的伺服器驗證這兩種情況。
會針對真正的伺服器驗證這兩種情況。

## 保護延續狀態

> [!WARNING]
> HTTP 模式使用公開的教學用身分 `Bearer local-alice` 和
> `Bearer local-bob`。它們不是正式環境的驗證機制：其他本機使用者
> 都能冒用任一身分。接聽程式會綁定迴路位址、限制 Host，
> 並拒絕瀏覽器 Origin 標頭。請勿對外公開或建立通道轉送。

伺服器會在此本機邊界推導身分，絕不從 `clientInfo`
或工具引數取得。STDIO 使用程序邊界， `local-process`.
正式環境部署需要經獨立驗證的憑證，以及每次呼叫的
授權。

| 實作方式 | 狀態保護 |
| --- | --- |
| Python | `RequestStateSecurity` 使用隨機的程序本機金鑰、到期時間、SDK 請求綁定及呼叫者綁定回呼。 |
| TypeScript | `createRequestStateCodec` 使用隨機金鑰和到期時間；簽章會將方法/呼叫者綁定與受保護的工具/主題值一併納入，並於重試時檢查。權杖已簽章， <strong>但未加密</strong>. |
| C# | ASP.NET Core 暫時性、具時效限制的資料保護；重試時檢查受保護的呼叫者、方法、工具和主題。金鑰不會寫入使用者設定檔。 |

狀態會在十分鐘後到期。測試會將 `SAMPLE_STATE_TTL_SECONDS=1` 設為
以便不用久等即可測試到期情況。所有實作在重新啟動後都會失去金鑰。
真正的多執行個體部署需要安全地共用金鑰，並維持一致的
身分邊界。

讓權杖對用戶端保持不透明，且不要在其中放入祕密。完整性保護和
到期時間不會讓權杖只能使用一次。測試刻意重播有效的
延續狀態，並再次收到相同的無害預覽。若工具會修改資料，則
需要持久且綁定呼叫者的冪等機制，或以交易方式消耗 nonce。
輸入驗證和使用者同意不能取代授權。

## 驗證行為

每種語言都會使用其真正的 SDK 伺服器執行相同的五項測試。測試涵蓋
兩種傳輸方式、實際的 SDK 用戶端、宣告的功能、接受/拒絕/
取消、無效樣式、缺少答案、竄改、呼叫者/主題變更、
到期及安全重播。轉送 HTTP 記錄器會檢查 SDK 用戶端重試時使用的
新 ID 和完全相同的狀態回傳。測試只會向測試啟動的用戶端提供確定性答案；
一般用戶端則會等待使用者選擇。

使用 Inspector 2.18.0 的現代模式探索各伺服器並列出 `preview_note`.
記錄中的 Inspector 2.17.0 檢查涵蓋了 **工具探索，**, 而非互動式 MRTR
完成情況；完整輸入交換請使用 SDK 用戶端或測試。

HTTP 測試只會在伺服器回應真正的 `server/discover`
請求後才開始。共用的 `readiness.py` 輔助程式會使用退避策略重試，最多等待 20
秒，之後會以最後一個錯誤失敗，因此機器速度較慢時不會造成
誤判失敗。伺服器也會先開始接聽，再列印其 URL。

## 在瀏覽器中詢問，且不暴露憑證

表單就像是對接待員直接回答問題：接待員
聽到你的答案後再轉達。URL 模式則像是接待員帶你
到銀行專用的隱密隔間。你在隔間裡輸入 PIN 碼，
接待員完全聽不到。你回來後，
接待員會再次詢問銀行，銀行再告訴接待員你是否完成。

在這個實驗中，接待員是 MCP 用戶端，隔間是伺服器在
上代管的小型頁面， `127.0.0.1`而再次詢問則是重試原始工具
呼叫。這個 `demo_forecast` 工具需要一組虛構的 API 金鑰，才會回傳
虛構的預報。金鑰不會傳給用戶端、寫入用戶端記錄或交給模型。
本部分僅以 Python 實作。

### 選擇表單模式或 URL 模式

| | 表單模式 (`preview_note`) | URL 模式 (`demo_forecast`) |
| --- | --- | --- |
| 伺服器傳送 | `mode: "form"`, `message`以及 `requestedSchema` | `mode: "url"`, `message`以及 `url`；不含欄位 |
| 使用者回答的位置 | 用戶端自己的介面 | 伺服器頁面上的瀏覽器 |
| 用戶端回傳 | `accept` 並附上 `content`, `decline`、或 `cancel` | `accept` (僅表示同意), `decline`、或 `cancel`；不含內容 |
| 誰會看到答案 | 用戶端，然後是伺服器 | 只有伺服器 |
| 適用情境 | 非敏感選擇，例如筆記樣式 | 密碼、API 金鑰、存取權杖、付款憑證 |
| 用戶端選擇加入 | `elicitation.form` (空的 `elicitation` 物件也表示使用表單模式) | `elicitation.url` |

> [!IMPORTANT]
> 伺服器 <strong>不得</strong> 使用表單模式索取密碼、API 金鑰、存取
> 權杖或付款憑證，而且 <strong>必須</strong> 對這些項目使用 URL 模式
> ([Elicitation：使用者互動模型](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> 即使是示範，也絕不可在表單中加入密碼欄位。

### 依序查看交換過程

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

1. **選擇加入.** 用戶端會在
   `{"elicitation": {"form": {}, "url": {}}}` 每個請求的
   `_meta["io.modelcontextprotocol/clientCapabilities"]`中宣告支援。伺服器 <strong>不得</strong>
   傳送用戶端不支援的模式
   ([功能](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   如果沒有 `url`，伺服器會回傳錯誤 `-32021` 並附上
   `data.requiredCapabilities` ，且不會建立連結。沒有表單模式的替代方案，
   因為祕密不能使用表單模式。只要傳入任何
   ，Python SDK 就會宣告支援兩種模式， `elicitation_callback`因此 `url_client.py` 會取消
   無法呈現的表單請求。
2. **以不透明方式關聯.** 連結結尾是隨機的 32 字元 ID。它不包含
   使用者名稱、城市或金鑰。伺服器會在自己的記憶體中保存擁有者和到期時間，並將相同的 ID 放入
   ，而 `requestState`會將它密封，讓 `MCPServer` 用戶端無法讀取或變更。
   徵求同意
3. **用戶端會顯示提出請求的伺服器、原因、.** 完整 URL、醒目標示的主機，以及對 Punycode、文字
   和非 HTTPS 頁面的警告。只有
   才會開啟瀏覽器；其他任何 `@`回應都是取消。用戶端絕不會擷取 URL 或其中繼資料。 `open` 在其他管道完成操作
   頁面只接受發起請求的同一人提供金鑰，而且只接受來自頁面本身來源的金鑰，並且只能接受一次。
4. **重試以取得結果.** 表示「我已同意」，而不是「我已完成」。
   用戶端會以新的 JSON-RPC ID 重試原始
5. **，並使用.** `accept` 相同的引數、完全相同的
   以及 `tools/call` 。伺服器會檢查自己的儲存資料。如果頁面尚未完成操作，伺服器
   會再回傳一個 `requestState`，並附上相同連結；用戶端不會再次 `inputResponses.connect`.
   徵求同意
   URL 模式請求 `input_required` 修訂版 2026-07-28 移除了
   欄位。用戶端會透過重試原始
   ([請求得知結果；需要關聯重試的伺服器會在自己的識別碼中放入](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

變更記錄項目 11 `notifications/elicitation/complete` 不要等待完成通知。
`elicitationId` 請求得知結果；需要關聯重試的伺服器會在自己的識別碼中放入
自己的識別碼，
`requestState` ([變更記錄項目 11](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
不要等待完成通知。

### 執行 URL 模式實驗

在 `solution/python`中，並使用來自
[Python 解決方案](solution/python/README.md) 的環境：

```powershell
python -W error url_client.py
```

輸入 `open`。預設瀏覽器會開啟頁面。以 `local-process`,
的身分登入，輸入自訂金鑰，例如 `demo-key-12345` (8 到 64 個字母、數字、連字號或
底線)，然後選取 <strong>連線</strong>. 返回終端機並按 Enter。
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

如果在完成前按下 Enter，會看到第二個
`input_required` 行和 `The server says the browser step isn't finished yet.`
再次執行並輸入 `decline` 即可看到明確的非成功結果：

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

使用 `--no-browser` 來列印 URL，而不是開啟瀏覽器。若使用 HTTP，
在一個終端機中執行 `python -W error url_server.py --http` 並在另一個終端機中執行
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` 。
用戶端會傳送 `Bearer local-alice`，因此請以 `local-alice`.
這些教學用登入是公開的；真實頁面會使用自己的登入方式，例如
OpenID Connect 工作階段。

### 實驗如何符合安全規則

所有規則皆來自
[elicitation 頁面](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
，除非另有註明。

| 規則 | 強度 | 在此實驗中的做法 |
| --- | --- | --- |
| 指出是哪個伺服器正在要求資訊 | 用戶端 **MUST** | 提示會列出伺服器名稱和傳輸方式。 |
| 提供明確的拒絕和取消選項 | 用戶端 **MUST** | `decline` 和 `cancel` 都會顯示在提示中； `cancel` 並在等待時顯示。 |
| 不要預先擷取 URL 或其中繼資料 | 用戶端 **MUST NOT** | 用戶端絕不會連線至頁面；測試會計算每次頁面請求。 |
| 未經明確同意，不要開啟 URL | 用戶端 **MUST NOT** | 只有 `open` 才會啟動瀏覽器。 |
| 在取得同意前顯示完整 URL | 用戶端 **MUST** | `Full URL:` 行會顯示完整 URL，並將非 ASCII 字元逸出。 |
| 醒目標示網域；對 Punycode 發出警告 | 用戶端 **SHOULD** | `Destination: >>> host <<<` 和警告。 |
| 開啟 URL，使其內容或輸入不會被用戶端和模型看見 | 用戶端 **MUST** | 由系統瀏覽器開啟；用戶端絕不會讀取頁面。 |
| URL 中不得包含終端使用者資料或預先驗證的存取權 | 伺服器 **MUST NOT** | 連結只包含隨機 ID；頁面仍然要求登入。 |
| 完成步驟的使用者必須是啟動步驟的使用者 | 伺服器 **MUST** | 頁面的登入身分必須與建立連結的呼叫者相符。 |
| 將 elicitation 綁定至用戶端和使用者身分 | 伺服器 **MUST** | 連結和密封的 `requestState` 都會綁定至呼叫者。 |
| 憑證不會經過用戶端傳輸；伺服器不會將憑證傳送給用戶端 | **MUST** ([OAuth 流程一節](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | 工具結果只會指出金鑰仍留在伺服器上。 |
| 處理拒絕和取消 | 伺服器 **MUST** | 伺服器會丟棄連結並傳回錯誤結果。 |
| 在開發環境以外使用 HTTPS | 伺服器 **SHOULD** | Loopback HTTP 僅供此實驗使用。 |

這些選擇是練習內容，不是通訊協定規則：每個連結只能使用一次，並且
在十分鐘後與請求狀態一同到期，而頁面會檢查 `Host`
和 `Origin` 並傳送 `no-store` 以及限制性內容安全性政策。
URL 模式會連線至第三方服務；這並非登入 MCP 伺服器。
伺服器 **MUST NOT** 依賴 URL 模式來授權使用者存取自身。

### 驗證 URL 模式

在 `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

預期會看到 `Ran 27 tests` 和 `OK`。測試會透過注入的回呼代表使用者作答，並以本機 HTTP 用戶端模擬瀏覽器，因此不會有真正的瀏覽器
開啟。
已證明的項目

| 測試涵蓋於 | 中的測試 `test_url_mode.py` ，除非另有註明 |
| --- | --- |
| 本機選擇加入 | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| 目的地與同意內容完全相符 | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| 不預先擷取 | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| 不透明的關聯識別 | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| 密鑰不會傳至用戶端 | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| 重試以取得結果；不會 `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| 表單與 URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| 拒絕會明確回報為非成功 | `test_decline_discards_the_link_and_a_replay_starts_over` |
| 由同一位使用者啟動並完成 | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| 未知的 `resultType` 無效 | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### 對等實作練習 (Java)

將 URL 模式用戶端移植至 Java SDK 的現代 API
(`io.modelcontextprotocol.modern`)。完整範例答案位於
[Java URL 模式用戶端](solution/java/README.md)。它只有用戶端功能；會與 Python
通訊 `url_server.py`.

1. 在每個請求的用戶端能力中 `elicitation.url` 宣告。
2. 當工具傳回 `input_required` 搭配 URL 模式請求時，請列印
   伺服器名稱、完整 URL 和主機，接著讀取 `open`, `decline`，或
   `cancel`.
3. 僅在 `open`之後，並透過 `java.awt.Desktop.browse` 或藉由
   列印它。不要從用戶端向其發出任何 HTTP 請求。
4. 重試原本的 `tools/call` 並使用新的請求 ID、相同的
   引數、完全相同的 `requestState`，以及 `inputResponses.connect`.
5. 拒絕任何 `resultType` 不是 `complete` 或 `input_required`.
6. 將其指向 `url_server.py --http` 並確認它列印出與 Python 用戶端相同的
   `complete:` 和 `error: decline:` 行。

完整範例答案包含 4 個 JUnit 測試，而 `parity_check.py` 會執行 6 個情境
逐行比較 Java 和 Python 的逐字稿。目前仍有一項差異：
Java SDK 2.2.0 接受不含 `resultType` 的結果，並視為 `complete`，即使結果來自
2026-07-28 伺服器也是如此；對等性測試記錄了這個情況。開啟真正的瀏覽器仍
<strong>未經驗證</strong>; 自動化檢查使用 `--no-browser`.

## 此內容取代了什麼

Elicitation 使用目前的
[MRTR 模式](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
它不會將已棄用的 Sampling 或 Roots 承載資料轉變為建議使用的 API。
若要產生模型內容，請使用現有的
[直接供應商用戶端](../03-llm-client/README.md) 或
[直接呼叫模型 (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
若要取得內容，請使用 [允許清單中的文件引數](../17-stateless-core/README.md).
請參閱 [課程 3.14 移至何處](../14-sampling/README.md) 以及
[已棄用的登錄表](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## 來源出處

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  以及 `src/mcp/server/mcpserver/tools/base.py`;
  [MRTR 指南](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  以及 `packages/server/src/server/requestStateCodec.ts`
  ([來源](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  以及 `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([來源](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- URL 模式使用已安裝的 `mcp==2.3.0` 類型 `ElicitRequestURLParams` 和
  `InputRequiredResult` (`mcp_types/_types.py`)。用戶端能力來自
  ， `ClientSession` (`mcp/client/session.py`)會一併宣告表單和 URL
  模式，只要設定了 `elicitation_callback` 即可。
- 規格： [elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [多輪往返請求 (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` 規則](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  和 [變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

記錄的執行結果和限制請見 [移轉報告](../../working/mcp-2026-07-28-migration.md).
返回 [模組學習路徑](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->