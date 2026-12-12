# 實作應用

[![建置、測試及部署 MCP 應用程式](../../../translated_images/zh-TW/05.64bea204e25ca891.webp)](https://youtu.be/vCN9-mKBDfQ)

影片若使用較舊的 SDK 語法，請參照下方有版本控管的原始碼。

本章將 MCP 概念轉化為可運作的工具、資源、提示及
用戶端。請先從本機範例開始，測試其通訊協定行為，接著
再考慮遠端部署所需的其他控管措施。

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **預估練習時間:** 60–120 分鐘，
不含環境設定、下載及雲端資源佈建時間。

## 開始之前

請先完成 [測試](../03-GettingStarted/08-testing/README.md) 及
[部署](../03-GettingStarted/09-deployment/README.md) 課程。
你應該能夠執行本機伺服器、使用用戶端呼叫工具，並
說明遠端存取為何需要驗證與授權。選擇
一種你看得懂的語言即可；不需要安裝所有執行環境。

「 **SDK** (軟體開發套件) 是一組用來建置軟體的程式庫
。」 **stdio** (標準輸入/輸出) 可讓用戶端與其啟動的程序交換訊息。
「 <strong>快取</strong> 會儲存結果以供日後重複使用；
快取中繼資料會告知用戶端是否可以重複使用，以及可重複使用多久。
**「閘道** 位於用戶端與伺服器之間，可檢查或轉送網路
要求。」

## 學習目標

完成本課程後，你將能夠：

- 使用官方 SDK 實作 MCP 功能。
- 對實際的用戶端與伺服器互動進行偵錯及測試。
- 建置可重複使用的工具、資源及提示。
- 設計可組合多項工具的工作流程。
- 說明分頁、失敗處理及遠端部署的界線。

## 練習：選擇一個範例

1. 選擇一列，並依照其中的設定及測試說明操作。如果你想同時了解伺服器與用戶端，Python 是很
   好的入門選擇。
2. 找出一項已註冊的工具，並追蹤其輸入如何透過用戶端呼叫
   傳遞並取得結果。接著，找出該範例若有提供的資源或提示。
3. 在範例的測試中執行一次無效輸入檢查。判斷該
   失敗屬於驗證錯誤、工具錯誤，還是連線問題。
4. 完成後，回到下方的練習及知識檢核。

範例 README 使用 PowerShell 命令；請在指定的
目錄中執行。設定方式及相依項目會因語言而異。

| 範例 | SDK 目標 | 執行環境目標 | 重點 |
| --- | --- | --- | --- |
| [C#](samples/csharp/README.md) | `ModelContextProtocol` `2.4.1` | .NET SDK `10.0.404` | HTTP 伺服器與本機 Aspire 協調 |
| [Java](samples/java/containerapp/README.md) | Java SDK `2.2.0`、Spring AI `2.1.0` | JDK `25.0.5.1+2`、Maven `3.9.16` | Spring 整合與提供者界線 |
| [JavaScript](samples/javascript/README.md) | 模組化伺服器/用戶端 `2.4.0` | Node.js `26.14.0` | 完成工具、資源範本、事件 |
| [TypeScript](samples/typescript/README.md) | 模組化伺服器/用戶端 `2.4.0` | Node.js `26.14.0` | 具型別的對應版本與共用通訊協定測試 |
| [Python](samples/python/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | 工具、資源、提示、完整用戶端 |
| [分頁](pagination/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | 有界目錄頁面與經驗證的游標 |
| [快取](caching/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | `ttlMs` 及 `cacheScope` 提示、快取模式、共用儲存區 |

這些是驗證目標，並不保證每個外部主機或
服務都支援此修訂版本。SDK 發行版本與通訊協定修訂版本
使用不同的版本號。請依照各範例本身的設定及驗證資料操作。

Node 和 Python 的完成工具使用 `demo-model` 及模擬回應。
它們不會呼叫提供者，也無法證明實際模型的品質、延遲或權杖
用量。適用的測試會在提供者界線注入測試資料；即時雲端呼叫
則需另行檢查。

官方參考資料：

- [SDK 概覽](https://modelcontextprotocol.io/docs/sdk)
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk)
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [目前規格](https://modelcontextprotocol.io/specification/2026-07-28/)

## 實作伺服器原語

<strong>資源</strong> 會透過 URI 提供脈絡。列出資源或資源範本，
然後讀取特定 URI。Python 範例提供 `models://` 及一個
`greeting://{name}` 範本。若資源資料並非公開，存取時仍需
授權。

<strong>提示</strong> 提供可重複使用的訊息，供應用程式呈現給
模型。Python 的 `review_code` 提示會將提供的程式碼插入審查
要求；它不會執行程式碼，也不會自行進行審查。

<strong>工具</strong> 提供具有輸入結構描述的可呼叫作業。模型可以提出
呼叫，但執行、使用者核准及存取權限皆由主機控制。請驗證
引數、授權所要求的作業，並在
失敗時回傳明確錯誤。僅進行結構描述驗證並不等於授權動作。

請閱讀連結的原始碼，不要複製較舊的 `.tool(...)`、初始化，
或伺服器對用戶端回呼片段。Node 範例使用模組化 SDK
註冊方式及現代化的 `serveStdio` 進入點。Python 用戶端會固定
修訂版本並明確傳送探索請求，以避開其 SDK 合成的
固定探索快取。

## 測試通訊協定行為

現代通訊協定不使用 `initialize`,
`notifications/initialized`或 `Mcp-Session-Id`。每個要求都會帶有其
版本及用戶端中繼資料。伺服器會實作 `server/discover`、回傳
伺服器中繼資料，並拒絕不支援的修訂版本。

測試會啟動實際的用戶端與伺服器。有些測試會透過 stdio 在
程序之間交換訊息；其他測試則會向迴圈位址傳送 HTTP 要求，該位址
僅在你的電腦上使用。有些測試也會檢查原始訊息，
包括結果類型及快取中繼資料，而不只是 Inspector 格式化後的
顯示內容。

Node 共用測試套件會安裝兩種語言版本、建置 TypeScript，
並從 JavaScript 執行一次。Python 測試套件也會啟動分頁
及快取程式。確切命令請參閱各自的 README。

stdio 伺服器請勿將記錄寫入 stdout。重試前先診斷失敗；
若沒有應用程式作業金鑰及調和機制就重試寫入，可能會
重複執行其副作用。作業金鑰是應用程式用來識別同一寫入重試的
識別碼；伺服器必須檢查並記錄它，才能提供此保護。
調和是指在決定下一步之前，先確認
寫入是否已生效。若要處理較大的
清單，請完成 [分頁練習](pagination/README.md).

## Inspector CLI 設定

Inspector 是用來向 MCP 伺服器傳送要求的選用工具；
範例測試不需要它。請依照 [從原始碼建置的說明](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
建置 Inspector `2.18.0`，然後在 PowerShell 設定 CLI 路徑：

```powershell
$env:INSPECTOR_CLI = $inspector
```

返回所選範例的目錄，並執行文件所列的 CLI 命令。
務必指定 `--protocol-era modern`：否則臨時命令預設會使用
舊版。 `--connect-timeout 15000` 會以毫秒為單位。若要提供多個
`--tool-arg` 引數，請使用一個可接受變動數量引數的 `key=value` 選項。

這會建置 CLI，而非互動式網頁應用程式。請僅使用
非敏感的範例資料，並在使用私人資料前檢查相依項目。

## 保護遠端部署

本機 stdio 範例仰賴受信任的程序啟動方式。將其置於
網路監聽器之後，不會自動加入驗證或授權。
對於 Streamable HTTP，每個要求都需要相符的 `Mcp-Method` ，並在
需要時提供 `Mcp-Name` 標頭。閘道必須保留本文及必要的
中繼資料、驗證或轉送適當的驗證挑戰，且
不得重新引入已移除的工作階段 ID 或舊版 `/sse` 流程。

Azure API Management 是閘道的一個例子。它可以套用原則並
限制要求速率，但伺服器仍必須確認權杖是為其核發，
且呼叫者有權執行所要求的作業。請勿將原本供其他資源使用的
權杖直接傳遞給下游服務。
請從記錄中移除憑證及敏感的要求本文。

本機範例通過後，請進行以下部署練習：

1. 選擇 HTTP 範例，並記錄其實際連接埠、端點及執行環境。
2. 封裝目前的原始碼，不要假設舊版外部範本
   與通訊協定相容。請將密鑰存放在平台的密鑰儲存區。
3. 在開放公開存取前，先設定 HTTPS 及授權。確認
   權杖的對象是此伺服器，且只授予
   呼叫者所需的權限。
4. 設定閘道要求/標頭處理及有界的要求大小，
   執行時間及速率。
5. 使用真正的 SDK 用戶端，透過
   閘道驗證探索及允許的作業。也要確認缺少權杖、對象錯誤、權限不足
   及互相衝突的方法/名稱標頭都會導致失敗。
6. 測試清理、憑證輪替及可觀測性，期間不得記錄
   權杖或原始私人內容。

本機範例不會設定遠端部署、身分提供者
或閘道原則。公開服務前，請分別驗證各項設定。
佈建資源可能產生費用；請使用測試訂用帳戶並清除
資源。

請參閱 [授權規格](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
及 [安全性課程](../02-Security/README.md) 再進行部署。

## 練習

為你的領域中的問題設計工作流程：

1. 找出三或四項實用作業及其所需權限。
2. 繪製主機、模型提供者、MCP 用戶端及伺服器之間的互動方式。
3. 使用可執行範例中實際採用的 SDK 模式實作一項作業。
4. 加入一項提示，說明如何使用它，但不要授予額外權限。
5. 測試成功執行、無效輸入、拒絕及重複要求。
6. 決定哪些狀態需要明確的控制代碼、到期時間或作業金鑰。

## 檢查你是否理解

1. 工具、資源及提示有何不同？
2. 為什麼僅進行結構描述驗證並不足以授權工具呼叫？
3. 用戶端必須如何處理分頁游標？

**解答:** 工具會執行作業，資源會提供脈絡，而
提示會提供可重複使用的訊息。授權則會另外判斷呼叫者是否有權
執行該作業。將游標原樣傳回，直到伺服器不再回傳下一個游標。
。

## 摘要與後續步驟

你已追蹤一項本機 MCP 作業，並思考網路
邊界上的變化。接著完成 [分頁](pagination/README.md) 及
[快取](caching/README.md) 的專題選修練習，然後將所學應用於
你已學會的
[最佳做法](../08-BestPractices/README.md) 及
[案例研究](../09-CaseStudy/README.md)。若想深入探索選修內容，請參閱
[進階主題](../05-AdvancedTopics/README.md).

**上一課:** [部署 MCP 伺服器](../03-GettingStarted/09-deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->