# URL 模式引導用戶提供資訊的 Java 用戶端

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這是 `url_client.py`，也就是本課程
[URL 模式實作](../../README.md#run-the-url-mode-lab)。它只使用新版
API (`io.modelcontextprotocol.modern`) 的官方
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
，並與 Python `url_server.py`通訊。這項實作沒有 Java 伺服器。

用戶端會顯示伺服器名稱、完整 URL 和目的地主機，接著
在開啟任何內容前先徵求同意。它絕不會向該 URL 本身傳送請求，而且
只能透過重試原始呼叫來得知結果 `tools/call`.

## 先決條件

- Temurin JDK 25 (已使用 25.0.5.1+2 驗證) 以及 Maven 3.9.x。
- 以及 [Python 解決方案](../python/README.md) 環境，該環境會執行
  `url_server.py` 和相容性檢查。

## 建置與測試

在 `solution/java`:

```powershell
mvn -B -ntp verify
```

預期會有 `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` 和
`BUILD SUCCESS`。建置會寫入 `target/url-client.jar`.

## 執行

使用 STDIO 時，用戶端會啟動 `../python/url_server.py` 並搭配 `python` ，其來源為
你的 `PATH`。啟用 Python 環境，接著在 `solution/java`:

```powershell
java -jar target/url-client.jar
```

加入 `--python <path>` 以使用其他直譯器， `--no-browser` 以列印
URL 而不開啟瀏覽器，或 `--city` 以變更城市。

輸入 `open`。系統會開啟你的預設瀏覽器。請以 `local-process`,
登入，並輸入像 `demo-key-12345`這樣虛構的金鑰，然後選取 <strong>連線</strong>. 。返回
終端機並按 Enter。

若要使用 HTTP，請在 `solution/python` 中啟動伺服器，並啟用其環境：

```powershell
python -W error url_server.py --http
```

然後，在另一個終端機的 `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

中，用戶端會傳送 `Bearer local-alice`，因此請以 `local-alice`.
登入頁面。這次執行使用了 `--no-browser`，並在瀏覽器
步驟完成前按了一次 Enter。每次執行的連接埠和連結 ID 都不同：

<!-- markdownlint-disable MD013 -->
```text
input_required: original request has ended
Server "Demo forecast" (http://127.0.0.1:8118/mcp) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Copy the full URL above into your browser.
Finish in the browser, then press Enter to retry (or type cancel):
input_required: original request has ended
The server says the browser step isn't finished yet.
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```
<!-- markdownlint-enable MD013 -->

重新啟動伺服器，再次執行用戶端，並輸入 `decline` ，即可看到明確的
非成功結果：

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## 與 Python 用戶端驗證相容性

啟用 Python 環境後，在 `solution/java`中，並且完成建置後：

```powershell
python -W error parity_check.py
```

預期會有 `Ran 6 tests` 和 `OK`。每個情境都會啟動一個新的 `url_server.py`,
，因為伺服器會記住已連線的金鑰。腳本會輸入使用者的
回答，並扮演瀏覽器：載入頁面，接著提交表單，並附上
頁面本身的 `Origin`。不會開啟真正的瀏覽器。測試證明：

- `test_http_open_connect_and_retry`：遮蔽連接埠和連結 ID 後，
  Java 和 Python 的逐字稿完全相同。兩者都會顯示同意、提前重試、瀏覽器步驟，接著
  重試。 `complete:`.
- `test_http_decline`：逐字稿相同，並以 `error: decline:`.
- `test_http_unrecognized_answer_cancels`結尾：逐字稿相同；若輸入
  無法辨識的回答，則會取消且絕不開啟瀏覽器。
- `test_stdio_open_connect_and_retry`：使用 STDIO 時，逐字稿相同，並包含
  登入。 `local-process` 步驟。
- `test_unknown_result_type_is_invalid_not_complete`：代理會將
  最終 `resultType` 變更為 `mystery`，而 Java 用戶端會失敗，不會
  列印結果。
- `test_known_gap_absent_result_type_is_accepted_as_complete`：代理會移除
  最終的 `resultType`，而 Java 用戶端會將結果視為已完成並接受。
  請參閱 [Java SDK 在此處的功能與限制](#what-the-java-sdk-does-and-doesnt-do-here).

中的 JUnit 測試 `UrlClientTest` 涵蓋 URL 檢查、控制字元與相似字元的跳脫處理、同意確認，以及避免重複開啟連結。
。

## 練習步驟與證據

以下是本課程 Java 相容性練習的六個步驟。

1. **在每個請求中 `elicitation.url` 宣告支援.** 用戶端只註冊
   URL 處理常式 `ToolSpec.urlElicitation`，SDK 會根據已註冊的處理常式，建立每個
   請求的用戶端功能。 `url_server.py`
   若沒有 `elicitation.url` ，則會拒絕請求；這項檢查會在建立 `-32021` 連結
   之前進行，因此第一次呼叫和提前重試都能驗證這點。
2. **顯示伺服器、完整 URL 和主機，然後徵求同意.** 請參閱
   `UrlModeUser.consent`；逐字稿與 Python 用戶端相符。
3. **只有在 `open`.** 之後才開啟 `open` 只有 `java.awt.Desktop.browse` (或
   才會列印 URL，並附上 `--no-browser`)。用戶端沒有任何會將
   請求傳送至該 URL 的程式碼路徑。 `onlyOpenStartsTheBrowser` 負責檢查同意規則。
4. **重試原始呼叫.** 每次 `callOnce()` 都會傳送新的 JSON-RPC 請求
   ，並使用新的 ID。重試會保留相同的引數、完全相同的 `requestState`,
   以及 `inputResponses.connect`。伺服器會接受封裝狀態，並將其
   綁定至呼叫者和引數，然後完成作業。
5. **拒絕未知的 `resultType`.** SDK 會處理這項檢查，如
   `test_unknown_result_type_is_invalid_not_complete` 所示。缺少
   `resultType` 的情況是已知的缺口，下一節會說明。
6. **列印與 Python 用戶端相同的行.** 四項逐字稿測試
   會比對完整輸出，包括 `complete:` 和 `error: decline:` 行。

## Java SDK 在此處的功能與限制

- **有此功能:** `ToolSpec.callOnce()` 會回傳 `CallToolResult` 或
  `InputRequiredResult`，因此用戶端會自行執行各輪流程，並列印每個
  `input_required` 行，與 Python 用戶端相同。 `call()` 會透過已註冊的處理常式替你執行各輪流程；請參閱
  自行執行各輪流程
  [。](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **有此功能:** 每個請求只會宣告具有處理常式的引導模式。此用戶端只宣告 URL 模式。Python 用戶端則同時宣告表單和 URL，因為其 SDK 會為同一個回呼宣告這兩種模式。
  ，
  。
- **沒有此功能:** 拒絕缺少 `resultType`的情況。自 2026-07-28 起，結果
  會包含 `resultType`，而用戶端會將缺少此值視為 `complete` ，但僅適用於
  較早版本的伺服器。Java SDK 2.2.0 會將缺少此值解碼為
  `complete` ，不論伺服器版本為何；解碼後的記錄也不會指出此值是否
  原本就不存在，因此此用戶端無法加入這項檢查。 `url_client.py` 會拒絕這類結果。
- **設計上的差異:** 終端機輸入結束會被視為 `cancel`.
  Python 用戶端會以 `EOFError`.
- **停止。:** 設計上的差異 `java.net.URI`用戶端使用
  剖析 URL，這比 Python 的 `urlsplit`更嚴格。若 URL `URI` 無法剖析，就會取消。
  它會從原始 authority 讀取主機，因此即使主機包含非 ASCII 字元，也會顯示
  Punycode 警告。
- **未驗證:** 使用 `Desktop.browse`開啟真正的瀏覽器。自動化
  檢查使用 `--no-browser`，因此不會啟動瀏覽器。
- **未涵蓋的內容:** Java URL 模式伺服器、表單模式、Tasks 和其他
  擴充功能。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->