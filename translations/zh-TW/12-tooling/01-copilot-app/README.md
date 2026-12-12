# 在 GitHub Copilot app 中使用 MCP 伺服器

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**上一個:** [模組 12 概覽](../README.md)

**程度:** 中級。 **時間:** 45–90 分鐘，不含安裝時間、
相依套件下載時間及雲端資源佈建時間。

將文件伺服器和本機計算機連線至
[GitHub Copilot app](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
此 app 是 <strong>主機</strong>: 其 MCP 用戶端會連線至每個伺服器，並將選定的
工具提供給代理程式使用。 <strong>工具</strong> 是伺服器提供的操作，例如
將兩個數字相加。單靠提示並不能證明工具有執行；請檢查
工具呼叫及其結果。

練習會使用兩種稱為 <strong>傳輸方式</strong>. HTTP 會連線
至網路端點或 URL。使用 **stdio**, 時，app 會啟動本機伺服器
程序，並透過其標準輸入和輸出交換訊息。

## 學習目標

- 在 app 中尋找及管理 MCP 伺服器。
- 連線至託管的文件伺服器，並檢查其工具結果。
- 使用可執行檔和引數註冊本機 stdio 伺服器。
- 區分傳輸設定、驗證及通訊協定相容性。

## 開始之前

你需要 [GitHub Copilot app](https://docs.github.com/en/copilot/get-started/quickstart-copilot-app),
可使用該 app 的已登入帳戶，以及新增 MCP 伺服器的權限。
Microsoft Learn 練習需要網際網路存取。計算機練習
需要本機工作階段、此存放庫的複本，以及 CPython 3.13.17。
不需要雲端資源或 API 金鑰。

進行本機練習時，請建立虛擬環境並安裝
[計算機範例的相依套件](../../03-GettingStarted/samples/python/README.md).
app 可能不會繼承你在終端機中啟用的環境或工作
目錄，因此請記下其 Python 可執行檔及
`mcp_calculator_server.py`.

步驟依照 [app 自訂指示](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
螢幕擷取畫面顯示的是舊版版面配置。此處尚未測試目前的 app 介面及其
與這些伺服器的連線，因此標籤和提示可能有所不同。
如果受到組織原則限制而無法繼續，請洽詢管理員。

## 步驟 1：尋找 MCP 控制項

1. 在 app 側邊欄中，選取 <strong>自訂</strong>, 然後選取 **MCP**.
2. 瀏覽可用的伺服器，或選擇新增自訂伺服器的選項。
3. 若要管理已安裝的伺服器，請開啟 <strong>已安裝</strong>.

根據官方指示，透過存放庫及 CLI 設定的 MCP 伺服器也可供 app 使用。
變更設定前，請先確認設定的範圍：個人安裝與存放庫定義的伺服器不是
相同的設定。請勿將 VS Code 設定複製到 app，也不要假設每個用戶端
都使用相同的設定結構描述。
」

安裝前請檢查伺服器的發行者、來源、要求的存取權及啟動命令。
本機伺服器會在啟動它的電腦上執行程式碼。
只啟用練習所需的工具，並在允許執行前檢查工具權限。
不要假設新增伺服器會授予不受限制的存取權，
或每個 app 版本都需要重新啟動；請查看其狀態及任何重新載入
指示。

## 步驟 2：連線至 Microsoft Learn

「 [Microsoft Learn MCP 伺服器](https://learn.microsoft.com/en-us/training/support/mcp)
可搜尋官方文件，並擷取文章和程式碼範例。其
已發布的端點使用 Streamable HTTP，且不需要驗證。
Streamable HTTP 可以事件串流的形式傳回回應。伺服器傳送事件
(SSE) 是此類串流使用的格式；舊版 SSE 傳輸則是
另一個選項。

1. 在 <strong>自訂</strong> > **MCP**, 中搜尋 Microsoft Learn。如果清單中有，請選取
   它並檢查安裝提示。如果清單中沒有，請使用以下值新增自訂
   伺服器：

   | 設定 | 值 |
   | --- | --- |
   | 名稱 | `Microsoft Learn` |
   | 傳輸 | HTTP (Streamable HTTP)，而非舊版 SSE 傳輸 |
   | URL | `https://learn.microsoft.com/api/mcp` |
   | 驗證 | 無；請勿新增認證資料 |

2. 確認端點並完成安裝。在 <strong>已安裝</strong>, 中檢查
   連線狀態及任何回報的錯誤。
3. 在可使用此伺服器的聊天中，提交：

   ```text
   Use Microsoft Learn's microsoft_docs_search tool to find the current
   guidance for Azure Blob Storage retries with the .NET SDK.
   Include the documentation links returned by the tool.
   ```

4. 檢查工具呼叫、其引數及傳回的文件
   連結。若模型未提供工具結果，其回答並不能證明
   此連線正常運作。如果無法使用該工具，請檢查伺服器狀態、
   原則限制及錯誤，而不要將回答視為成功。

此端點曾以舊版 `2025-03-26` 修訂版傳回結果。
尚未確認其是否支援 `2026-07-28` ；搜尋成功
並不能證明 app 使用了哪個修訂版。

在瀏覽器中開啟端點並不是 MCP 測試。Learn 文件指出，瀏覽器存取可能會傳回 HTTP 405。
連線失敗也不代表應停用 TLS 驗證，或為此公開端點新增認證資料。
」

## 步驟 3：連線至你自己的 stdio 伺服器

使用 [Python 計算機](../../03-GettingStarted/samples/python/README.md).
它會公開 `add`, `subtract`, `multiply`和 `divide`，而且不需要 API 金鑰
或資料庫。

1. 在終端機中，切換至複本中的 `03-GettingStarted/samples/python` 目錄，
   啟用範例 README 中所述的虛擬環境，然後執行：

   ```powershell
   python -m pip install pytest==9.2.0
   python -m pytest -q test_calculator.py
   ```

   在啟用環境後，macOS 和 Linux 也可使用相同命令。
   預期會看到 `1 passed`。此測試會使用 Python 的 `-u` 選項
   以未緩衝輸出模式啟動計算機。它會透過 stdio 測試計算機，而非測試其
   與 app 的連線。繼續之前，請先解決任何相依套件或測試失敗問題。
2. 在 <strong>自訂</strong> > **MCP**, 中，使用下列設定新增自訂伺服器。
   實際欄位名稱會因 app 版本而異；下方舊版螢幕擷取畫面將 stdio 傳輸
   稱為 <strong>本機</strong>.

   | 設定 | 值 |
   | --- | --- |
   | 名稱 | `Calculator` |
   | 傳輸 | stdio (本機)，而非 HTTP 或舊版 SSE |
   | 命令 | 虛擬環境中 Python 可執行檔的絕對路徑 |
   | 引數 | `-u`，接著是 `mcp_calculator_server.py`的絕對路徑，分成兩個引數 |
   | 環境變數 | 此範例不需要 |

   例如，在 Windows 上，命令可能是
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\.venv\Scripts\python.exe`
   而指令碼引數可能是
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\mcp_calculator_server.py`.
   請替換為你實際使用的路徑。如果路徑包含空格，請將
   可執行檔與其引數分開。在指令碼路徑前輸入 `-u` ，
   並依照表單的引數輸入規則，將指令碼路徑保留為一個引數。
   這項設定會將 app 的伺服器程序與測試分開設定。

   ![舊版自訂伺服器表單的螢幕擷取畫面，顯示本機傳輸、命令、引數及環境變數。](../../../../translated_images/zh-TW/config-stdio.7f605ca4d41a23a1.webp)

   螢幕擷取畫面中的檔案系統伺服器預留位置並非此
   計算機練習所需的值。主機會啟動 stdio 程序；請勿啟動
   個別的 HTTP 接聽程式，也不要輸入 URL。在 Windows 以外的系統上，請選取該作業系統的
   虛擬環境 Python 可執行檔。

3. 儲存設定，並檢查伺服器狀態及公開的工具。
4. 在可使用此伺服器的聊天中，提交：

   ```text
   Use the Calculator server's add tool with a=5 and b=3.
   Show the tool result, not a mental calculation.
   ```

5. 確認 `add` 呼叫確實使用這些引數執行，並
   傳回 `8`。你也可以使用 `divide`重複測試，並使用 `a=10` 和 `b=0`，以
   檢查工具錯誤，而不要將其解讀為有效結果。

對 stdio 而言，stdout 承載 MCP 訊息。伺服器診斷資訊則應輸出至 stderr。
在終端機中等待 MCP 輸入的程序，並不能證明它失敗或成功；請使用 MCP 用戶端檢查探索、列出及呼叫功能。
」

此處尚未測試 app 與計算機的連線及其錯誤呈現方式。
獨立測試不能證明你安裝的 app 會使用哪個
修訂版。

## 步驟 4：設定驗證和環境變數

對於需要驗證的 HTTP 伺服器，請遵循其提供者的
指示。如果提供者要求 OAuth，請優先使用主機支援的 OAuth 登入流程。OAuth
是一種用來授予服務有限存取權的通訊協定。OAuth
用戶端 ID 用來識別用戶端；它不是存取
權杖，單獨輸入也無法完成授權。

如果提供者明確要求 API 金鑰標頭，請只在指定的伺服器
設定中輸入，並確認主機如何儲存金鑰。請勿將
權杖貼入提示、螢幕擷取畫面、原始碼或共用設定。遠端端點請使用
HTTPS；在執行用戶端的電腦上，任何開發用 HTTP 接聽程式都應繫結至
回送位址。

![舊版 HTTP 伺服器表單的螢幕擷取畫面，顯示 URL、標頭及選填的 OAuth 用戶端 ID 欄位。](../../../../translated_images/zh-TW/config-http.b30537274d2c549a.webp)

此舊版表單示範的是依傳輸方式而異的欄位，並未確認
支援每個提供者的 OAuth 流程。此處尚未測試認證資料儲存、OAuth 註冊、
權杖更新及已驗證連線。

對 stdio 而言，請將所需環境變數提供給子程序，
而不要將機密放在命令引數中。請勿假設互動式 Shell 中的任意變數
都會被繼承。計算機不需要任何機密。
即使不需要認證資料，也請檢查伺服器權限。

## 分開檢查通訊協定相容性

「 [MCP 2026-07-28 規格](https://modelcontextprotocol.io/specification/2026-07-28/)
是基準，不代表所有主機和外部服務都相容。

- [版本管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning):
  每個現代請求都會包含通訊協定中繼資料；沒有 `initialize`
  交握。伺服器會實作 `server/discover`，用戶端可用來
  了解支援的版本和功能。
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http):
  請求會使用 POST、版本和方法標頭，以及相符的請求中繼資料。
  `tools/call` 也需要 `Mcp-Name`。通訊協定工作階段和舊版 GET SSE
  串流已移除。請求的回應仍可能是 SSE 串流。
- [stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio):
  本機子程序會透過 stdin 和 stdout 通訊。選擇 stdio
  本身並不會選擇現代通訊協定。

舊版 **SSE** 傳輸選項，與 Streamable HTTP
請求的 SSE 回應並不相同。只有在刻意連線至相容用戶端可使用的舊版
服務時才使用。請將任何舊版連線記錄為舊版，
不要將其視為現代相容性的證據。

計算機的獨立測試會檢查現代探索和呼叫；它不能
證明 app 選用了哪個修訂版。連線至自己的服務時，請記錄主機
組建版本、伺服器版本、傳輸方式、觀察到的通訊協定修訂版、工具引數，
以及結果或錯誤。SDK 版本和綠色的連線指示燈都不是線路上的
證據。

## 疑難排解

| 症狀 | 檢查項目 |
| --- | --- |
| 找不到 Microsoft Learn | 使用上述 URL 將其新增為自訂 HTTP 伺服器；檢查組織原則和網路存取。 |
| 計算機無法啟動 | 檢查 Python 和指令碼的絕對路徑、選取的 stdio 傳輸方式，以及該 Python 環境是否已安裝相依套件。再次執行 pytest 命令。 |
| 計算機測試在執行 `server/discover` | 時逾時。檢查 Python 和 SDK 版本，然後重複測試。測試會使用 `-u`啟動伺服器；如果仍然失敗，請記錄錯誤，不要假設連線正常。 |
| app 與計算機的連線逾時 | 請檢查 `-u` 是否位於 app 伺服器引數中的指令碼路徑之前。如果連線仍然失敗，請檢查伺服器狀態和錯誤。 |
| 聊天中無法使用該工具 | 請檢查 <strong>已安裝</strong>, 中的伺服器狀態和已啟用工具，然後檢查是否有權限提示或錯誤。確認聊天使用的是可使用該伺服器的環境。 |
| 回應中沒有工具呼叫 | 明確要求使用指定工具，並檢查呼叫。請勿將未經工具輔助的回答視為連線成功。 |
| 除以零會傳回錯誤 | 這是預期結果：範例會拒絕除數為零的運算。請改用非零除數以取得成功結果。 |

請勿停用 TLS 驗證或分享認證資料來規避錯誤。

## 摘要

你已學會如何設定託管的 HTTP 伺服器和本機 stdio 伺服器，
並區分真正的工具呼叫與未經驗證的回答。連線至自己的服務時，請將
驗證、工具權限及通訊協定相容性分開檢查。
」

最後，請說明為什麼成功的 `add` 結果不能證明 app
使用了 `2026-07-28`：相容的舊版連線也可能產生相同結果。
完成後，請在 <strong>自訂</strong> >
<strong>已安裝</strong> 中停用或移除計算機伺服器，若不再需要的話。

返回 [模組概覽](../README.md#finish-the-journey) 以選擇
下一個專案，或分享你的學習心得。

## 其他資源

- [自訂 GitHub Copilot app](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app)
- [app 存放庫設定參考](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/repository-configuration)
  使用 `.github/github-app.yml` 作為 app 存放庫設定；不要假設它是
  MCP 伺服器設定結構描述。
- [Microsoft Learn MCP 伺服器](https://learn.microsoft.com/en-us/training/support/mcp)
- [MCP 社群交流管道](https://modelcontextprotocol.io/community/communication)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->