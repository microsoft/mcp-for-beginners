# 實作指南

[![建置、測試及部署 MCP 應用程式](../../../translated_images/zh-HK/05.64bea204e25ca891.webp)](https://youtu.be/vCN9-mKBDfQ)

如果影片顯示的是較舊的 SDK 語法，請使用以下版本化來源。

本章會將 MCP 概念轉化為可運作的工具、資源、提示及
用戶端。先從本機範例開始，測試其協定行為，然後
考慮遠端部署所需的額外控制措施。

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **預計練習時間:** 60–120 分鐘，
不包括設定、下載及雲端資源配置。

## 開始之前

請先完成 [測試](../03-GettingStarted/08-testing/README.md) 及
[部署](../03-GettingStarted/09-deployment/README.md) 課程。
你應該能夠執行本機伺服器、使用用戶端呼叫工具，並
解釋遠端存取為何需要認證及授權。選擇
一種你看得懂的語言即可；毋須安裝所有執行環境。

SDK（ <strong>軟件開發套件</strong> (）) 是一組用來建置
軟件的程式庫。 <strong>標準輸入</strong> (標準輸入/輸出) 讓用戶端可以與它啟動的程序交換訊息。
與程序交換訊息。 <strong>快取</strong> 會儲存結果，以便日後重用；
快取中繼資料會告知用戶端能否重用結果，以及可重用多久。
<strong>閘道</strong> 位於用戶端與伺服器之間，可檢查或轉送網絡
要求。

## 學習目標

完成本課程後，你將能夠：

- 使用官方 SDK 實作 MCP 功能。
- 偵錯及測試實際的用戶端與伺服器互動。
- 建置可重用的工具、資源及提示。
- 設計一個組合多項工具的工作流程。
- 解釋分頁、故障處理及遠端部署的界限。

## 練習：選擇一個範例

1. 選擇一列，並依照其中的設定及測試指示操作。如果你想同時了解伺服器和用戶端，Python 是
   不錯的起點。
2. 找出一項已註冊的工具，沿着用戶端呼叫流程追蹤其輸入
   及結果。然後找出一項資源或提示（如果該範例有提供）。
3. 在範例的測試中執行一次無效輸入檢查。判斷
   失敗屬於驗證錯誤、工具錯誤，還是連線問題。
4. 然後返回此處完成練習及以下的知識檢查。

範例 README 使用 PowerShell 指令；請在指定的
目錄中執行。設定及相依項目會因語言而異。

| 範例 | SDK 目標 | 執行環境目標 | 重點 |
| --- | --- | --- | --- |
| [C#](samples/csharp/README.md) | `ModelContextProtocol` `2.4.1` | .NET SDK `10.0.404` | HTTP 伺服器及本機 Aspire 編排 |
| [Java](samples/java/containerapp/README.md) | Java SDK `2.2.0`、Spring AI `2.1.0` | JDK `25.0.5.1+2`、Maven `3.9.16` | Spring 整合及提供者界限 |
| [JavaScript](samples/javascript/README.md) | 模組化伺服器/用戶端 `2.4.0` | Node.js `26.14.0` | 完成工具、資源範本、事件 |
| [TypeScript](samples/typescript/README.md) | 模組化伺服器/用戶端 `2.4.0` | Node.js `26.14.0` | 具型別的對應版本及共用協定測試 |
| [Python](samples/python/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | 工具、資源、提示、完整用戶端 |
| [分頁](pagination/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | 有界目錄頁面及經驗證的游標 |
| [快取](caching/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | `ttlMs` 及 `cacheScope` 提示、快取模式、共用儲存區 |

這些是驗證目標，並不保證每個外部主機或
服務都支援此修訂版本。SDK 發行版本與協定修訂版本
使用不同的版本號。請依照各範例本身的設定及證據操作。

Node 和 Python 的完成工具使用 `demo-model` 及模擬回應。
它們不會呼叫提供者，也不能證明實際模型的品質、延遲或 token
用量。適用時，測試會注入提供者界限；即時雲端呼叫
則需另行檢查。

官方參考資料：

- [SDK 概覽](https://modelcontextprotocol.io/docs/sdk)
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk)
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [現行規格](https://modelcontextprotocol.io/specification/2026-07-28/)

## 實作伺服器原語

<strong>資源</strong> 透過 URI 提供上下文。列出資源或資源範本，
然後讀取特定 URI。Python 範例提供 `models://` 及一個
`greeting://{name}` 範本。若資源並非公開，存取資源仍需要授權。
。

<strong>提示</strong> 會提供可重用訊息，供應用程式呈現給
模型。Python 的 `review_code` 提示會將提供的程式碼插入審查
要求；它不會執行程式碼，也不會自行進行審查。

<strong>工具</strong> 會透過輸入結構描述提供可呼叫的操作。模型可以提出
呼叫，但由主機控制執行、用戶核准及存取權限。請驗證
引數、授權所要求的操作，並在
失敗時傳回清晰可見的錯誤。結構描述驗證本身並不會授權操作。

請閱讀連結來源，不要複製較舊的 `.tool(...)`、初始化、
或伺服器至用戶端回呼片段。Node 範例使用模組化 SDK
註冊方式及現代化的 `serveStdio` 進入點。Python 用戶端會固定
修訂版本，並明確傳送探索要求，避免其 SDK 的合成
固定探索快取。

## 測試協定行為

現代協定不會使用 `initialize`,
`notifications/initialized`，或 `Mcp-Session-Id`。每個要求都會帶有其
版本及用戶端中繼資料。伺服器會實作 `server/discover`，傳回
伺服器中繼資料，並拒絕不支援的修訂版本。

測試會啟動真正的用戶端及伺服器。有些測試會透過 stdio 在
程序之間交換訊息；另一些則會向迴圈位址傳送 HTTP 要求，而該位址
只會在你的裝置上運作。有些測試亦會檢查原始訊息，
包括結果類型及快取中繼資料，而不只是 Inspector 的
格式化顯示。

Node 共用測試套件會安裝兩種語言版本、建置 TypeScript，
並從 JavaScript 執行一次。Python 測試套件亦會啟動分頁
及快取程式。請依照 README 查看確切指令。

stdio 伺服器請勿將記錄輸出至 stdout。重試之前先診斷故障；
若沒有應用程式操作金鑰及協調核對就重試寫入，可能會
重複執行其副作用。操作金鑰是應用程式用來識別相同寫入操作重試的
識別碼；伺服器必須檢查並記錄該金鑰，這項保護才會生效。協調核對是指
在決定下一步之前，檢查寫入操作是否已生效。對於較大型的
清單，請參閱
分頁 [練習](pagination/README.md).

## Inspector CLI 設定

Inspector 是一個可選工具，用來向 MCP 伺服器傳送要求；
範例測試不需要它。請依照 [從原始碼建置的指示](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
建置 Inspector `2.18.0`，然後在 PowerShell 設定 CLI 路徑：

```powershell
$env:INSPECTOR_CLI = $inspector
```

返回所選範例的目錄，並執行其文件記載的 CLI 指令。
請務必指定 `--protocol-era modern`：臨時指令預設會使用
舊版。 `--connect-timeout 15000` 以毫秒為單位。使用一個可接受多個值的
`--tool-arg` 選項，指定多個 `key=value` 引數。

這會建置 CLI，而非互動式網頁應用程式。只使用
非敏感的範例資料，並在使用私人資料前檢查相依項目。

## 保護遠端部署

本機 stdio 範例依賴受信任的程序啟動方式。在網絡監聽器後方部署範例，
並不會自動加入認證或授權。
對於 Streamable HTTP，每個要求都需要相符的 `Mcp-Method` ，並在
需要時提供 `Mcp-Name` 標頭。閘道必須保留本文及必要的
中繼資料，驗證或轉送適當的認證挑戰，並且
不得重新引入已移除的工作階段 ID 或舊版 `/sse` 流程。

Azure API Management 是閘道的一個例子。它可以套用政策及
限制要求速率，但伺服器仍必須檢查 token 是否為發予該伺服器，
以及呼叫者是否有權執行所要求的操作。不要將發予其他資源的
token 直接轉交下游服務。
從記錄中移除憑證及敏感要求本文。

本機範例通過後，請完成以下部署練習：

1. 選擇 HTTP 範例，並記錄其實際埠號、端點及執行環境。
2. 封裝目前的原始碼，不要假設外部舊版範本與協定
   相容。將密碼保存在平台的密碼儲存區中。
3. 開放公眾存取之前，先設定 HTTPS 及授權。檢查
   token 的對象是此伺服器，而且只授予呼叫者
   所需的權限。
4. 設定閘道要求/標頭處理方式及要求大小上限，
   執行時間及速率上限。
5. 使用真正的 SDK 用戶端，透過閘道驗證探索及一項獲准的操作。
   亦要驗證缺少 token、對象錯誤、權限不足
   及相衝突的方法/名稱標頭都會失敗。
6. 測試清理、憑證輪替及可觀測性，避免記錄
   token 或原始私人內容。

本機範例不會設定遠端部署、身分識別提供者
或閘道政策。對外開放服務之前，請分別驗證每項設定。
配置資源可能會產生費用；請使用測試訂用帳戶，並清理
資源。

部署前請參閱 [授權規格](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
及 [安全課程](../02-Security/README.md) 。

## 練習

為你所屬領域中的問題設計一個工作流程：

1. 找出三至四項實用操作及其所需權限。
2. 繪製主機、模型提供者、MCP 用戶端及伺服器之間的互動流程。
3. 使用可執行範例實際採用的 SDK 模式，實作一項操作。
4. 加入一項提示，說明如何使用該操作，但不授予額外權限。
5. 測試成功執行、無效輸入、拒絕及重複要求。
6. 判斷哪些狀態需要明確的識別項、到期時間或操作金鑰。

## 檢查你的理解

1. 工具、資源及提示有甚麼分別？
2. 為甚麼單靠結構描述驗證不足以授權工具呼叫？
3. 用戶端必須如何處理分頁游標？

**核對答案:** 工具會執行操作，資源會提供上下文，而
提示會提供可重用訊息。授權則會另行判斷呼叫者是否可以
執行該操作。將游標原樣傳回，直至伺服器不再傳回下一個游標。
。

## 總結及後續步驟

你已追蹤一項本機 MCP 操作，並考慮跨越網絡
界限時會有甚麼變化。接着進行 [分頁](pagination/README.md) 及
[快取](caching/README.md) 的專題選修練習，然後將所學應用於
你在
[最佳做法](../08-BestPractices/README.md) 及
[案例研究](../09-CaseStudy/README.md)中的所學。若要深入探索選修內容，請參閱
[進階主題](../05-AdvancedTopics/README.md).

**上一課:** [部署 MCP 伺服器](../03-GettingStarted/09-deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->