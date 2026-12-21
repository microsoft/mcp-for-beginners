# 內容安全計算器

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Java 25 LTS (Temurin 25.0.5.1+2)、Maven 3.9.16、Spring Boot 4.1.2 及
LangChain4j 1.24.1。MCP 用戶端會明確選用 `2026-07-28`而不使用
舊版回退機制。

這是
[實作課程](../../../README.md)的進階選修部分，預計需時 60 至 120
分鐘（不包括設定、下載及佈建雲端服務所需時間）。你應該
熟悉 Java、執行 HTTP MCP 伺服器及環境變數。
離線測試無需 Azure 資源；網頁練習則需要 Microsoft
Foundry 模型部署、Azure Content Safety 資源，以及正在執行的
計算器伺服器。雲端服務可能會產生費用。

你會追蹤提示如何經過篩查、模型及計算器工具，並
了解哪些檢查不能取代驗證或授權。
LangChain4j 是一個 Java 程式庫，可將模型連接至 MCP 用戶端。
端點是應用程式用來連接服務的位址。模型部署是指在服務端點上
提供的模型。

## 系統架構

此專案示範一個網頁應用程式，如何在透過 Model Context Protocol 將使用者提示傳送至計算器服務之前，先進行內容安全檢查 (MCP).

![顯示提示篩查、計算器呼叫及回應篩查的循序圖。](../../../../../../translated_images/zh-HK/plant.b079fed84e945b7c.webp)

圖中的「顯示警告」步驟未有完整呈現不安全回應的處理方式：
顯示的安全分析亦會包括被標記的回應文字。

### 運作方式

1. <strong>使用者輸入</strong>: 使用者在網頁介面輸入計算提示
2. **內容安全篩查 (輸入)**: Azure Content Safety API 會分析提示
3. **安全決策 (輸入)**:
   - 如果內容安全 (嚴重程度 < 在所有類別中均為 2)，便會繼續傳送至計算器
   - 如果內容被標記為可能有害，流程便會停止並傳回警告
4. <strong>計算器整合</strong>: LangChain4j 會處理安全的內容，並與 MCP 計算器伺服器通訊
5. **內容安全篩查 (輸出)**: Azure Content Safety API 會分析機械人的回應
6. **安全決策 (輸出)**:
   - 如果機械人的回應安全，便會向使用者顯示
   - 如果機械人的回應被標記為可能有害，回應欄位
     會顯示警告，但顯示的安全分析仍會包括
     被標記的回應文字
7. <strong>回應</strong>: 結果 (如內容安全) 便會連同兩項安全分析一併向使用者顯示

## 使用 Model Context Protocol 連接計算器服務

此專案示範如何使用 Model Context Protocol (MCP) 透過 LangChain4j 呼叫計算器 MCP 服務。實作會使用在連接埠 8080 執行的本機 MCP 伺服器，以提供計算器操作。

### 設定 Azure Content Safety

使用內容安全功能之前，你需要建立 Azure Content Safety 服務資源：

1. 登入 [Azure Portal](https://portal.azure.com)
2. 按一下「建立資源」，並搜尋「Content Safety」
3. 選取「Content Safety」，然後按一下「建立」
4. 輸入資源的唯一名稱
5. 選取你的訂用帳戶和資源群組 (或建立新的資源群組)
6. 選擇支援的區域 (查看 [區域可用性](https://azure.microsoft.com/en-us/global-infrastructure/services/?products=cognitive-services) 以了解詳情)
7. 選取合適的定價層級
8. 按一下「建立」以部署資源
9. 部署完成後，按一下「前往資源」
10. 在左側窗格的「資源管理」下，選取「金鑰和端點」
11. 複製其中一個金鑰及端點 URL，以供下一步使用

### 設定環境變數

在用來啟動應用程式的終端機中，設定 Microsoft Foundry 模型端點、API 金鑰及現有的
部署名稱。以下
範例適用於 PowerShell；請在本機替換佔位符，切勿提交金鑰：

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "<deployment-name>"
$env:CONTENT_SAFETY_ENDPOINT = "<content-safety-endpoint>"
$env:CONTENT_SAFETY_KEY = "<content-safety-key>"
```

在 POSIX shell 中，請使用 `export` 代替：

```sh
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="<deployment-name>"
```

如要使用內容安全功能，請設定：
```sh
export CONTENT_SAFETY_ENDPOINT="<your_content_safety_endpoint>"
export CONTENT_SAFETY_KEY="<your_content_safety_key>"
```

應用程式需要有效的認證資料。缺少 Content Safety 設定時，
系統會使用佔位值，而這些值無法通過驗證；如果缺少模型端點，應用程式亦無法啟動。切勿將秘密資料貼到提示中，或
分享包含秘密資料的終端機輸出。
分享包含秘密資料的終端機輸出。

### 啟動計算器 MCP 伺服器

在另一個終端機中，按照
[Java 計算器伺服器指示](../../../../03-GettingStarted/01-first-server/solution/java/README.md)
建置伺服器，並在 localhost:8080 執行。使用應用程式期間，請讓伺服器保持運作。
用戶端會連接至 `http://127.0.0.1:8080/mcp` 並透過 Streamable
HTTP 通訊。

## 專案說明

此專案示範如何整合 Model Context Protocol (MCP) 與 LangChain4j，以呼叫計算器服務。主要功能包括：

- 使用 MCP 連接計算器服務，以執行基本數學運算
- 對使用者提示和機械人回應進行雙層內容安全檢查
- 透過 LangChain4j 整合已部署的 Microsoft Foundry 模型
- 為 MCP 使用 Streamable HTTP 傳輸方式 (LangChain4j `StreamableHttpMcpTransport`)
- 使用 Java 25 LTS、Spring Boot 4.1.2 及 LangChain4j 1.24.1 建置

## 建置及測試

```powershell
mvn clean verify
```

請在 `04-PracticalImplementation/samples/java/containerapp` 中執行此命令，並
預期 Maven 會 `BUILD SUCCESS`。如果找不到 Maven 或 Java，請檢查
已安裝的版本及終端機 `PATH`；如果下載相依套件失敗，請檢查
登錄庫連線，並在查明錯誤原因後重試。

離線測試會啟動本機測試伺服器，並檢查 MCP 用戶端能否使用所需版本及 HTTP 標頭，
探索、列出及呼叫工具。
其他測試會以測試替身取代模型和 Content Safety 服務，
因此可以在不連接 Azure 的情況下檢查輸入及輸出篩查。計算器
工具清單是固定的；用戶端不會訂閱工具清單變更。

Microsoft Entra ID 是 Microsoft 的身分識別及存取管理服務。
即時使用 Content Safety、呼叫 Microsoft Foundry 模型、使用 Entra ID 及部署 Azure，
均需要各自獨立的認證資料，亦必須分別檢查。
網頁應用程式預設會繫結至 `127.0.0.1` ；在將其公開至本機以外的地方之前，請先檢查驗證及
HTTP 防護措施。

## Content Safety 整合

此專案會篩查使用者輸入和系統回應：

1. <strong>輸入篩查</strong>: 處理前會分析所有使用者提示，檢查仇恨言論、暴力、自我傷害及色情內容等有害內容類別。

2. <strong>輸出篩查</strong>: 系統會透過
   相同的內容安全篩選器檢查生成的回應。分析會顯示已檢查的文字，
   包括被標記的回應。

篩查可降低風險，但不能保證偵測到所有有害內容。
請根據你的使用情況，檢視服務的類別和閾值。

## 網頁用戶端

此應用程式提供易用的網頁介面，讓使用者可與內容安全計算器系統互動：

### 網頁介面功能

- 簡單易用的表單，可輸入計算提示
- 雙層內容安全驗證 (輸入和輸出)
- 即時回饋提示及回應的安全狀況
- 以顏色標示安全狀況，方便理解
- 簡潔、靈活的設計，適用於各種裝置
- 提供安全提示範例，引導使用者

### 使用網頁用戶端

1. 啟動應用程式：
   ```sh
   mvn spring-boot:run
   ```

2. 開啟瀏覽器並前往 `http://localhost:8087`

3. 在提供的文字區域輸入計算提示 (例如：「計算 24.5 和 17.3 的總和」)

4. 按一下「提交」以處理要求

5. 查看結果，內容包括：
   - 提示的內容安全分析
   - 計算結果 (（如果提示安全）)
   - 機械人回應的內容安全分析
   - 如果輸入或輸出被標記，亦會顯示任何安全警告

以上述範例為例，成功的回應應顯示結果 `41.8`
及兩項安全分析。模型的措辭可能有所不同。如果啟動失敗，
請檢查環境變數，並確認計算器正在連接埠 8080 上
接聽。如果篩查或模型呼叫失敗，請檢查相關端點、
部署、認證資料及服務存取權限；分享錯誤時，切勿公開認證資料。
在每個終端機按 Ctrl+C，以停止兩個本機程序。
完成後，請刪除僅為本練習建立的任何雲端資源。

## 檢查及繼續

**檢查:** 通過輸入篩查，是否代表生成的回應安全，
或代表使用者獲准呼叫工具？不是。應用程式會另外篩查
回應，而篩查不會授予權限，亦不能保證
安全。

應用程式會篩查提示，並為獲接納的輸入呼叫模型和計算器，
然後篩查回應。此範例只供本機示範，並非
正式環境的安全邊界。
返回 [課程練習](../../../README.md#exercise) 或繼續前往
[最佳做法](../../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->