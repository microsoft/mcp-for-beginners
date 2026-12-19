# 實作指南

[![建置、測試及部署 MCP 應用程式](../../../translated_images/zh-TW/05.64bea204e25ca891.webp)](https://youtu.be/vCN9-mKBDfQ)

當影片中使用較舊的 SDK 語法時，請使用下方已標示版本的原始碼。

本章將把 MCP 概念轉化為可運作的工具、資源、提示和
用戶端。先從本機範例開始，測試其通訊協定行為，再
考量遠端部署所需的額外控制措施。

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **預估練習時間:** 60–120 分鐘，
不含環境設定、下載及雲端資源佈建時間。

## 開始之前

請先完成 [測試](../03-GettingStarted/08-testing/README.md) 和
[部署](../03-GettingStarted/09-deployment/README.md) 課程。
你應該能夠執行本機伺服器、使用用戶端呼叫工具，並
說明遠端存取為何需要驗證和授權。選擇
一種你看得懂的語言即可；不需要安裝所有執行環境。

「 **SDK** (軟體開發套件) 」是用來建置
軟體的程式庫集合。 **stdio** (標準輸入/輸出) 可讓用戶端與其啟動的處理程序交換訊息。
「 <strong>快取</strong> 」會儲存結果，以供日後重複使用；
快取中繼資料會告知用戶端是否可以重複使用，以及可重複使用多久。「
<strong>閘道</strong> 」位於用戶端和伺服器之間，可檢查或路由網路
要求。

## 學習目標

完成本課程後，你將能夠：

- 使用官方 SDK 實作 MCP 功能。
- 對實際的用戶端與伺服器互動進行偵錯和測試。
- 建置可重複使用的工具、資源和提示。
- 設計能串接多個工具的工作流程。
- 說明分頁、失敗處理及遠端部署的界線。

## 練習：選擇一個範例

1. 選擇一列，並依照其設定和測試指示操作。如果想同時查看伺服器和用戶端，Python 是
   很適合入門的選擇。
2. 找出一個已註冊的工具，並追蹤其輸入如何經由用戶端呼叫傳遞
   及取得結果。接著，如果該範例有提供資源或提示，也找出其中一項。
3. 在範例的測試中執行一次無效輸入檢查。確認該
   失敗屬於驗證錯誤、工具錯誤，還是連線問題。
4. 接著回到這裡，完成下方的練習和知識測驗。

範例 README 使用 PowerShell 指令；請在指定的
目錄中執行。設定方式和相依項目因語言而異。

| 範例 | SDK 目標 | 執行環境目標 | 重點 |
| --- | --- | --- | --- |
| [C#](samples/csharp/README.md) | `ModelContextProtocol` `2.4.1` | .NET SDK `10.0.404` | HTTP 伺服器和本機 Aspire 協調 |
| [Java](samples/java/containerapp/README.md) | Java SDK `2.2.0`、Spring AI `2.1.0` | JDK `25.0.5.1+2`、Maven `3.9.16` | Spring 整合和提供者界線 |
| [JavaScript](samples/javascript/README.md) | 模組化伺服器/用戶端 `2.4.0` | Node.js `26.14.0` | 補全工具、資源範本、事件 |
| [TypeScript](samples/typescript/README.md) | 模組化伺服器/用戶端 `2.4.0` | Node.js `26.14.0` | 具型別的對應實作和共用通訊協定測試 |
| [Python](samples/python/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | 工具、資源、提示、完整用戶端 |
| [分頁](pagination/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | 有上限的目錄頁面和經驗證的游標 |
| [快取](caching/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | `ttlMs` 和 `cacheScope` 提示、快取模式、共用儲存區 |

這些是驗證目標，並不保證每個外部主機或
服務都支援此修訂版。SDK 發行版本和通訊協定修訂版
採用不同的版本編號。請依照各範例本身的設定和佐證操作。

Node 和 Python 的補全工具使用 `demo-model` 及模擬回應。
它們不會呼叫提供者，也無法證明實際模型品質、延遲或 Token
用量。適用的測試會注入提供者界線；即時雲端呼叫
則需另外檢查。

官方參考資料：

- [SDK 概觀](https://modelcontextprotocol.io/docs/sdk)
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk)
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [目前的規格](https://modelcontextprotocol.io/specification/2026-07-28/)

## 實作伺服器原語

<strong>資源</strong> 透過 URI 提供脈絡。列出資源或資源範本，
然後讀取特定 URI。Python 範例提供 `models://` 和一個
`greeting://{name}` 範本。若資料並非公開，存取資源時仍需要授權。
。

<strong>提示</strong> 提供可重複使用的訊息，供應用程式呈現給
模型。Python 的 `review_code` 提示會將提供的程式碼插入審查
要求；它不會執行程式碼，也不會自行進行審查。

<strong>工具</strong> 透過輸入結構描述提供可呼叫的操作。模型可以提出
呼叫，但執行、使用者核准及存取權限均由主機控制。請驗證
引數、授權所要求的操作，並在
失敗時傳回明確錯誤。僅靠結構描述驗證並不能授權操作。

請閱讀連結的原始碼，不要複製較舊的 `.tool(...)`、初始化，
或伺服器對用戶端的回呼片段。Node 範例使用模組化 SDK
註冊方式和新版的 `serveStdio` 進入點。Python 用戶端固定使用
該修訂版並明確傳送探索要求，以避免 SDK 的合成
固定探索快取。

## 測試通訊協定行為

新版通訊協定不使用 `initialize`,
`notifications/initialized`或 `Mcp-Session-Id`。每個要求都會帶有其
版本和用戶端中繼資料。伺服器會實作 `server/discover`、傳回
伺服器中繼資料，並拒絕不支援的修訂版。

測試會啟動真正的用戶端和伺服器。有些測試會透過 stdio 在
處理程序之間交換訊息；另一些則會將 HTTP 要求傳送至迴路位址，該位址
僅在你自己的電腦上使用。有些測試也會檢查原始訊息，
包括結果類型和快取中繼資料，而不只檢查 Inspector 格式化後的
顯示內容。

Node 共用測試套件會安裝兩種語言版本、建置 TypeScript，
並從 JavaScript 執行一次。Python 測試套件也會啟動分頁
和快取程式。請依照其 README 查看確切指令。

使用 stdio 的伺服器請勿將記錄輸出至 stdout。重試前先診斷失敗；
若寫入作業未使用應用程式操作索引鍵及調解機制，重試可能會
重複其副作用。操作索引鍵是應用程式用來識別同一寫入作業重試的
識別碼；伺服器必須檢查並記錄該索引鍵，這項保護才會生效。調解是指在
決定下一步之前，先確認寫入是否已生效。若要處理較大型的
清單，請參考
分頁 [練習](pagination/README.md).

## Inspector CLI 設定

Inspector 是可選用的工具，可用來向 MCP 伺服器傳送要求；
範例測試不需要使用它。請依照 [從原始碼建置的指示](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
建置 Inspector `2.18.0`，然後在 PowerShell 中設定 CLI 路徑：

```powershell
$env:INSPECTOR_CLI = $inspector
```

返回所選範例的目錄，並執行其文件所述的 CLI 指令。
請務必指定 `--protocol-era modern`：臨時指令的預設值是
舊版。 `--connect-timeout 15000` 的單位是毫秒。若要指定多個
`--tool-arg` 引數，請使用一個可接受變動數量引數的 `key=value` 選項。

這會建置 CLI，而非互動式網頁應用程式。僅使用
非敏感的範例資料，並在使用私人資料前檢查相依項目。

## 保護遠端部署

本機 stdio 範例仰賴受信任的處理程序啟動方式。將其置於
網路接聽程式後方，並不會自動加入驗證或授權。
使用 Streamable HTTP 時，每個要求都需要相符的 `Mcp-Method` ，且在
必要時，還需要 `Mcp-Name` 標頭。閘道必須保留本文和必要的
中繼資料、驗證或轉送適當的驗證挑戰，且
不得重新引入已移除的工作階段 ID 或舊版 `/sse` 流程。

Azure API Management 是閘道的其中一個範例。它可以套用原則並
限制要求速率，但伺服器仍須確認權杖是為其核發，且呼叫端有權執行所要求的操作。請勿將
用於其他資源的權杖直接轉送給下游服務。
。
請勿在記錄中保存憑證和敏感的要求本文。

本機範例通過後，請進行以下部署練習：

1. 選擇 HTTP 範例，並記錄其實際連接埠、端點和執行環境。
2. 封裝目前的原始碼，不要使用假定相容於通訊協定的舊版外部範本。
   請將密鑰存放在平台的密鑰儲存區。
3. 在開放公開存取之前，先設定 HTTPS 和授權。確認
   權杖是授予此伺服器的，且只具備
   呼叫端所需的權限。
4. 設定閘道要求/標頭處理和要求大小上限，
   執行時間及速率限制。
5. 使用真正的 SDK 用戶端，透過閘道驗證探索和獲准的操作。
   另外也要確認，缺少權杖、對象錯誤、權限不足
   以及互相衝突的/方法名稱標頭都會導致失敗。
6. 測試清理、憑證輪替及可觀測性，過程中不得記錄
   權杖或原始私人內容。

本機範例不會設定遠端部署、身分識別提供者
或閘道原則。公開服務之前，請分別驗證每一項設定。
佈建資源可能會產生費用；請使用測試訂閱，並清除
資源。

請參閱 [授權規格](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
和 [安全性課程](../02-Security/README.md) 後再進行部署。

## 練習

為你所屬領域的問題設計一個工作流程：

1. 找出三到四項實用操作及其所需權限。
2. 繪製主機、模型提供者、MCP 用戶端和伺服器之間的互動流程。
3. 使用可執行範例實際採用的 SDK 模式，實作一項操作。
4. 新增一個說明如何使用該操作的提示，但不得因此授予額外權限。
5. 測試成功執行、無效輸入、拒絕存取及重複要求。
6. 判斷哪些狀態需要明確的控制代碼、到期時間或操作索引鍵。

## 確認你是否理解

1. 工具、資源和提示有何不同？
2. 為什麼僅靠結構描述驗證，無法授權工具呼叫？
3. 用戶端必須如何處理分頁游標？

**解答:** 工具會執行操作，資源會提供脈絡，而
提示會提供可重複使用的訊息。授權會另外判斷呼叫端是否可以
執行該操作。將游標原樣傳回，直到
伺服器未再傳回下一個游標。

## 摘要與後續步驟

你已追蹤本機 MCP 操作，並思考網路
邊界發生變化時的差異。接著可進行 [分頁](pagination/README.md) 和
[快取](caching/README.md) 的專題選修練習，然後將所學應用於
最佳實務
[和](../08-BestPractices/README.md) 案例研究
[。若要深入探索其他選修內容，請參閱](../09-CaseStudy/README.md)進階主題
[。](../05-AdvancedTopics/README.md).

**上一課:** [部署 MCP 伺服器](../03-GettingStarted/09-deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->