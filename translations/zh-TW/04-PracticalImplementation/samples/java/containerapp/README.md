# 內容安全性計算器

本課程的目標版本為 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
請使用 Java 25 LTS (Temurin 25.0.5.1+2)、Maven 3.9.16、Spring Boot 4.1.2 和
LangChain4j 1.24.1。MCP 用戶端會明確選擇 `2026-07-28`，不使用
舊版回退機制。

這是
[實作課程](../../../README.md)中的進階選修分支，預估需時 60–120
分鐘，不含環境設定、下載和雲端資源佈建。您應熟悉
Java、執行 HTTP MCP 伺服器，以及環境變數。
離線測試不需要 Azure 資源；Web 練習則需要 Microsoft
Foundry 模型部署、Azure Content Safety 資源，以及正在執行的
計算器伺服器。雲端服務可能會產生費用。

您將追蹤提示詞如何經過篩選、模型和計算器工具，並
了解哪些檢查不能取代驗證或授權。
LangChain4j 是一個 Java 程式庫，可將模型連接到 MCP 用戶端。
端點是應用程式用來連線至服務的位址。模型部署
則是讓模型透過服務端點供人使用。

## 系統架構

本專案示範一個 Web 應用程式：它會先進行內容安全性檢查，再透過 Model Context Protocol 將使用者提示詞傳送至計算器服務 (MCP).

![顯示提示詞篩選、計算器呼叫和回應篩選的循序圖。](../../../../../../translated_images/zh-TW/plant.b079fed84e945b7c.webp)

圖中的「顯示警告」步驟對不安全的回應而言並不完整：
顯示的安全性分析也包含遭標記的回應文字。

### 運作方式

1. <strong>使用者輸入</strong>: 使用者在 Web 介面中輸入計算提示詞
2. **內容安全性篩選 (輸入)**: Azure Content Safety API 會分析提示詞
3. **安全性判斷 (輸入)**:
   - 如果內容安全 (嚴重性 < 所有類別皆低於 2)，就會繼續送往計算器
   - 如果內容被標記為可能有害，流程就會停止並傳回警告
4. <strong>計算器整合</strong>: LangChain4j 會處理安全的內容，並與 MCP 計算器伺服器通訊
5. **內容安全性篩選 (輸出)**: Azure Content Safety API 會分析機器人的回應
6. **安全性判斷 (輸出)**:
   - 如果機器人的回應安全，就會顯示給使用者
   - 如果機器人的回應被標記為可能有害，回應欄位
     會顯示警告，但顯示的安全性分析仍包含
     遭標記的回應文字
7. <strong>回應</strong>: 結果 (若安全) 就會連同兩項安全性分析一起顯示給使用者

## 搭配計算器服務使用 Model Context Protocol

本專案示範如何使用 Model Context Protocol (MCP) 透過 LangChain4j 呼叫計算器 MCP 服務。此實作會使用在連接埠 8080 上執行的本機 MCP 伺服器，提供計算器操作。

### 設定 Azure Content Safety

使用內容安全性功能之前，您需要建立 Azure Content Safety 服務資源：

1. 登入 [Azure 入口網站](https://portal.azure.com)
2. 按一下「建立資源」，並搜尋「Content Safety」
3. 選取「Content Safety」，然後按一下「建立」
4. 為資源輸入唯一名稱
5. 選取您的訂用帳戶和資源群組 (或建立新的資源群組)
6. 選擇支援的區域 (查看 [區域可用性](https://azure.microsoft.com/en-us/global-infrastructure/services/?products=cognitive-services) 以取得詳細資料)
7. 選取適合的定價層
8. 按一下「建立」以部署資源
9. 部署完成後，按一下「前往資源」
10. 在左側窗格的「資源管理」下，選取「金鑰和端點」
11. 複製其中一個金鑰和端點 URL，以供下一個步驟使用

### 設定環境變數

在啟動應用程式的終端機中，設定 Microsoft Foundry 模型端點、API 金鑰，以及現有的
部署名稱。以下
範例適用於 PowerShell；請在本機替換預留位置，且絕勿提交金鑰：

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "<deployment-name>"
$env:CONTENT_SAFETY_ENDPOINT = "<content-safety-endpoint>"
$env:CONTENT_SAFETY_KEY = "<content-safety-key>"
```

在 POSIX shell 中，請使用 `export` 取代：

```sh
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="<deployment-name>"
```

若要使用內容安全性功能，請設定：
```sh
export CONTENT_SAFETY_ENDPOINT="<your_content_safety_endpoint>"
export CONTENT_SAFETY_KEY="<your_content_safety_key>"
```

應用程式需要有效的認證資料。若缺少 Content Safety 設定，
就會使用預留位置值，這些值無法通過驗證；若缺少
模型端點，應用程式也無法啟動。請勿將機密貼到提示詞中，或
分享含有機密的終端機輸出。

### 啟動計算器 MCP 伺服器

在另一個終端機中，依照
[Java 計算器伺服器指示](../../../../03-GettingStarted/01-first-server/solution/java/README.md)
建置並在 localhost:8080 上執行伺服器。使用應用程式期間請讓伺服器持續執行。
用戶端會透過 Streamable `http://127.0.0.1:8080/mcp` HTTP
連線至該伺服器。

## 專案說明

本專案示範如何整合 Model Context Protocol (MCP) 與 LangChain4j 以呼叫計算器服務。主要功能包括：

- 使用 MCP 連線至計算器服務，以執行基本數學運算
- 對使用者提示詞和機器人回應進行雙層內容安全性檢查
- 透過 LangChain4j 整合已部署的 Microsoft Foundry 模型
- 使用 Streamable HTTP 傳輸方式搭配 MCP (LangChain4j `StreamableHttpMcpTransport`)
- 使用 Java 25 LTS、Spring Boot 4.1.2 和 LangChain4j 1.24.1 建置

## 建置與測試

```powershell
mvn clean verify
```

請從 `04-PracticalImplementation/samples/java/containerapp` 執行此命令，並
預期 Maven 會 `BUILD SUCCESS`。如果找不到 Maven 或 Java，請檢查
已安裝的版本和終端機 `PATH`；如果相依套件下載失敗，請檢查
登錄檔連線，並在診斷錯誤後重試。

離線測試會啟動本機測試伺服器，並檢查 MCP 用戶端是否能使用必要的版本和 HTTP 標頭
探索、列出及呼叫工具。
其他測試會以測試替身取代模型和 Content Safety 服務，
因此不需要 Azure 就能檢查輸入和輸出篩選。計算器
工具清單是固定的；用戶端不會訂閱工具清單變更。

Microsoft Entra ID 是 Microsoft 的身分識別與存取管理服務。
即時使用 Content Safety、呼叫 Microsoft Foundry 模型、使用 Entra ID，以及 Azure
部署，都需要各自的認證資料，且必須分別檢查。
Web 應用程式預設會繫結至 `127.0.0.1` ；若要讓其他裝置存取，請先檢視驗證和
HTTP 防護措施。

## Content Safety 整合

本專案會同時篩選使用者輸入和系統回應：

1. <strong>輸入篩選</strong>: 處理前會分析所有使用者提示詞，檢查仇恨言論、暴力、自我傷害和色情內容等有害內容類別。

2. <strong>輸出篩選</strong>: 系統會使用
   相同的內容安全性篩選器檢查產生的回應。分析結果會顯示受檢查的文字，
   包括遭標記的回應。

篩選可以降低風險，但無法保證偵測到所有有害內容。
請依照您的使用情境，檢視服務的類別和閾值。

## Web 用戶端

此應用程式提供易於使用的 Web 介面，讓使用者能與 Content Safety Calculator 系統互動：

### Web 介面功能

- 簡單直覺的表單，可輸入計算提示詞
- 雙層內容安全性驗證 (輸入和輸出)
- 即時提供提示詞和回應安全性的意見回饋
- 以顏色區分安全性指標，方便判讀
- 簡潔且具回應式的設計，可在各種裝置上使用
- 提供安全提示詞範例，引導使用者

### 使用 Web 用戶端

1. 啟動應用程式：
   ```sh
   mvn spring-boot:run
   ```

2. 開啟瀏覽器並前往 `http://localhost:8087`

3. 在提供的文字區域中輸入計算提示詞 (例如：「計算 24.5 和 17.3 的總和」)

4. 按一下「提交」以處理您的要求

5. 檢視結果，其中包括：
   - 提示詞的內容安全性分析
   - 計算結果 (若提示詞安全)
   - 機器人回應的內容安全性分析
   - 如果輸入或輸出遭到標記，會顯示安全性警告

以上述範例來說，成功的回應應顯示結果 `41.8`
以及兩項安全性分析。模型使用的措辭可能不同。如果啟動失敗，
請檢查環境變數，並確認計算器正在連接埠
8080 上接聽。如果篩選或模型呼叫失敗，請檢查相關端點、
部署、認證資料和服務存取權；分享錯誤訊息時，請勿公開認證資料。
在各個終端機中按下 Ctrl+C，以停止兩個本機程序。
完成後，請刪除僅為本練習建立的任何雲端資源。

## 檢查與後續步驟

**檢查:** 通過輸入篩選，是否代表產生的回應安全，
或使用者已獲得呼叫工具的授權？不是。應用程式會另外篩選
回應，而篩選不會授予權限，也不保證
安全。

應用程式會篩選提示詞，針對通過篩選的輸入呼叫模型和計算器，
並篩選回應。此範例是本機示範，並非
正式環境的安全性邊界。
返回 [課程練習](../../../README.md#exercise) 或繼續前往
[最佳做法](../../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->