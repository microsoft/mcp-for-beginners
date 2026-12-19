# 社群與貢獻

本課程適用於 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **預估時間:** 20–40 分鐘，不含環境設定。
選擇性的 [CSV 實作練習](samples/python/README.md) 預估需要
45–90 分鐘，不含環境設定。

**開始之前:** 請先完成 [模組 05：進階主題](../05-AdvancedTopics/README.md),
，或視需要複習其中的課程。你應該了解 MCP 用戶端如何呼叫
伺服器的工具，並能自在地閱讀 Python 函式和 JSON。若要進行
選擇性練習，你還需要終端機和 Python；範例 README
提供環境設定說明。

[![如何為 MCP 貢獻：工具、文件、程式碼等](../../../translated_images/zh-TW/07.1179f6de46ff196e.webp)](https://youtu.be/v1pvCYAWpRE)

選取圖片即可觀看課程。若影片使用較舊的 SDK 語法或貢獻流程，請參閱
下方標示版本的原始資料。

## 概覽

透過文件、問題回報和軟體開發套件 (MCP) ，以及 SDK
修正和獨立維護的 (SDK) 伺服器，為 Model Context Protocol 做出貢獻。本課程結合社群指南與可執行的工具，介紹
伺服器。本課程也將社群指南與可執行的逗號分隔值工具搭配介紹。
逗號分隔值 (CSV)，這是一種表格資料的文字格式。

SDK 是協助你實作通訊協定的程式庫。本範例使用
Python SDK `mcp==2.3.0` 和 CPython `3.13.17`。其套件版本與
通訊協定修訂版是不同的識別資訊。

## 學習目標

完成本課程後，你將能夠：

- 找到適當的 MCP 社群和貢獻管道。
- 區分規格變更與 SDK 和伺服器的貢獻。
- 執行並探索自訂 MCP 工具。
- 準備附有可重現證據且聚焦明確的貢獻。
- 說明如何分享伺服器，而不憑空杜撰通訊協定層級的套件 API。

## MCP 社群生態系

通訊協定維護者、SDK 維護者、伺服器作者、整合服務提供者
和使用者會在不同的儲存庫中做出貢獻。請先查閱專案的
貢獻指南，不要假設所有地方都採用相同流程。
一則 <strong>問題</strong> 描述問題或提案；而 **提取要求 (PR)** 則提出
一項供他人審查的具體變更。伺服器會公開稱為
<strong>工具</strong>, 的操作，而用戶端會代表其宿主要求執行這些操作。

### 官方管道與資源

- [MCP GitHub 組織](https://github.com/modelcontextprotocol)
- [MCP 文件](https://modelcontextprotocol.io/)
- [MCP 規格](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP 聯絡管道](https://modelcontextprotocol.io/community/communication)
- [工作小組與興趣小組](https://modelcontextprotocol.io/community/working-interest-groups)
- [參考伺服器](https://github.com/modelcontextprotocol/servers)
- [官方 SDK 概覽](https://modelcontextprotocol.io/docs/sdk)
- [MCP Registry](https://modelcontextprotocol.io/registry/about)

### 社群資源

由社群維護的目錄，例如
[Awesome MCP Servers](https://github.com/wong2/awesome-mcp-servers) 和
[PulseMCP](https://www.pulsemcp.com/) 可協助你探索專案。它們並不能
證明伺服器安全、有人維護，或與你的宿主相容。
請檢視其原始碼、發行紀錄、要求的權限和測試證據。
請透過官方聯絡頁面尋找最新的討論管道，
而不要依賴未經查證的邀請連結或標籤。

## 為 MCP 做出貢獻

### 選擇合適的貢獻方式

「 <strong>結構描述</strong> 」描述資料的結構。「 <strong>回歸測試</strong> 」則會在
先前觀察到的問題再次出現時加以捕捉。

| 貢獻類型 | 應提供的證據 |
| --- | --- |
| 規格或結構描述 | 問題、修訂版、工作小組討論、原型 |
| SDK 錯誤修正 | 確切版本、重現步驟、失敗的回歸測試 |
| 文件 | 有來源支持的修正、連結、可執行範例 |
| 新工具或伺服器 | 版本、結構描述、限制、測試、安裝方式 |
| 社群支援 | 不含私人資料的重現細節 |

通訊協定變更請遵循規格貢獻指南；SDK 錯誤請提交至受影響
SDK 的問題追蹤系統；文件修正則請遵循文件儲存庫的指南。
新伺服器可以放在各自的儲存庫中。

文件撰寫、問題分類、測試、指導和無障礙改善
也都是有價值的貢獻。請遵循各儲存庫的行為準則、
授權、貢獻要求，以及 AI 協助揭露政策。

### 規格貢獻流程

「 [官方貢獻指南](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md)
」要求提供具體的實作證據，並指引提案透過
[規格增強提案 (SEP) 流程提出](https://modelcontextprotocol.io/community/sep-guidelines).
請先與相關工作小組討論提案，並在將 SEP 提取要求標示為可供審查之前，
取得提案贊助者。

截至查核日期，只有 `modelcontextprotocol` GitHub
組織成員可以向規格儲存庫提交提取要求。
非組織成員應使用該儲存庫的問題範本或工作小組管道，讓變更
獲得審議。這項限制並非適用於 SDK 或獨立
伺服器儲存庫的通則；請查閱各自的指南。

### 設定目標儲存庫

若要處理規格，請遵循目前的
[設定說明](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md#getting-started).
使用其中指定的 `.nvmrc` (Node 版本) 和鎖定檔中的 (相依套件版本)，不要使用無關 SDK 的
執行階段需求。以下指令碼名稱已根據
[`package.json` 查核 `a9a4523`](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/a9a45238191648195b4ebff61afe88d9dfdc0a8b/package.json):

| 工作 | 上游指令碼 |
| --- | --- |
| 驗證 TypeScript 結構描述原始檔 | `npm run check:schema:ts` |
| 重新產生結構描述產物 | `npm run generate:schema` |
| 檢查文件 | `npm run check:docs` |
| 格式化原始碼和文件 | `npm run format` |
| 預覽文件 | `npm run serve:docs` |

本機 CSV 練習不會執行這些上游指令。有些指令需要
與 POSIX 相容的 Shell，例如 Bash；請參閱上游指南，了解你的
環境。請勿手動編輯產生的結構描述產物。

## 貢獻練習：本機 CSV 伺服器

MCP 工具是伺服器公開的一項操作，而不是繼承自通訊協定所定義的
「標準程式庫」的子類別。本課程編寫的範例使用
官方 Python SDK 的 `MCPServer` 與 `@mcp.tool()` API。

開啟 [可執行範例與環境設定說明](samples/python/README.md).
此練習為選擇性內容：你可以閱讀貢獻指南，並直接繼續
模組 07，而不必安裝任何項目。它透過標準
輸入與輸出 (stdio)（本機程序間的通訊管道）進行通訊。
完整原始碼如下：

- [伺服器](../../../06-CommunityContributions/samples/python/csv_server.py)：摘要 CSV、依照
  字面子字串篩選列，或將列轉換為與 JSON 相容的記錄。
- [用戶端](../../../06-CommunityContributions/samples/python/client.py)：透過 stdio 啟動伺服器、傳送
  探索請求、列出工具，並測試每項操作。
- [測試](../../../06-CommunityContributions/samples/python/test_csv_server.py)：驗證 CSV 行為、輸入限制、可見的錯誤，以及實際的通訊協定請求。
  輸入限制、可見的錯誤，以及實際的通訊協定請求。

此練習只接受 CSV 文字。它不會擷取 URL、讀取本機檔案、
載入模型，也不需要 pandas。輸入上限為 16,384 位元組的 UTF-8
(字元編碼)、100 筆資料列和 32 欄。它會拒絕
重複或空白的標頭，以及欄數不一致的資料列。CSV 值會維持
字串：轉換不會推斷
數值型別、執行公式或修改檔案。

### 貢獻錯誤修正

假設 CSV 篩選器錯把使用者的搜尋值當成正規
表示式處理。字面上的 `.` 就會因此比對幾乎所有資料列，而不是只比對一個
句點。範例中的
[`test_literal_filter`](../../../06-CommunityContributions/samples/python/test_csv_server.py) 會透過實際工具呼叫
呈現預期行為。這是課程練習，並非聲稱
官方 SDK 存在此錯誤。

若要為現有專案做出貢獻：

1. 針對確切版本重現回報的行為。
2. 新增聚焦明確的回歸測試，確認修正前測試會失敗。
3. 採取最小幅度的修正，並執行專案規定的檢查。
4. 在 PR 中說明原因、預期行為和觀察結果。

### 擴充工具

選擇一項改進，例如挑選部分欄位。定義
輸入/輸出契約，維持現有的限制，拒絕未知欄位，
並在修改實作之前新增真正的用戶端測試。尚未實作的操作，
不要回傳成功訊息。

伺服器已實作摘要、篩選和轉換功能。它刻意未公開轉換
操作；新增此操作屬於擴充工作，
而不是藏在成功回應後面尚未完成的功能。

### 了解目前的通訊協定行為

MCP `2026-07-28` 會在每個請求中傳遞版本、身分和功能；
它不會使用初始化交握或 MCP 工作階段 ID。請參閱
[版本控制與相容性](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

範例用戶端會送出 `server/discover` 請求，詢問伺服器支援哪些通訊協定
版本和功能。它會驗證回覆並選擇目標修訂版。已釘選版本的 Python 用戶端原本也可以使用本機建立的
探索結果，因此明確送出請求可檢查實際伺服器。接著它會
列出工具，並透過 stdio 進行實際呼叫。
列出工具，並透過 stdio 進行實際呼叫。

SDK 會根據工具的函式型別註記 (（描述
可接受的引數）產生並驗證輸入結構描述。應用程式) 仍會進行驗證，確保 UTF-8 位元組數和資料列數符合限制。
仍會進行驗證，確保 UTF-8 位元組數和資料列數符合限制。
無效的 CSV 會回傳錯誤工具結果，而非捏造資料或成功的
空白回應。測試也會檢查是否拒絕不支援的通訊協定修訂版。

## 建立並分享 MCP 伺服器

### 使用官方 SDK

「 [SDK 概覽](https://modelcontextprotocol.io/docs/sdk) 」連結至各種語言的
實作及其支援程度。若要使用其他語言，請參考
該語言目前的範例和套件清單，不要把 Python
類別名稱翻譯成臆測的 API。

本模組的可執行範例使用 Python。若要使用其他語言，請遵循其
SDK 貢獻指南，並在發布前確認所選版本。

### 分享程式碼與安裝說明

分享伺服器儲存庫時，應附上授權、釘選的相依套件、可執行的
原始碼、測試和 README。請說明其傳輸方式、支援的通訊協定
修訂版、輸入/與輸出結構描述、錯誤情況、權限和資源限制。
區分本機 stdio 程序和遠端服務。

若要發佈 Python 套件，請遵循
[Python Packaging User Guide](https://packaging.python.org/en/latest/tutorials/packaging-projects/).
使用其中現行的 `pyproject.toml` 工作流程，並在乾淨的環境中測試安裝建置好的
產物。不要假設匯入虛構的
`mcp_tools` 或 `mcp_server` 套件就能實作 MCP SDK。此處使用的官方 SDK
相依套件是 `mcp`.

此練習不會發佈套件、提交 Registry 清單，也不會部署
遠端服務。發布需要你自己的套件識別資訊、憑證
和發行審查。絕不可將憑證放入原始碼或記錄檔。

### 使用現有的 MCP Registry

「 [官方 MCP Registry](https://modelcontextprotocol.io/registry/about)
」已提供伺服器中繼資料探索功能。它會指向套件或遠端
伺服器；它不是套件託管平台，也不是個別工具呼叫的登錄中心。
目前文件將它標示為預覽版，因此提交中繼資料之前，請先查閱目前的結構描述和
[發布指南](https://modelcontextprotocol.io/registry/quickstart)
。

若要參與社群專案，可以考慮改善文件，或依照其文件化 API 建立
唯讀目錄。不要把記憶體內的 CRUD 示範誤認為正式環境的 Registry。發布和刪除都需要身分
驗證、授權、持久化儲存、濫用防護，以及
營運負責人。Registry 清單不能取代伺服器審查。
營運負責人。Registry 清單不能取代伺服器審查。

### 實驗：探索不等於信任

[探索不等於信任](discover-vs-trust/README.md) (45–60 分鐘，
另有 15 分鐘的選修內容) 比較 Registry 清單、Server
Card， `server/discover`和 `tools/list`。你會依據釘選的結構描述及套件中繼資料驗證本機 `server.json`
項目，釘選工具定義，確保描述變更時必須重新核准，並將探索與
權限分開。
「 [擴充功能比較](discover-vs-trust/extensions-comparison.md)
」會標示 Skills、Server Cards 和 Events 已發布的生命週期階段。
不會將任何內容發布到真實的 Registry。

## 協作與分享最佳實務

讓提取要求聚焦明確，並以建設性的方式回應審查意見。有效的
審查會檢查：

- **清晰度:** 其他貢獻者是否能安裝並了解此範例？
- **正確性:** 測試是否涵蓋實際通訊協定行為和錯誤路徑？
- **相容性:** 是否明確指出 SDK、執行階段和通訊協定修訂版？
- **權限:** 資料存取、外部呼叫和副作用是否清楚說明？
- **完整性:** 是否有文件說明相依套件、限制和指令？

請依照目標專案的安全政策，私下回報安全疑慮。不要在公開問題或 PR 中張貼
未公開的細節、權杖、私人 CSV 資料或敏感的
重現記錄。

## 重點整理

- 選擇正確的儲存庫，並遵循其最新的貢獻流程。
- 使用官方 SDK API，並如實說明課程範例的性質。
- 透過實際傳輸方式測試成功操作和錯誤情況。
- 提供可重現的證據，而非宣稱未執行的範例可正常運作。
- 區分套件發佈、伺服器探索和工具呼叫。

## 確認你是否理解

1. 伺服器對字面值篩選條件傳回了錯誤的資料列。你會在哪裡回報
   這個問題？哪些證據有助於維護者重現問題？
2. 為什麼登錄清單不能證明伺服器執行起來是安全的？
3. 為什麼範例會明確要求 `server/discover`?

<details>
<summary>建議答案</summary>

1. 請在該伺服器的問題追蹤器回報，並附上伺服器版本、一份不含敏感資訊的精簡
   輸入、預期結果、實際結果，以及重現步驟。
2. 清單只描述伺服器，並未獨立驗證其程式碼、
   權限、維護狀況或相容性。
3. 此請求會檢查實際伺服器宣告支援的版本與功能，
   而不是依賴用戶端在本機建立的探索結果。

</details>

想要練習的話，請執行 [選用的 CSV 練習](samples/python/README.md)，接著
再試著完成 [擴充工具](#extend-the-tool)。如果你分享
變更，請遵循目標專案的貢獻政策。

## 其他資源

- [Python SDK `v2.3.0` 原始碼](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Python SDK 貢獻指南](https://github.com/modelcontextprotocol/python-sdk/blob/main/CONTRIBUTING.md)
- [MCP 社群專案](https://github.com/topics/model-context-protocol)

## 接下來

上一頁： [進階主題](../05-AdvancedTopics/README.md) |
選用練習： [本機 CSV 範例](samples/python/README.md) |
下一頁： [早期採用的經驗](../07-LessonsfromEarlyAdoption/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->