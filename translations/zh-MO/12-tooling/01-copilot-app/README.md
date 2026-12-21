# 在 GitHub Copilot 應用程式中使用 MCP 伺服器

本課程適用於 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**上一頁:** [第 12 個模組概覽](../README.md)

**程度:** 中級。 **時間:** 45–90 分鐘，不包括安裝、
相依項目下載及雲端資源佈建。

將文件伺服器和本機計算機連接至
[GitHub Copilot 應用程式](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
應用程式是 <strong>主機</strong>: 其 MCP 用戶端會連接至各個伺服器，並向代理程式提供選定的
工具。 <strong>工具</strong> 是伺服器提供的一項操作，例如
將兩個數字相加。單靠提示詞並不能證明工具已執行；請檢查
工具呼叫及其結果。

練習會使用兩種通訊方式，稱為 <strong>傳輸方式</strong>. HTTP 會連接至
網絡端點或 URL。使用 **stdio 時，**, 應用程式會啟動本機伺服器
程序，並透過其標準輸入和輸出交換訊息。

## 學習目標

- 在應用程式中尋找及管理 MCP 伺服器。
- 連接託管文件伺服器並檢查其工具結果。
- 使用可執行檔和引數註冊本機 stdio 伺服器。
- 區分傳輸設定、驗證及通訊協定相容性。

## 開始之前

你需要 [GitHub Copilot 應用程式](https://docs.github.com/en/copilot/get-started/quickstart-copilot-app),
具備使用權限的已登入帳戶，以及新增 MCP 伺服器的權限。
Microsoft Learn 練習需要網絡連線。計算機練習
需要本機工作階段、本儲存庫的複本，以及 CPython 3.13.17。
不需要雲端資源或 API 金鑰。

進行本機練習時，請建立虛擬環境並安裝
[計算機範例的相依項目](../../03-GettingStarted/samples/python/README.md).
應用程式可能不會沿用你在終端機中啟用的環境或工作
目錄，因此請記下其 Python 可執行檔和
`mcp_calculator_server.py`.

的絕對路徑。步驟依照 [應用程式自訂指示](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
畫面截圖顯示的是較舊的版面配置。此處未測試目前應用程式介面與這些伺服器的連線，
因此標籤和提示可能有所不同。
如果受到組織政策限制，請向管理員尋求協助。

## 步驟 1：尋找 MCP 控制項

1. 在應用程式側邊欄中，選取 <strong>自訂</strong>, 然後選取 **MCP**.
2. 瀏覽可用的伺服器，或選擇新增自訂伺服器。
3. 如要管理已安裝的伺服器，請開啟 <strong>已安裝</strong>.

根據官方指示，透過儲存庫及 CLI 設定的 MCP 伺服器也可供應用程式使用。
變更設定前，請先確認其範圍：個人安裝的伺服器與儲存庫定義的伺服器並非
同一項設定。不要將 VS Code 設定複製到應用程式，也不要假設每個用戶端
都使用相同的設定結構描述。
使用相同的設定結構描述。

安裝前，請檢查伺服器發佈者、來源、要求的存取權限及啟動命令。
本機伺服器會在啟動它的電腦上執行程式碼。
只啟用練習所需的工具，並在允許執行前檢查工具權限。
不要假設新增伺服器便會授予不受限制的存取權，
或每個應用程式版本都需要重新啟動；請檢查其狀態及任何重新載入
指示。

## 步驟 2：連接 Microsoft Learn

此 [Microsoft Learn MCP Server](https://learn.microsoft.com/en-us/training/support/mcp)
可搜尋官方文件並擷取文章及程式碼範例。其
已發佈的端點使用 Streamable HTTP，且不需要驗證。
Streamable HTTP 可以事件串流的形式傳回回應。Server-sent events
(（) SSE）是這類串流所使用的格式；較舊的 SSE 傳輸方式則是
另一個選項。

1. 在 <strong>自訂</strong> > **MCP**, 中搜尋 Microsoft Learn。如果清單中有列出，請選取
   它並檢查安裝提示。如果沒有列出，請使用以下值新增
   自訂伺服器：

   | 設定 | 值 |
   | --- | --- |
   | 名稱 | `Microsoft Learn` |
   | 傳輸方式 | HTTP (Streamable HTTP)，而非舊版 SSE 傳輸方式 |
   | URL | `https://learn.microsoft.com/api/mcp` |
   | 驗證 | 無；不要新增認證資料 |

2. 確認端點並完成安裝。在 <strong>已安裝</strong>, 中檢查
   連線狀態及任何回報的錯誤。
3. 在可使用該伺服器的聊天中，輸入：

   ```text
   Use Microsoft Learn's microsoft_docs_search tool to find the current
   guidance for Azure Blob Storage retries with the .NET SDK.
   Include the documentation links returned by the tool.
   ```

4. 檢查工具呼叫、其引數及傳回的文件
   連結。模型在沒有工具結果的情況下給出的答案，並不能證明
   此連線正常運作。如果無法使用該工具，請檢查伺服器狀態、
   政策限制及錯誤，不要把答案當作成功連線。

該端點曾使用舊版 `2025-03-26` 修訂版傳回結果。
是否支援 `2026-07-28` 尚未確定；搜尋成功
並不能確認應用程式使用了哪個修訂版。

在瀏覽器中開啟端點並不是 MCP 測試。Learn 文件指出，瀏覽器存取可能會傳回 HTTP 405。
連線失敗也不是停用 TLS 驗證或向此公開端點新增認證資料的理由。
請勿停用 TLS 驗證或新增認證資料。

## 步驟 3：連接你自己的 stdio 伺服器

使用 [Python 計算機](../../03-GettingStarted/samples/python/README.md).
它提供 `add`, `subtract`, `multiply`，以及 `divide`，而且不需要 API 金鑰
或資料庫。

1. 在終端機中，切換至複本中的 `03-GettingStarted/samples/python` 目錄，
   啟用範例 README 所述的虛擬環境，然後執行：

   ```powershell
   python -m pip install pytest==9.2.0
   python -m pytest -q test_calculator.py
   ```

   在啟用環境後，macOS 和 Linux 也可使用相同命令。
   預期會看到 `1 passed`。測試會使用 Python 的 `-u` 選項
   ，透過 stdio 測試計算機，而非測試其與應用程式的連線。
   繼續之前，請先解決任何相依項目或測試失敗問題。
2. 在 <strong>自訂</strong> > **MCP**, 中使用以下設定新增自訂伺服器。
   確切的欄位名稱會因應用程式版本而異；下方較舊的畫面截圖
   將 stdio 傳輸方式稱為 <strong>本機</strong>.

   | 設定 | 值 |
   | --- | --- |
   | 名稱 | `Calculator` |
   | 傳輸方式 | stdio (本機)，而非 HTTP 或舊版 SSE |
   | 命令 | 虛擬環境中 Python 可執行檔的絕對路徑 |
   | 引數 | `-u`，然後是 `mcp_calculator_server.py`的絕對路徑，作為兩個引數 |
   | 環境變數 | 此範例不需要 |

   例如，在 Windows 上，命令可能是
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\.venv\Scripts\python.exe`
   而指令碼引數可能是
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\mcp_calculator_server.py`.
   請以你的實際路徑取代兩者。如果路徑包含空格，請將
   可執行檔與其引數分開。在指令碼路徑前輸入 `-u` ，
   並按照表單的引數輸入規則，將指令碼路徑保留為單一引數。
   這項設定會將應用程式的伺服器程序與測試分開。

   ![較舊的自訂伺服器表單畫面截圖，顯示本機傳輸方式、命令、引數及環境變數。](../../../../translated_images/zh-MO/config-stdio.7f605ca4d41a23a1.webp)

   畫面截圖中的檔案系統伺服器佔位值不適用於此
   計算機練習。主機會啟動 stdio 程序；不要啟動
   獨立的 HTTP 接聽程式或輸入 URL。在 Windows 以外的系統上，請選取
   該作業系統虛擬環境中的 Python 可執行檔。

3. 儲存設定，並檢查伺服器狀態及已公開的工具。
4. 在可使用該伺服器的聊天中，輸入：

   ```text
   Use the Calculator server's add tool with a=5 and b=3.
   Show the tool result, not a mental calculation.
   ```

5. 確認 `add` 呼叫確實使用這些引數執行，並
   傳回 `8`。你也可以使用 `divide`再次測試，並使用 `a=10` 和 `b=0`，以
   檢查工具錯誤，而非將其解讀為有效結果。

對於 stdio，stdout 用於傳送 MCP 訊息。伺服器診斷訊息則應傳送至 stderr。
在終端機中等待 MCP 輸入的程序，並不能證明成功或失敗；請使用 MCP 用戶端檢查探索、清單及呼叫。
請使用 MCP 用戶端檢查探索、清單及呼叫。

此處未測試應用程式與計算機之間的連線及其錯誤顯示方式。
獨立測試並不能確認你已安裝的應用程式會使用哪個修訂版。
請記錄你已安裝應用程式所使用的修訂版。

## 步驟 4：設定驗證及環境變數

如 HTTP 伺服器需要驗證，請遵循其供應商的
指示。如果供應商要求使用 OAuth，請優先使用主機支援的 OAuth 登入流程。
OAuth 是一種授權協定，可向服務授予有限存取權。OAuth
用戶端 ID 用於識別用戶端；它並不是存取
權杖，單獨輸入也無法完成授權。

如果供應商明確要求 API 金鑰標頭，請只在
指定的伺服器設定中輸入，並確認主機如何儲存該金鑰。不要將
權杖貼到提示詞、畫面截圖、原始碼或共用設定中。
遠端端點請使用 HTTPS；開發用 HTTP 接聽程式應綁定至
執行用戶端的電腦上的 loopback 位址。

![較舊的 HTTP 伺服器表單畫面截圖，顯示 URL、標頭及選填的 OAuth 用戶端 ID 欄位。](../../../../translated_images/zh-MO/config-http.b30537274d2c549a.webp)

此較舊表單展示了不同傳輸方式所需的欄位，但並未證明
每個供應商的 OAuth 流程都受支援。此處未測試認證資料儲存、OAuth 註冊、
權杖更新及已驗證連線。

對於 stdio，請將所需的環境變數提供給子程序，
而不要放在命令引數中。不要假設互動式 Shell 中的任意變數
都會被繼承。計算機不需要任何機密資料。
即使不需要認證資料，也請檢查伺服器權限。

## 分開檢查通訊協定相容性

此 [MCP 2026-07-28 specification](https://modelcontextprotocol.io/specification/2026-07-28/)
是基準規格，並不代表所有主機和外部服務都符合該規格。

- [版本管理](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning):
  每個現代請求都會帶有通訊協定中繼資料；不需要 `initialize`
  交握。伺服器會實作 `server/discover`，用戶端可用它來
  了解支援的版本及功能。
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http):
  請求會使用 POST、版本及方法標頭，以及相符的請求中繼資料。
  `tools/call` 亦需要 `Mcp-Name`。通訊協定工作階段及舊版 GET SSE
  串流已移除。請求的回應仍可能是 SSE 串流。
- [stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio):
  本機子程序會透過 stdin 和 stdout 通訊。選取 stdio
  本身並不代表選取了現代通訊協定。

舊版 **SSE** 傳輸選項，並不等同於對
Streamable HTTP 請求的 SSE 回應。只有在刻意連接相容用戶端支援的舊版
服務時才使用。請將任何舊版連線記錄為舊版，
不要視為符合現代通訊協定的證據。

計算機的獨立測試會檢查現代探索和呼叫，但不會
證明應用程式選用了哪個修訂版。記錄你自己的連線時，請記下主機
組建版本、伺服器版本、傳輸方式、觀察到的通訊協定修訂版、工具引數，
以及結果或錯誤。SDK 版本及綠色的連線指示燈並不是線上
通訊證據。

## 疑難排解

| 症狀 | 檢查項目 |
| --- | --- |
| 清單中沒有 Microsoft Learn | 使用上方的 URL 將它新增為自訂 HTTP 伺服器；檢查組織政策及網絡存取。 |
| 計算機無法啟動 | 檢查 Python 和指令碼的絕對路徑、選取的 stdio 傳輸方式，以及該 Python 環境是否已安裝相依項目。再次執行 pytest 命令。 |
| 計算機測試在 `server/discover` | 上逾時 `-u`請檢查 Python 和 SDK 版本，然後重新執行測試。測試會使用 |
| 啟動伺服器；如果仍然失敗，請記錄錯誤，不要假設連線正常運作。 | 應用程式與計算機的連線逾時 `-u` 檢查應用程式伺服器引數中的指令碼路徑前面是否有 |
| 。如果連線仍然失敗，請檢查伺服器狀態及錯誤。 | 聊天中無法使用該工具 <strong>檢查</strong>, 已安裝 |
| 中的伺服器狀態及已啟用的工具，然後檢查是否有任何權限提示或錯誤。 | 確認聊天使用的是可使用該伺服器的環境。 |
| 回應中沒有工具呼叫 | 明確要求使用指定工具並檢查呼叫。不要把沒有工具協助的答案視為連線成功。 |

除以零會傳回錯誤

## 這是預期結果：範例會拒絕除數為零的情況。請改用非零除數，以取得成功結果。

請勿停用 TLS 驗證或分享認證資料來繞過錯誤。
總結
你已學會如何設定託管的 HTTP 伺服器和本機 stdio 伺服器，
並分辨實際工具呼叫與未經驗證的答案。連接自己的服務時，請將

驗證、工具權限及通訊協定相容性分開檢查。 `add` 最後，請說明為何成功取得
結果並不能證明應用程式 `2026-07-28`使用了
：相容的舊版連線也可能產生相同結果。 **完成後，如果不再需要計算機伺服器，請在** >
<strong>自訂</strong> 已安裝

中停用或移除它。 [返回](../README.md#finish-the-journey) 模組概覽
以選擇下一個專案，或分享你的學習成果。

## 其他資源

- [自訂 GitHub Copilot 應用程式](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app)
- [應用程式儲存庫設定參考](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/repository-configuration)
  使用 `.github/github-app.yml` 作為應用程式儲存庫設定；不要假設它是
  MCP 伺服器設定結構描述。
- [Microsoft Learn MCP Server](https://learn.microsoft.com/en-us/training/support/mcp)
- [MCP 社群溝通渠道](https://modelcontextprotocol.io/community/communication)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->