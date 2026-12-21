# 實用實作

[![建置、測試及部署 MCP 應用程式](../../../translated_images/zh-HK/05.64bea204e25ca891.webp)](https://youtu.be/vCN9-mKBDfQ)

如影片使用較舊的 SDK 語法，請以下方有版本標示的原始碼為準。

本章會將 MCP 概念轉化為可運作的工具、資源、提示及
用戶端。先從本機範例開始，測試其通訊協定行為，然後
考慮遠端部署所需的其他控制措施。

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **預計練習時間:** 60–120 分鐘，
不包括設定、下載及雲端資源佈建時間。

## 開始之前

請先完成 [測試](../03-GettingStarted/08-testing/README.md) 及
[部署](../03-GettingStarted/09-deployment/README.md) 課程。
你應該能夠執行本機伺服器、使用用戶端呼叫工具，並
解釋遠端存取為何需要驗證及授權。選擇
一種你看得懂的語言即可；無需安裝所有執行環境。

「 **SDK** (軟件開發套件) 」是用來建置
軟件的程式庫集合。 **stdio** (標準輸入/輸出) 讓用戶端與它啟動的程序交換訊息。
快取 **會儲存結果以便日後重用；** 快取中繼資料會告知用戶端是否可以重用，以及可以重用多久。
閘道
**位於用戶端與伺服器之間，可以檢查或轉送網絡** 要求。
學習目標

## 完成本課程後，你將能夠：

使用官方 SDK 實作 MCP 功能。

- 除錯及測試實際的用戶端與伺服器互動。
- 建置可重用的工具、資源及提示。
- 設計組合多個工具的工作流程。
- 解釋分頁、故障處理及遠端部署的界限。
- 練習：選擇一個範例

## 選擇一列，並依照其設定及測試指示操作。如果想同時了解伺服器和用戶端，Python 是

1. 一個不錯的起點。
   找出一個已註冊的工具，沿着其輸入值追蹤用戶端呼叫
2. 及結果。然後找出資源或提示（如果該範例有提供）。
   在範例的測試中執行一次無效輸入檢查。辨別
3. 故障是驗證錯誤、工具錯誤，還是連線問題。
   完成後返回此處，進行以下練習及知識檢查。
4. 範例 README 使用 PowerShell 指令；請在指定的目錄中執行。

設定及相依項目因語言而異。
範例

| SDK 目標 | 執行環境目標 | 重點 | C |
| --- | --- | --- | --- |
| [.NET SDK#](samples/csharp/README.md) | `ModelContextProtocol` `2.4.1` | HTTP 伺服器及本機 Aspire 協調 `10.0.404` | Java |
| [Java SDK](samples/java/containerapp/README.md) | 、Spring AI `2.2.0`JDK `2.1.0` | 、Maven `25.0.5.1+2`Spring 整合及供應者界限 `3.9.16` | JavaScript |
| [模組化伺服器](samples/javascript/README.md) | 用戶端/Node.js `2.4.0` | 完成工具、資源範本、事件 `26.14.0` | TypeScript |
| [模組化伺服器](samples/typescript/README.md) | 用戶端/Node.js `2.4.0` | 具型別的對應版本及共用通訊協定測試 `26.14.0` | Python |
| [CPython](samples/python/README.md) | `mcp` `2.3.0` | 工具、資源、提示、完整用戶端 `3.13.17` | 分頁 |
| [CPython](pagination/README.md) | `mcp` `2.3.0` | 有上限的目錄頁面及經驗證的游標 `3.13.17` | 快取 |
| [CPython](caching/README.md) | `mcp` `2.3.0` | 及 `3.13.17` | `ttlMs` 提示、快取模式、共用儲存區 `cacheScope` 這些是驗證目標，並不保證每個外部主機或 |

服務都支援此修訂版本。SDK 發行版本與通訊協定修訂版本
使用不同的版本編號。請依照各範例本身的設定及證據操作。
Node 和 Python 的完成工具使用

及模擬回應。 `demo-model` 它們不會呼叫供應者，也不能證明實際模型的質素、延遲或 token
用量。如適用，測試會注入供應者界限；即時雲端呼叫
則須分開檢查。
官方參考資料：

SDK 概覽

- [C](https://modelcontextprotocol.io/docs/sdk)
- [SDK# Java SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [TypeScript SDK](https://github.com/modelcontextprotocol/java-sdk)
- [Python SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [現行規格](https://github.com/modelcontextprotocol/python-sdk)
- [實作伺服器基本原語](https://modelcontextprotocol.io/specification/2026-07-28/)

## 資源

**透過 URI 提供上下文。列出資源或資源範本，** 然後讀取特定 URI。Python 範例提供
及一個 `models://` 範本。當
`greeting://{name}` 資料並非公開時，存取資源仍需要授權。
提示

**提供可重用訊息，讓應用程式呈現給** 模型。Python
提示會將提供的程式碼插入審查 `review_code` 要求；它不會執行程式碼或自行進行審查。
工具

**提供具有輸入結構描述的可呼叫操作。模型可以提出** 呼叫，但主機會控制執行、使用者核准及存取權限。請驗證
引數、授權所要求的操作，並在
失敗時傳回清楚可見的錯誤。僅驗證結構描述並不足以授權操作。
請閱讀連結的原始碼，不要複製較舊的

、初始化， `.tool(...)`或伺服器呼叫用戶端的片段。Node 範例使用模組化 SDK
註冊方式及現代化的
進入點。Python 用戶端固定使用 `serveStdio` 該修訂版本，並明確傳送探索要求，以避免其 SDK 的合成
固定探索快取。
測試通訊協定行為

## 現代通訊協定不使用

，或 `initialize`,
`notifications/initialized`。每個要求都會帶有其 `Mcp-Session-Id`版本及用戶端中繼資料。伺服器會實作
、傳回 `server/discover`伺服器中繼資料，並拒絕不支援的修訂版本。
測試會啟動真正的用戶端及伺服器。部分測試會透過 stdio 在程序

之間交換訊息；其他測試則會向迴送位址傳送 HTTP 要求，該位址
只會在你的電腦上使用。部分測試亦會檢查原始訊息，
包括結果類型及快取中繼資料，而不只是 Inspector 的
格式化顯示。
Node 共用測試套件會安裝兩種語言版本、建置 TypeScript，

並從 JavaScript 執行一次。Python 測試套件亦會啟動分頁
及快取程式。請依照 README 查看確切指令。
使用 stdio 伺服器時，請勿將記錄輸出到 stdout。重試前先診斷故障；

若沒有應用程式操作識別碼及對賬機制便重試寫入，可能會
重複執行其副作用。操作識別碼是應用程式用來識別同一寫入操作重試的
識別碼；伺服器必須檢查並記錄它，這項保護才會生效。對賬是指在決定下一步
之前，先檢查寫入操作是否已生效。至於較大型的
清單，請參閱
分頁練習
Inspector CLI 設定 [Inspector 是可選工具，可用來向 MCP 伺服器傳送要求；](pagination/README.md).

## 範例測試不需要它。請按照

從原始碼建置的指示
來建置 Inspector [，然後在 PowerShell 設定 CLI 路徑：](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
返回所選範例的目錄，並執行其文件所列的 CLI 指令。 `2.18.0`請務必指定

```powershell
$env:INSPECTOR_CLI = $inspector
```

：否則即席指令預設會使用
舊版。 `--protocol-era modern`以毫秒為單位。使用一個可變參數
選項來指定多個 `--connect-timeout 15000` 引數。
`--tool-arg` 這只會建置 CLI，不會建置互動式網頁應用程式。請只使用 `key=value` 非敏感的範例資料，並在使用私人資料前先檢查相依項目。

保護遠端部署
本機 stdio 範例依賴受信任的程序啟動方式。將其放到

## 網絡監聽器後方，並不會自動加入驗證或授權。

使用 Streamable HTTP 時，每個要求都需要相符的
，並在
有需要時提供 `Mcp-Method` 標頭。閘道必須保留本文及所需的
中繼資料，驗證或轉送適當的驗證挑戰，並且 `Mcp-Name` 不可重新引入已移除的工作階段 ID 或舊版
流程。
Azure API Management 是閘道的一個例子。它可以套用政策及 `/sse` 限制要求速率，但伺服器仍必須檢查 token 是否發給該伺服器，

以及呼叫者是否獲准執行所要求的操作。不要將用於其他資源的 token
直接傳送至下游服務。
從記錄中移除憑證及敏感的要求本文。
本機範例通過後，請進行以下部署練習：
選擇 HTTP 範例，並記錄其實際連接埠、端點及執行環境。

封裝現行原始碼，而非假設舊版外部範本與通訊協定相容。

1. 將機密資料保存在平台的機密儲存區。
2. 開放公眾存取之前，先設定 HTTPS 及授權。檢查
   token 是發給此伺服器，且只授予
3. 呼叫者所需的權限。
   設定閘道要求
   標頭處理方式及有上限的要求大小、
4. 執行時間及速率。/使用真正的 SDK 用戶端，透過閘道驗證探索及獲准的操作。
   亦須確認缺少 token、錯誤的受眾、權限不足
5. 及互相衝突的方法
   名稱標頭都會導致失敗。
   測試清理、憑證輪換及可觀測性，同時避免記錄/token 或原始私人內容。
6. 本機範例不會設定遠端部署、身分識別提供者
   或閘道政策。公開服務之前，請分別驗證每一項設定。

佈建資源可能會產生費用；請使用測試訂閱，並清理
資源。
部署前請參閱
授權規格

及 [安全課程](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
。 [練習](../02-Security/README.md) 為你所屬領域的問題設計工作流程：

## 找出三至四個有用的操作，以及所需的權限。

繪畫主機、模型供應者、MCP 用戶端及伺服器之間的互動流程。

1. 使用可執行範例的實際 SDK 模式實作一項操作。
2. 加入一個說明如何使用該操作的提示，但不要授予額外權限。
3. 測試成功執行、無效輸入、拒絕及重複要求。
4. 決定哪些狀態需要明確的控制代碼、到期時間或操作識別碼。
5. 檢查你的理解
6. 工具、資源及提示有甚麼分別？

## 為甚麼僅驗證結構描述並不足以授權工具呼叫？

1. 用戶端必須如何處理分頁游標？
2. 答案
3. 工具會執行操作，資源會提供上下文，而

**提示會提供可重用訊息。授權會另外判斷呼叫者是否可以執行該操作。:** 將游標原樣傳回，直至伺服器不再傳回下一個游標。
總結及後續步驟
你已追蹤一項本機 MCP 操作，並考慮網絡
邊界會帶來哪些變化。接下來可學習

## 分頁

及
快取 [這些專題選修練習，然後在](pagination/README.md) 最佳實踐
[及](caching/README.md) 案例研究
中應用所學。若想進一步選修其他內容，請參閱
[進階主題](../08-BestPractices/README.md) 。上一課
[部署 MCP 伺服器](../09-CaseStudy/README.md)更多內容
[延伸學習](../05-AdvancedTopics/README.md).

**前一課:** [部署 MCP 伺服器](../03-GettingStarted/09-deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->