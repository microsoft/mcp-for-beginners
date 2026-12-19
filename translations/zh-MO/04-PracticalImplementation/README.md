# 實作指南

[![建置、測試及部署 MCP 應用程式](../../../translated_images/zh-MO/05.64bea204e25ca891.webp)](https://youtu.be/vCN9-mKBDfQ)

當影片展示較舊的 SDK 語法時，請使用以下版本化來源。

本章會將 MCP 概念轉化為可運作的工具、資源、提示及
用戶端。先從本機範例開始，測試其通訊協定行為，然後
考慮遠端部署所需的其他控制措施。

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **預計練習時間:** 60–120 分鐘，
不包括設定、下載及雲端資源配置。

## 開始之前

請先完成 [測試](../03-GettingStarted/08-testing/README.md) 及
[部署](../03-GettingStarted/09-deployment/README.md) 課程。
您應該能夠執行本機伺服器，使用用戶端呼叫工具，並
解釋遠端存取為何需要驗證及授權。選擇
一種您看得懂的語言；您不需要安裝每個執行環境。

「 **SDK** (軟件開發套件) 」是用於建置
軟件的一組程式庫。 **stdio** (標準輸入/輸出) 可讓用戶端與其啟動的程序交換訊息。
與程序交換訊息。「 <strong>快取</strong> 」會儲存結果，以供日後重用；
快取中繼資料會告知用戶端是否可以重用，以及可以重用多久。「
<strong>閘道</strong> 」位於用戶端與伺服器之間，可以檢查或路由網絡
請求。

## 學習目標

完成本課程後，您將能夠：

- 使用官方 SDK 實作 MCP 功能。
- 偵錯及測試實際的用戶端與伺服器互動。
- 建置可重用的工具、資源及提示。
- 設計可組合多個工具的工作流程。
- 解釋分頁、失敗處理及遠端部署的界限。

## 練習：選擇一個範例

1. 選擇一列並按照其中的設定及測試指示操作。如果您想同時了解伺服器與用戶端，Python 是
   不錯的入門選擇。
2. 找出一個已註冊的工具，並沿着用戶端呼叫追蹤其輸入
   及結果。如果該範例提供資源或提示，也找出其中一項。
3. 在範例的測試中執行無效輸入檢查。判斷該
   失敗屬於驗證錯誤、工具錯誤，還是連線問題。
4. 然後回到此處完成練習及下方的知識檢查。

範例 README 使用 PowerShell 命令；請在其指定的
目錄中執行。設定及相依項目因語言而異。

| 範例 | SDK 目標 | 執行環境目標 | 重點 |
| --- | --- | --- | --- |
| [C#](samples/csharp/README.md) | `ModelContextProtocol` `2.4.1` | .NET SDK `10.0.404` | HTTP 伺服器及本機 Aspire 編排 |
| [Java](samples/java/containerapp/README.md) | Java SDK `2.2.0`、Spring AI `2.1.0` | JDK `25.0.5.1+2`、Maven `3.9.16` | Spring 整合及供應者界限 |
| [JavaScript](samples/javascript/README.md) | 模組化伺服器/用戶端 `2.4.0` | Node.js `26.14.0` | 完成工具、資源範本、事件 |
| [TypeScript](samples/typescript/README.md) | 模組化伺服器/用戶端 `2.4.0` | Node.js `26.14.0` | 具型別的對應版本及共用通訊協定測試 |
| [Python](samples/python/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | 工具、資源、提示、完整用戶端 |
| [分頁](pagination/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | 有界目錄頁面及經驗證的游標 |
| [快取](caching/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | `ttlMs` 及 `cacheScope` 提示、快取模式、共用儲存區 |

這些是驗證目標，並不保證每個外部主機或
服務都支援此修訂版本。SDK 發行版本與通訊協定修訂版本
的版本號並不相同。請遵循各範例本身的設定及驗證資料。

Node 及 Python 的完成工具使用 `demo-model` 及模擬回應。
它們不會呼叫供應者，也不能證明實際模型的品質、延遲或 Token
用量。適用時，測試會注入供應者界限；即時雲端呼叫
則是另外的檢查。

官方參考資料：

- [SDK 概覽](https://modelcontextprotocol.io/docs/sdk)
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk)
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [現行規格](https://modelcontextprotocol.io/specification/2026-07-28/)

## 實作伺服器原語

<strong>資源</strong> 透過 URI 提供內容。列出資源或資源範本，
然後讀取特定 URI。Python 範例提供 `models://` 及一個
`greeting://{name}` 範本。若資料並非公開，存取資源時仍需要授權。
資料並非公開。

<strong>提示</strong> 提供可重用的訊息，供應用程式呈現給
模型。Python 的 `review_code` 提示會將提供的程式碼插入審查
請求；它本身不會執行程式碼或進行審查。

<strong>工具</strong> 透過輸入結構描述提供可呼叫的操作。模型可以提出
呼叫，但執行、使用者批准及存取權均由主機控制。請驗證
引數、授權所要求的操作，並在
失敗時傳回清晰可見的錯誤。結構描述驗證本身不會授權操作。

請閱讀連結的來源，不要複製較舊的 `.tool(...)`、初始化
或伺服器至用戶端回呼片段。Node 範例採用模組化 SDK
註冊及現代化的 `serveStdio` 進入點。Python 用戶端會固定
修訂版本並明確傳送探索請求，避免其 SDK 的合成
固定探索快取。

## 測試通訊協定行為

現代通訊協定不使用 `initialize`,
`notifications/initialized`或 `Mcp-Session-Id`。每項請求都會附帶其
版本及用戶端中繼資料。伺服器會實作 `server/discover`、傳回
伺服器中繼資料，並拒絕不支援的修訂版本。

測試會啟動真正的用戶端及伺服器。有些測試會透過 stdio 在
程序之間交換訊息；另一些則會向迴送位址傳送 HTTP 請求，該位址
只會在您的裝置上使用。有些測試亦會檢查原始訊息，
包括結果類型及快取中繼資料，而不只是 Inspector 的
格式化顯示。

Node 共用測試套件會安裝兩種語言版本、建置 TypeScript，
並從 JavaScript 執行一次。Python 測試套件亦會啟動分頁
及快取程式。請按照其 README 執行確切命令。

stdio 伺服器的日誌不要輸出至 stdout。重試前先診斷失敗；
若沒有應用程式操作鍵及協調機制，重試寫入操作可能會
重複產生副作用。操作鍵是應用程式用來識別同一寫入操作重試的
識別碼；伺服器必須檢查並記錄該識別碼，保障措施才會生效。
協調是指在決定下一步行動前，檢查寫入操作
是否已生效。若要處理較大的
清單，請參閱 [分頁練習](pagination/README.md).

## Inspector CLI 設定

Inspector 是可選工具，可用來向 MCP 伺服器傳送請求；
範例測試不需要使用它。請按照 [從來源建置的指示](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
建置 Inspector `2.18.0`，然後在 PowerShell 中設定 CLI 路徑：

```powershell
$env:INSPECTOR_CLI = $inspector
```

返回所選範例的目錄，並執行文件列出的 CLI 命令。
請務必指定 `--protocol-era modern`：即時命令否則預設使用
舊版。 `--connect-timeout 15000` 以毫秒為單位。若要提供多個引數，請使用一個可接收多個值的
`--tool-arg` 選項，並搭配多個 `key=value` 引數。

這會建置 CLI，而不是互動式網頁應用程式。只使用
非敏感範例資料，並在使用私人資料前檢查相依項目。

## 保護遠端部署

本機 stdio 範例依賴受信任的程序啟動方式。將其置於
網絡監聽器後方，並不會自動加入驗證或授權。
使用 Streamable HTTP 時，每項請求都需要相符的 `Mcp-Method` ，並在
需要時提供 `Mcp-Name` 標頭。閘道必須保留本文及必要的
中繼資料，驗證或轉發適當的驗證挑戰，且
不得重新引入已移除的工作階段 ID 或舊版 `/sse` 流程。

Azure API Management 是閘道的一個例子。它可以套用政策及
限制請求速率，但伺服器仍必須檢查 Token 是否為其發出，
以及呼叫者是否獲准執行所要求的操作。不要將
原本用於其他資源的 Token 直接轉交給下游服務。
從日誌中移除憑證及敏感的請求本文。

本機範例通過後，請進行以下部署練習：

1. 選擇 HTTP 範例，記錄其實際連接埠、端點及執行環境。
2. 封裝目前的來源，不要假設舊版外部範本與
   通訊協定相容。將密鑰保存在平台的密鑰儲存區。
3. 開放公眾存取前，先設定 HTTPS 及授權。確認
   Token 是提供給此伺服器的，且只授予
   呼叫者所需的權限。
4. 設定閘道請求/標頭處理及有限的請求大小，
   執行時間及速率。
5. 透過真正的 SDK 用戶端，驗證經閘道進行探索及獲准操作。
   亦要驗證缺少 Token、受眾錯誤、權限不足
   及互相衝突的方法/名稱標頭都會導致失敗。
6. 測試清理、憑證輪換及可觀測性，不要記錄
   Token 或原始私人內容。

本機範例不會設定遠端部署、身分識別提供者
或閘道政策。公開服務前，請分別驗證各項設定。
配置資源可能會產生費用；請使用測試訂閱並清理
資源。

請參閱 [授權規格](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
及 [安全課程](../02-Security/README.md) ，然後再部署。

## 練習

為您所屬領域的問題設計工作流程：

1. 找出三至四項實用操作及其所需權限。
2. 繪製主機、模型供應者、MCP 用戶端及伺服器之間的互動方式。
3. 使用可執行範例實際採用的 SDK 模式，實作一項操作。
4. 加入一項提示，說明如何使用該操作，但不授予額外權限。
5. 測試成功執行、無效輸入、拒絕及重複請求。
6. 決定哪些狀態需要明確控制代碼、到期時間或操作鍵。

## 檢查您是否理解

1. 工具、資源及提示有何分別？
2. 為何單靠結構描述驗證不能授權工具呼叫？
3. 用戶端必須如何處理分頁游標？

**答案:** 工具會執行操作，資源會提供內容，而
提示會提供可重用的訊息。授權會另外判斷呼叫者是否可以
執行該操作。將游標原樣傳回，直至伺服器不再傳回下一個游標。
執行該操作。將游標原樣傳回，直至伺服器不再傳回下一個游標。

## 摘要及後續步驟

您已追蹤本機 MCP 操作，並了解跨越網絡
界限時會有哪些變化。接着可學習 [分頁](pagination/README.md) 及
[快取](caching/README.md) ，進行針對性的選修練習，然後將所學
應用於
[最佳實務](../08-BestPractices/README.md) 及
[案例研究](../09-CaseStudy/README.md)。如要進一步選修其他內容，請參閱
[進階主題](../05-AdvancedTopics/README.md).

**上一課:** [部署 MCP 伺服器](../03-GettingStarted/09-deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->