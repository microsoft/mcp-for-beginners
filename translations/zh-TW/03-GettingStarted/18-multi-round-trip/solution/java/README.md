# Java 中的 URL 模式徵詢用戶端

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這是 `url_client.py`，也就是本課程中
[URL 模式實驗](../../README.md#run-the-url-mode-lab)。它只使用新版
API (`io.modelcontextprotocol.modern`) （
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
並與 Python `url_server.py`交談。此實驗沒有 Java 伺服器。

用戶端會顯示伺服器名稱、完整 URL 和目的地主機，接著
在開啟任何內容前先徵求同意。它絕不會向該 URL 本身傳送請求，而且
只有在重試原始 `tools/call`.

## 先決條件

- Temurin JDK 25 (已使用 25.0.5.1+2 驗證) 以及 Maven 3.9.x。
- 這個 [Python 解決方案](../python/README.md) 環境，會執行
  `url_server.py` 和相容性檢查。

## 建置與測試

在 `solution/java`:

```powershell
mvn -B -ntp verify
```

預期 `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` 和
`BUILD SUCCESS`。建置會寫入 `target/url-client.jar`.

## 執行

透過 STDIO，用戶端會啟動 `../python/url_server.py` 使用 `python` 從
你的 `PATH`。啟用 Python 環境，然後在 `solution/java`:

```powershell
java -jar target/url-client.jar
```

加入 `--python <path>` 若要使用其他直譯器， `--no-browser` 以列印
而不是開啟瀏覽器，或 `--city` 以變更城市。

輸入 `open`。你的預設瀏覽器會開啟頁面。以 `local-process`,
之類的虛構金鑰登入，並選取 `demo-key-12345`， <strong>連線</strong>. 返回
終端機並按 Enter。

若使用 HTTP，請在 `solution/python` 並啟用其環境的狀態下啟動伺服器：

```powershell
python -W error url_server.py --http
```

然後，在 `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

用戶端會傳送 `Bearer local-alice`，因此請以 `local-alice`.
此次執行使用 `--no-browser`，並在瀏覽器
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

重新啟動伺服器，再次執行用戶端，然後輸入 `decline` 以查看明確的
非成功結果：

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## 確認與 Python 用戶端的相同性

啟用 Python 環境後，在 `solution/java`建置完成後：

```powershell
python -W error parity_check.py
```

預期 `Ran 6 tests` 和 `OK`。每個情境都會啟動新的 `url_server.py`,
，因為伺服器會記住已連線的金鑰。腳本會輸入使用者的
回答並扮演瀏覽器：載入頁面，然後提交表單，並使用頁面自己的
。 `Origin`。不會開啟真正的瀏覽器。測試證明：

- `test_http_open_connect_and_retry`：遮蔽連接埠和連結 ID 後，
  Java 和 Python 的逐字稿完全相同。兩者都會顯示同意、提早
  重試、瀏覽器步驟，接著是 `complete:`.
- `test_http_decline`：逐字稿完全相同，結尾為 `error: decline:`.
- `test_http_unrecognized_answer_cancels`：逐字稿完全相同；一個
  無法辨識的回答會取消操作，而且絕不會開啟瀏覽器。
- `test_stdio_open_connect_and_retry`：透過 STDIO 的逐字稿完全相同，包含
  該 `local-process` 登入。
- `test_unknown_result_type_is_invalid_not_complete`：代理伺服器會將
  最後一個 `resultType` 改為 `mystery`，而 Java 用戶端會失敗，而不是
  列印結果。
- `test_known_gap_absent_result_type_is_accepted_as_complete`：代理伺服器會移除
  最後一個 `resultType`，而 Java 用戶端會將結果視為已完成並接受。
  請參閱 [Java SDK 在此處的功能與限制](#what-the-java-sdk-does-and-doesnt-do-here).

中的 JUnit 測試 `UrlClientTest` 涵蓋 URL 檢查、控制字元
與易混淆字元的跳脫、同意，以及不重複開啟連結。

## 練習步驟與證據

以下是本課程 Java 相同性練習的六個步驟。

1. **宣告 `elicitation.url` 每次請求.** 用戶端只註冊
   一個 URL 處理常式 `ToolSpec.urlElicitation`，而 SDK 會根據已註冊的處理常式建立每個
   請求的用戶端功能。 `url_server.py`
   會拒絕未帶有 `elicitation.url` 的請求，並在 `-32021` 之前
   建立連結，因此第一次呼叫和提早重試都能證明這點。
2. **顯示伺服器、完整 URL 和主機，然後詢問.** 請參閱
   `UrlModeUser.consent`；逐字稿與 Python 用戶端相符。
3. **只有在 `open`.** 之後才開啟。只有 `open` 會呼叫 `java.awt.Desktop.browse` (或
   以 `--no-browser`)列印 URL。用戶端沒有任何會向該 URL 傳送
   請求的程式碼路徑。 `onlyOpenStartsTheBrowser` 會檢查同意規則。
4. **重試原始呼叫.** 每次 `callOnce()` 都會傳送新的 JSON-RPC 請求
   並使用新的 ID。重試會保留相同的引數、完全相同的 `requestState`,
   和 `inputResponses.connect`。伺服器會接受已封存的狀態，並將其
   綁定至呼叫者和引數，然後完成操作。
5. **拒絕未知的 `resultType`.** SDK 會處理這件事，如
   `test_unknown_result_type_is_invalid_not_complete` 所示。缺少的
   `resultType` 是已知缺口，下一節會說明。
6. **輸出與 Python 用戶端相同的行.** 四個逐字稿測試
   會比對完整輸出，包括 `complete:` 和 `error: decline:` 行。

## Java SDK 在此處的功能與限制

- **會:** `ToolSpec.callOnce()` 傳回 `CallToolResult` 或
  `InputRequiredResult`，因此用戶端會自行執行各輪並列印每一個
  `input_required` 行，與 Python 用戶端相同。 `call()` 會透過已註冊的處理常式為你執行各輪；請參閱
  「
  [自行執行各輪](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **不會:** 每個請求只宣告具有
  處理常式的徵詢模式。此用戶端只宣告 URL 模式。Python 用戶端會同時宣告表單
  和 URL，因為其 SDK 會為同一個回呼宣告兩者。
- **不會:** 拒絕缺少 `resultType`。自 2026-07-28 起，結果
  會包含 `resultType`，用戶端會將缺少此值視為 `complete` 僅適用於
  較早版本的伺服器。Java SDK 2.2.0 會將缺少的值解碼為
  `complete` 所有伺服器都如此，而且解碼後的記錄不會指出它
  是缺少的，因此此用戶端無法加入這項檢查。 `url_client.py` 會拒絕它。
- **設計上的差異:** 終端機輸入結束會視為 `cancel`.
  Python 用戶端會以 `EOFError`.
- **設計上的差異:** 用戶端使用 `java.net.URI`剖析 URL，這
  比 Python 的 `urlsplit`更嚴格。若 URL `URI` 無法剖析，就會取消操作。
  它會從原始 authority 讀取主機，因此非 ASCII 主機仍會顯示
  Punycode 警告。
- **未驗證:** 使用 `Desktop.browse`開啟真正的瀏覽器。自動化
  檢查使用 `--no-browser`，所以不會啟動瀏覽器。
- **未涵蓋:** Java URL 模式伺服器、表單模式、Tasks 和其他
  擴充功能。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->