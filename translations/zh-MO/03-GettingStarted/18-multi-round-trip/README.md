# 多輪往返使用者輸入

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

請使用者選擇筆記風格，而不要保留原始工具請求
開啟。伺服器會回傳 `input_required`；用戶端取得決定後
以新的請求 ID 重試。此工具只會預覽文字：不會呼叫
模型、儲存檔案或執行任何現實世界操作。

## 學習目標

- 在每個請求的用戶端功能中宣告表單式引導。
- 識別 `input_required`, `inputRequests`，以及受保護的 `requestState`.
- 以原樣回傳狀態，並使用 `inputResponses` 和新的 JSON-RPC ID。
- 處理接受、拒絕、取消、格式錯誤的答案及已過期的狀態。
- 將延續狀態繫結至呼叫方及其引數，但不要聲稱可防止重播
  或將使用者輸入視為授權。
- 拒絕 `resultType` 用戶端無法識別的值，而不要將其視為
  已完成。
- 使用 URL 模式的引導收集密碼：顯示確切目的地、徵求
  同意、絕不預先擷取，並重試原始請求以取得結果。

## 先備條件

完成 [用戶端課程](../02-client/README.md) 及
[無狀態請求](../17-stateless-core/README.md)，然後選擇一種實作：

| 語言 | 執行環境 | 鎖定的 SDK 版本 | 說明 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解決方案](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | 模組化套件 2.4.0；Node 配接器 2.1.2 | [TypeScript 解決方案](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404、 `net10.0` | `ModelContextProtocol` 以及 ASP.NET Core 整合 2.4.1 | [C# 解決方案](solution/dotnet/README.md) |

不需要雲端資源或模型憑證。這些是儲存庫指定的
版本，而非最早支援的版本；請參閱
[最低支援版本表](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java 只有 URL 模式用戶端；請參閱
[相容性練習 (Java)](#parity-exercise-java)。此處未實作 Rust；
不能據此認為 SDK 功能有所限制。

## 執行並觀察交換過程

按照所選語言的 README 操作。用戶端預設會啟動真正的 STDIO 伺服器。
如使用 HTTP，請以 `--http`啟動伺服器，然後將
`--url http://127.0.0.1:8018/mcp` 傳遞給用戶端。

| 階段 | 實際行為 |
| --- | --- |
| 輸入前 | 用戶端呼叫 `preview_note` 並附上 `topic: "MCP"` 及表單式引導功能中繼資料。 |
| 需要輸入 | 伺服器以 `resultType: "input_required"`完成該請求；這是一個 `style` 輸入請求，其方法為 `elicitation/create`，並帶有受保護的延續狀態。 |
| 使用者決定 | 用戶端會詢問 `brief`, `detailed`, `decline`或 `cancel`。無法識別的輸入不代表批准。伺服器不會推送任何用戶端請求。 |
| 重試 | 用戶端以相同引數呼叫相同工具，使用新的 JSON-RPC ID、確切的 `requestState`，以及 `inputResponses.style`。所有必要的中繼資料都會再次傳送。 |
| 完成 | 伺服器驗證狀態及答案，然後回傳 `resultType: "complete"`。接受會 `brief` 產生 `brief note about MCP`；拒絕及/取消會傳回錯誤結果，不會提供筆記。 |

Python 和 TypeScript 會明確展示兩次呼叫。C# 則使用其 SDK 的
引導處理常式及自動重試；線上測試會驗證新的 ID、
未變更的狀態、引數及輸入回應，而非單憑假設。

若在未具備該功能時要求表單輸入，會回傳 `-32021`。Python 和 C#
會在每次工具呼叫時明確檢查。TypeScript 的引導輔助程式會在回傳輸入請求時檢查
，包括答案缺漏後重新提示的情況。
若預覽已完成，則不要求引導。三個
SDK 用戶端在重試時都會繼續宣告表單功能。

### 檢查 `resultType` 再採取行動

《 [基本協定](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
》對結果訂下三項規則：

- 結果 **MUST** 包含 `resultType`。在修訂版本 2026-07-28 中，若伺服器
  省略此欄位，即表示其傳送了無效結果。
- 用戶端無法識別的 `resultType` 值 **MUST** 視為
  無效。支援的集合包括核心值、 `complete` 及
  `input_required`透過
  功能宣告的擴充值。此用戶端沒有宣告任何擴充值。
- 用戶端 **MUST** 將缺少 `resultType` 視為 `complete` 僅適用於
  與較早協定修訂版本伺服器的向後相容性；這些伺服器
  不會傳送此欄位。

在 2026-07-28 的 `resultType` 連線上，Python SDK 會拒絕缺少
的工具結果，但會接受像 `"mystery"`這樣的未知字串。Python
用戶端會以簡單的 `known()` 檢查彌補這個缺口，並引發錯誤
而不是印出結果。 `test_result_type.py` 會以真正的伺服器驗證這兩種情況。
。

## 保護延續狀態

> [!WARNING]
> HTTP 模式使用公開的教學用身分 `Bearer local-alice` 及
> `Bearer local-bob`。這些並非正式環境的身分驗證資料：其他本機使用者也能冒充其中任何一個身分。
> 監聽器會繫結至 loopback、限制 Host，並拒絕瀏覽器 Origin 標頭。
> 請勿將其公開或透過通道轉送。

伺服器會在此本機邊界衍生身分，絕不從 `clientInfo`
或工具引數取得身分。STDIO 使用處理程序邊界，而 `local-process`.
正式環境部署需要經獨立驗證的憑證，以及逐次呼叫的
授權。

| 實作 | 狀態保護 |
| --- | --- |
| Python | `RequestStateSecurity` 使用隨機的程序內金鑰、到期時間、SDK 請求繫結及呼叫方繫結回呼。 |
| TypeScript | `createRequestStateCodec` 使用隨機金鑰及到期時間；簽署的方法/呼叫方繫結，以及在重試時檢查的受保護工具/主題值。權杖已簽署， <strong>但未加密</strong>. |
| C# | 使用 ASP.NET Core 暫時性、限時的資料保護；在重試時檢查受保護的呼叫方、方法、工具及主題。金鑰不會寫入使用者的個人資料夾。 |

狀態會在十分鐘後到期。測試會將 `SAMPLE_STATE_TTL_SECONDS=1` 設為
以便測試到期情況，而不必久候。所有實作都會在重新啟動時遺失金鑰。
真正的多執行個體部署需要安全地共用金鑰，並使用一致的
身分邊界。

讓權杖對用戶端保持不透明，且不要在其中放入機密。完整性及
到期時間並不會令權杖只能使用一次。測試會刻意重播有效的
延續狀態，並收到相同的無害預覽。會修改資料的工具則
需要持久且繫結呼叫方的冪等性機制，或以交易方式消耗隨機數。
輸入驗證及使用者同意並不能取代授權。

## 驗證行為

每種語言都會使用其真正的 SDK 伺服器執行相同的五項測試。測試涵蓋
兩種傳輸方式、實際 SDK 用戶端、已宣告的功能、接受/拒絕/
取消、無效風格、答案缺漏、竄改、呼叫方/主題變更、
到期及安全重播。HTTP 轉送記錄器會檢查 SDK 用戶端的新重試 ID 及確切狀態回傳。
測試只會向測試啟動的用戶端提供確定性答案；一般用戶端會等候使用者選擇。
。

使用 Inspector 2.18.0 的現代模式探索各伺服器並列出 `preview_note`.
已記錄的 Inspector 2.17.0 檢查涵蓋 <strong>工具探索</strong>, ，而非互動式 MRTR
完成流程；完整輸入交換請使用 SDK 用戶端或測試。

HTTP 測試只會在伺服器回應真正的 `server/discover`
請求後才開始。共用的 `readiness.py` 輔助程式會採用退避重試，最長等待 20
秒，然後以最後一次錯誤失敗，因此較慢的電腦不會造成
誤報。伺服器也會先開始監聽，才印出其 URL。

## 在瀏覽器中提問，同時避免憑證外洩

表單就像當面回答接待員的問題：接待員會聽到你的答案並轉達。
URL 模式就像接待員指引你前往銀行的私人隔間。你在
隔間內輸入 PIN，接待員不會聽到。你回來後，
接待員會再次詢問銀行，而銀行會告訴接待員你是否已完成。
。

在本實驗中，接待員是 MCP 用戶端，隔間是伺服器託管的一個小頁面
，位於 `127.0.0.1`；再次詢問則是重試原始工具呼叫。
此 `demo_forecast` 工具在傳回一份虛構的天氣預報前，需要一個虛構的 API 金鑰。
該金鑰絕不會傳到用戶端、其記錄或模型。
此部分僅以 Python 實作。

### 選擇表單模式或 URL 模式

| | 表單模式 (`preview_note`) | URL 模式 (`demo_forecast`) |
| --- | --- | --- |
| 伺服器傳送 | `mode: "form"`, `message`，以及 `requestedSchema` | `mode: "url"`, `message`，以及 `url`；不含欄位 |
| 使用者回答 | 在用戶端自己的介面中 | 在伺服器的頁面上，透過瀏覽器回答 |
| 用戶端傳回 | `accept` ，並附上 `content`, `decline`，或 `cancel` | `accept` (僅表示同意), `decline`，或 `cancel`；不含內容 |
| 誰會看到答案 | 用戶端，然後是伺服器 | 只有伺服器 |
| 適用情況 | 非敏感選擇，例如筆記風格 | 密碼、API 金鑰、存取權杖、付款憑證 |
| 用戶端選擇加入 | `elicitation.form` (空的 `elicitation` 物件亦表示表單模式) | `elicitation.url` |

> [!IMPORTANT]
> 伺服器 **MUST NOT** 使用表單模式索取密碼、API 金鑰、存取
> 權杖或付款憑證，並且 **MUST** 對此類資料使用 URL 模式
> ([Elicitation：使用者互動模型](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> 即使是示範，也絕不可在表單中加入密碼欄位。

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
   `data.requiredCapabilities` ，且不會建立連結。沒有表單後備方式，
   因為機密不能使用表單模式。只要傳入任何
   ，Python SDK 就會同時宣告兩種模式，因此 `elicitation_callback`取消 `url_client.py` 不支援其呈現的表單請求。
   。
2. **以不透明方式關聯.** 連結末端附有隨機的 32 字元 ID。該 ID 不包含
   使用者名稱、城市或金鑰。伺服器會在自己的記憶體中儲存擁有者及到期時間，並將相同的 ID 放入
   ，而 `requestState`會將其封裝，確保 `MCPServer` 用戶端無法讀取或更改。
   。
3. **徵求同意.** 用戶端會顯示提出請求的伺服器、原因、
   完整 URL 及醒目標示的主機，並對 Punycode、文字
   先於 `@`及非 HTTPS 頁面發出警告。只有 `open` 會開啟瀏覽器；任何其他
   答案都會視為取消。用戶端絕不會擷取 URL 或其中繼資料。
4. **透過其他管道完成.** 該頁面只會接受發起請求的同一位使用者提供的金鑰，
   只會接受來自其自身來源的金鑰，而且只接受一次。
5. **重試以取得結果.** `accept` 表示「我已同意」，而非「我已完成」。
   用戶端會重試原始 `tools/call` ，並使用新的 JSON-RPC ID、
   相同的引數、確切的 `requestState`，以及 `inputResponses.connect`.
   伺服器會檢查自己的儲存資料。如果頁面尚未完成，伺服器會
   再次傳回 `input_required` 及相同連結，而用戶端不會
   再次徵求同意
   ([URL 模式請求](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

修訂版本 2026-07-28 移除了 `notifications/elicitation/complete` 及
`elicitationId` 欄位。用戶端會透過重試原始請求得知結果；需要關聯重試的伺服器，則會將自己的識別碼放入
。
`requestState` ([變更記錄項目 11](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
不要等候完成通知。

### 執行 URL 模式實驗

在 `solution/python`中，使用
[Python 解決方案](solution/python/README.md) 中的環境：

```powershell
python -W error url_client.py
```

輸入 `open`。預設瀏覽器會開啟頁面。以 `local-process`,
的身份登入，輸入一個虛構的金鑰，例如 `demo-key-12345` (8 至 64 個字母、數字、連字號或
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

如果未完成就按 Enter，會看到第二條
`input_required` 行以及 `The server says the browser step isn't finished yet.`
再次執行並輸入 `decline` 即可看到明確的非成功結果：

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

使用 `--no-browser` 以列印 URL，而不是開啟瀏覽器。若使用 HTTP，
在一個終端機中執行 `python -W error url_server.py --http` ，並在另一個終端機中執行
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` 。
用戶端會傳送 `Bearer local-alice`，因此請以 `local-alice`.
的身份登入頁面。這些教學用登入是公開的；實際頁面會使用自己的登入方式，例如
OpenID Connect 工作階段。

### 實驗如何符合安全規則

所有規則均來自
[elicitation 頁面](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
，除非另有註明。

| 規則 | 強制程度 | 本實驗中的做法 |
| --- | --- | --- |
| 指出哪個伺服器正在要求資料 | 用戶端 <strong>必須</strong> | 提示會列出伺服器名稱及其傳輸方式。 |
| 提供明確的拒絕及取消選項 | 用戶端 <strong>必須</strong> | `decline` 和 `cancel` 會在提示中顯示； `cancel` 則會在等待期間顯示。 |
| 不要預先擷取 URL 或其 metadata | 用戶端 <strong>不得</strong> | 用戶端從不連線至頁面；測試會計算每次頁面請求。 |
| 未經明確同意，不要開啟 URL | 用戶端 <strong>不得</strong> | 只有 `open` 會啟動瀏覽器。 |
| 在取得同意前顯示完整 URL | 用戶端 <strong>必須</strong> | `Full URL:` 行會顯示 URL，並轉義非 ASCII 字元。 |
| 標示網域；就 Punycode 發出警告 | 用戶端 <strong>應該</strong> | `Destination: >>> host <<<` ，並顯示警告。 |
| 開啟 URL，使用戶端和模型無法看到其內容或輸入資料 | 用戶端 <strong>必須</strong> | 由系統瀏覽器開啟；用戶端從不讀取頁面。 |
| URL 中不得包含終端用戶資料或預先驗證的存取權 | 伺服器 <strong>不得</strong> | 連結只包含隨機 ID；頁面仍要求登入。 |
| 完成步驟的用戶必須是啟動步驟的用戶 | 伺服器 <strong>必須</strong> | 頁面登入的用戶必須與建立連結的呼叫者相符。 |
| 將 elicitation 綁定至用戶端和用戶身份 | 伺服器 <strong>必須</strong> | 連結和密封的 `requestState` 都會綁定至呼叫者。 |
| 憑證不會經由用戶端傳輸；伺服器不會將憑證傳送至用戶端 | <strong>必須</strong> ([OAuth 流程一節](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | 工具結果只會指出金鑰留在伺服器上。 |
| 處理拒絕和取消 | 伺服器 <strong>必須</strong> | 伺服器會捨棄連結並傳回錯誤結果。 |
| 在開發環境以外使用 HTTPS | 伺服器 <strong>應該</strong> | Loopback HTTP 僅供本實驗使用。 |

這些做法是練習用途，並非協定規則：每個連結只能使用一次，而且
會在十分鐘後隨請求狀態一同到期，而頁面會檢查 `Host`
和 `Origin` ，並傳送 `no-store` 以及限制嚴格的 Content Security Policy。
URL 模式會連線至第三方服務；它並非登入 MCP 伺服器。
伺服器 <strong>不得</strong> 依賴 URL 模式來授權用戶使用伺服器本身。

### 驗證 URL 模式

在 `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

預期 `Ran 27 tests` 和 `OK`。測試透過注入的
回呼取得用戶的回應，並使用本機 HTTP 用戶端模擬瀏覽器，因此不會
開啟。

| 已驗證項目 | 中的測試 `test_url_mode.py` ，除非另有註明 |
| --- | --- |
| 本機選擇加入 | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| 確切目的地和同意 | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| 不預先擷取 | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| 不透明的關聯識別 | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| 密鑰不會交由用戶端處理 | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| 重試以取得結果；不會 `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| 表單與 URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| 拒絕會明確地視為非成功結果 | `test_decline_discards_the_link_and_a_replay_starts_over` |
| 由同一用戶啟動及完成 | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| 未知的 `resultType` 無效 | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### 相容性練習 (Java)

將 URL 模式用戶端移植至 Java SDK 的新式 API
(`io.modelcontextprotocol.modern`)。已完成的範例答案位於
[Java URL 模式用戶端](solution/java/README.md)。它只是一個用戶端；它會連線
至 Python `url_server.py`.

1. 在 `elicitation.url` 每個請求的用戶端功能中宣告。
2. 當工具傳回 `input_required` 以及 URL 模式請求時，列印
   伺服器名稱、完整 URL 和主機，然後讀取 `open`, `decline`，或
   `cancel`.
3. 只有在 `open`後才開啟 URL，透過 `java.awt.Desktop.browse` 或以
   列印。不要從用戶端向該 URL 傳送任何 HTTP 請求。
4. 重試原來的 `tools/call` ，使用新的請求 ID、相同的
   引數、完全相同的 `requestState`，以及 `inputResponses.connect`.
5. 拒絕任何 `resultType` 並非 `complete` 或 `input_required`.
6. 將其指向 `url_server.py --http` ，並確認所列印的
   `complete:` 和 `error: decline:` 行與 Python 用戶端相同。

已完成的範例答案包含 4 個 JUnit 測試，而 `parity_check.py` 會執行 6 個情境
，逐行比較 Java 和 Python 的對話記錄。仍有一項不足：
Java SDK 2.2.0 會接受沒有 `resultType` 的結果，並將其視為 `complete`，即使結果來自
2026-07-28 伺服器也是如此；相容性測試會記錄這一點。開啟真實瀏覽器
<strong>尚未驗證</strong>; 自動化檢查會使用 `--no-browser`.

## 本實驗取代的內容

Elicitation 使用目前的
[MRTR 模式](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
它不會將已棄用的 Sampling 或 Roots payload 變成建議使用的 API。
如要生成模型內容，請使用現有的
[直接提供者用戶端](../03-llm-client/README.md) 或
[直接呼叫模型 (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
如需內容，請使用 [允許清單中的文件引數](../17-stateless-core/README.md).
請參閱 [第 3.14 課移至何處](../14-sampling/README.md) 以及
[已棄用的登錄項目](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## 來源溯源

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  和 `src/mcp/server/mcpserver/tools/base.py`;
  [MRTR 指南](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  以及 `packages/server/src/server/requestStateCodec.ts`
  ([來源](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  以及 `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([來源](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- URL 模式使用已安裝的 `mcp==2.3.0` 類型 `ElicitRequestURLParams` 和
  `InputRequiredResult` (`mcp_types/_types.py`)。用戶端功能來自
  ，而 `ClientSession` (`mcp/client/session.py`)會在設定了任何
  時，同時宣告表單和 URL `elicitation_callback` 模式。
- 規格： [elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [多輪往返請求 (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` 規則](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  和 [變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

已記錄的執行結果和限制請參閱 [遷移報告](../../working/mcp-2026-07-28-migration.md).
返回 [模組學習路徑](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->