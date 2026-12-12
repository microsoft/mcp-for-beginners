# 社群與貢獻

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **預估時間:** 20–40 分鐘，不含設定時間。
選擇性的 [CSV 實作練習](samples/python/README.md) 預估需要
45–90 分鐘，不含設定時間。

**開始之前:** 完成 [Module 05 進階主題](../05-AdvancedTopics/README.md),
，或視需要複習其中的課程。你應該了解 MCP 用戶端如何呼叫
伺服器的工具，並且能夠閱讀 Python 函式與 JSON。若要進行
選擇性的練習，你還需要終端機和 Python；範例 README
提供設定說明。

[![如何為 MCP 貢獻：工具、文件、程式碼等](../../../translated_images/zh-TW/07.1179f6de46ff196e.webp)](https://youtu.be/v1pvCYAWpRE)

選取圖片觀看課程。若影片中使用較舊的 SDK 語法或貢獻流程，請參考
下方版本化的原始資料。

## 概覽

透過文件、問題 (MCP) 回報、軟體開發套件
SDK (修正，以及獨立維護的) 伺服器，為 Model Context Protocol 貢獻。本課程結合社群指南與可執行的
逗號分隔值
CSV (這是一種表格資料的文字格式。)SDK 是協助你實作此通訊協定的程式庫。範例使用

Python SDK
與 CPython `mcp==2.3.0` 。其套件版本與 `3.13.17`通訊協定修訂版是不同的識別資訊。
學習目標

## 完成本課程後，你將能夠：

找到合適的 MCP 社群與貢獻管道。

- 區分規格變更與 SDK、伺服器方面的貢獻。
- 執行並探索自訂 MCP 工具。
- 準備附有可重現證據、範圍明確的貢獻。
- 說明如何分享伺服器，而不憑空捏造通訊協定層級的套件 API。
- MCP 社群生態系

## 通訊協定維護者、SDK 維護者、伺服器作者、整合服務提供者

和使用者會在不同的儲存庫中貢獻。請先參考專案的
貢獻指南，不要假設所有地方都適用同一套流程。
一個
問題 **描述問題或提案；而** 提取要求 **（ (PR)** ）則提出
具體變更，供他人審查。伺服器會提供稱為
<strong>工具</strong>, 的操作，而用戶端則代表其宿主請求這些操作。

### 官方管道與資源

- [MCP GitHub 組織](https://github.com/modelcontextprotocol)
- [MCP 文件](https://modelcontextprotocol.io/)
- [MCP 規格](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP 溝通管道](https://modelcontextprotocol.io/community/communication)
- [工作組與興趣小組](https://modelcontextprotocol.io/community/working-interest-groups)
- [參考伺服器](https://github.com/modelcontextprotocol/servers)
- [官方 SDK 概覽](https://modelcontextprotocol.io/docs/sdk)
- [MCP Registry](https://modelcontextprotocol.io/registry/about)

### 社群資源

由社群維護的目錄，例如
[Awesome MCP Servers](https://github.com/wong2/awesome-mcp-servers) 和
[PulseMCP](https://www.pulsemcp.com/) 可協助你探索專案。但它們並不能
證明伺服器安全、有人維護，或與你的宿主相容。
請檢視其原始碼、發行記錄、要求的權限，以及測試證據。
請使用官方溝通頁面尋找目前的討論管道，
不要依賴未經查證的邀請連結或標籤。

## 為 MCP 貢獻

### 選擇合適的貢獻方式

一份 <strong>結構描述</strong> 描述資料的結構。一個 <strong>回歸測試</strong> 可在問題再次出現時捕捉
先前觀察到的問題。

| 貢獻類型 | 應附上的證據 |
| --- | --- |
| 規格或結構描述 | 問題、修訂版、工作組討論、原型 |
| SDK 錯誤修正 | 確切版本、重現步驟、失敗的回歸測試 |
| 文件 | 有來源佐證的修正、連結、可執行範例 |
| 新工具或伺服器 | 版本、結構描述、限制、測試、安裝方式 |
| 社群支援 | 不含私人資料的重現細節 |

通訊協定變更請遵循規格貢獻指南；SDK 錯誤請使用受影響
SDK 的問題追蹤系統；文件修正則請遵循文件儲存庫的指南。
新伺服器可以放在自己的儲存庫中。

文件撰寫、問題分類、測試、指導與無障礙改善
也都是有價值的貢獻。請遵守各儲存庫的行為準則、
授權條款、貢獻要求，以及 AI 協助揭露政策。

### 規格貢獻流程

官方的 [貢獻指南](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md)
要求提供具體的實作證據，並指示提案須透過
[規格增強提案 (（) SEP）流程提出](https://modelcontextprotocol.io/community/sep-guidelines).
請先與相關工作組討論提案，再開始撰寫；將 SEP 提取要求標記為可供審查前，
須先取得贊助者支持。

截至查核日期，只有 `modelcontextprotocol` GitHub
組織的成員才能向規格儲存庫提交提取要求。
非成員應使用該儲存庫的問題範本或工作組，讓變更
進入考量。此限制並非適用於 SDK 或獨立伺服器
儲存庫的通則；請閱讀各自的指南。

### 設定目標儲存庫

若要處理規格，請遵循目前的
[設定說明](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md#getting-started).
使用其 `.nvmrc` (Node 版本) 與鎖定檔中的 (相依性版本)，不要使用無關 SDK 的
執行階段需求。下列指令碼名稱已對照
[`package.json` 核對。 `a9a4523`](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/a9a45238191648195b4ebff61afe88d9dfdc0a8b/package.json):

| 工作 | 上游指令碼 |
| --- | --- |
| 驗證 TypeScript 結構描述原始碼 | `npm run check:schema:ts` |
| 重新產生結構描述產物 | `npm run generate:schema` |
| 檢查文件 | `npm run check:docs` |
| 格式化原始碼與文件 | `npm run format` |
| 預覽文件 | `npm run serve:docs` |

本機 CSV 練習不會執行這些上游指令。部分指令需要
POSIX 相容的 Shell，例如 Bash；請參閱上游指南，了解你的
環境。請勿手動編輯產生的結構描述產物。

## 貢獻練習：本機 CSV 伺服器

MCP 工具是伺服器提供的操作，不是通訊協定定義的
「標準程式庫」子類別。這份由課程編寫的範例使用
官方 Python SDK 的 `MCPServer` 與 `@mcp.tool()` API。

開啟 [可執行範例與設定說明](samples/python/README.md).
這項練習是選擇性的：你可以閱讀貢獻指南，然後
直接前往 Module 07，不必安裝任何內容。此範例透過標準
輸入與輸出 (（stdio）)通道，在本機程序之間通訊。
完整來源如下：

- [伺服器](../../../06-CommunityContributions/samples/python/csv_server.py)：摘要 CSV、依
  字面子字串篩選列，或將列轉換為 JSON 相容的記錄。
- [用戶端](../../../06-CommunityContributions/samples/python/client.py)：透過 stdio 啟動伺服器、傳送
  探索請求、列出其工具，並測試每項操作。
- [測試](../../../06-CommunityContributions/samples/python/test_csv_server.py)：驗證 CSV 行為、輸入限制、可見的失敗情況，以及實際的通訊協定請求。
  本練習只接受 CSV 文字。它不會擷取 URL、讀取本機檔案、

載入模型，也不需要 pandas。輸入限制為 16,384 位元組的 UTF-8
（
(字元編碼)）、100 筆資料列與 32 欄。它會拒絕
重複或空白的標頭，以及欄數不一致的列。CSV 值仍維持
字串：轉換不會推斷
數值型別、執行公式或修改檔案。

### 貢獻錯誤修正

假設 CSV 篩選器錯誤地將使用者的搜尋值視為正規
運算式。這樣一來，字面上的 `.` 就會符合幾乎每一列，而不是只符合一個
句點。範例中的
[`test_literal_filter`](../../../06-CommunityContributions/samples/python/test_csv_server.py) 會透過真正的工具呼叫呈現預期的
行為。這是課程練習，並非聲稱
官方 SDK 中存在這項錯誤。

若要為現有專案貢獻：

1. 針對確切版本重現回報的行為。
2. 新增範圍明確的回歸測試，確認修正前測試會失敗。
3. 採用最小幅度的修正，並執行專案規定的檢查。
4. 在提取要求中說明原因、預期行為與觀察結果。

### 擴充工具

選擇一項增強功能，例如選取部分欄位。定義
輸入/／輸出契約、保留既有的限制、拒絕未知欄位，
並在變更實作前新增實際的用戶端測試。尚未實作的操作，
不可回傳成功訊息。

伺服器已實作摘要、篩選與轉換功能。transform
操作刻意未列入宣告；新增此操作是擴充工作，
而不是藏在成功回應背後的未完成路徑。

### 了解目前的通訊協定行為

MCP `2026-07-28` 會在每個請求中傳遞版本、身分與功能；
它不使用初始化交握或 MCP 工作階段 ID。請參閱
[版本管理與相容性](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

範例用戶端會提出 `server/discover` 請求，詢問伺服器支援哪些通訊協定
版本與功能。它會驗證回覆並選擇目標修訂版。固定版本的 Python 用戶端原本
也可以使用本機建立的探索結果，因此明確提出請求是為了檢查實際伺服器。接著它會
列出工具，並透過 stdio 進行實際呼叫。
SDK 會根據註記函式簽章產生並驗證工具的輸入結構描述

（ (也就是
可接受引數的描述）。應用程式) 驗證仍會強制執行 UTF-8 位元組數與資料列數限制。
無效的 CSV 會回傳錯誤工具結果，不會捏造資料，也不會回傳成功的
空回應。測試也會檢查是否拒絕不支援的通訊協定修訂版。
建立並分享 MCP 伺服器

## 使用官方 SDK

### SDK

概覽 [提供各語言的](https://modelcontextprotocol.io/docs/sdk) 實作與支援程度連結。若使用其他語言，請參考
其目前的範例與套件清單，不要把 Python
類別名稱直接翻譯成猜測出來的 API。
本模組的可執行範例使用 Python。若使用其他語言，請遵循其

SDK 貢獻指南，並在發佈前確認所選版本。
分享程式碼與安裝說明

### 分享伺服器儲存庫時，應包含授權條款、固定版本的相依性、可執行的

原始碼、測試與 README。請說明其傳輸方式、支援的通訊協定
修訂版、輸入
／輸出結構描述、錯誤情況、權限與資源限制。/區分本機 stdio 程序與遠端服務。
若要散佈 Python 套件，請遵循

Python Packaging User Guide
[。使用目前的](https://packaging.python.org/en/latest/tutorials/packaging-projects/).
工作流程，並在乾淨的環境中測試安裝建置好的 `pyproject.toml` 成品。不要假設匯入虛構的
或
`mcp_tools` 套件就能實作 MCP SDK。此處使用的官方 SDK `mcp_server` 相依套件是
。 `mcp`.

本練習不會發佈套件、提交 Registry 項目，也不會部署
遠端服務。發佈需要你自己的套件識別資訊、憑證，
以及發行審查。絕不可將憑證放進原始碼或記錄檔。

### 使用現有的 MCP Registry

官方的 [MCP Registry](https://modelcontextprotocol.io/registry/about)
已提供伺服器中繼資料探索功能。它會指向套件或遠端
伺服器；它不是套件主機，也不是個別工具呼叫的登錄處。
目前文件將其標示為預覽版，因此提交中繼資料前，請先查看最新的結構描述與
[發佈指南](https://modelcontextprotocol.io/registry/quickstart)
。

若是社群專案，可以考慮改善文件，或依照其文件化 API 建立
唯讀目錄。不要把記憶體內的 CRUD 示範誤當成正式環境的 Registry。發佈與刪除需要
身分驗證、授權、持久性儲存、濫用防護，以及
負責營運的人員。Registry 項目不能取代伺服器審查。
實驗：探索不等於信任

### 探索不等於信任

[45–60 分鐘，](discover-vs-trust/README.md) (另加 15 分鐘的選修內容
會比較 Registry 項目、Server) Card，
以及 `server/discover`。你會依據固定版本的結構描述及套件中繼資料驗證本機 `tools/list`，並固定工具定義，讓描述變更時必須重新核准，同時將探索與 `server.json`
權限分開。
extensions 比較
會標示 Skills、Server Cards 與 Events 已公布的生命週期階段。 [不會向實際的 Registry 發佈任何內容。](discover-vs-trust/extensions-comparison.md)
協作與分享的最佳做法
讓提取要求保持聚焦，並以建設性的方式回應審查意見。實用的

## 審查會檢查：

清晰度
其他貢獻者能否安裝並了解此範例？

- **正確性:** 測試是否涵蓋實際的通訊協定行為與失敗路徑？
- **相容性:** 是否明確說明 SDK、執行階段與通訊協定修訂版？
- **權限:** 資料存取、外部呼叫與副作用是否清楚說明？
- **完整性:** 是否記錄相依性、限制與指令？
- **請依照目標專案的安全政策私下回報安全疑慮。不要在公開問題或:** 提取要求中張貼未公開的細節、權杖、私人 CSV 資料或敏感的

重現記錄。
重點摘要
選擇正確的儲存庫，並遵循其目前的貢獻流程。

## 使用官方 SDK API，並如實說明課程範例的性質。

- 透過實際傳輸方式測試成功操作與失敗情況。
- 提供可重現的證據，而不是宣稱未執行的範例可以運作。
- 區分套件散佈、伺服器探索與工具呼叫。
- 檢查你是否理解內容
- （保留）

## （保留）

1. 伺服器針對字面值篩選條件傳回了錯誤的資料列。你會在哪裡回報
   這個問題？哪些證據有助於維護者重現問題？
2. 為什麼登錄清單不能證明伺服器可以安全執行？
3. 為什麼範例會明確要求 `server/discover`?

<details>
<summary>建議答案</summary>

1. 請使用該伺服器的問題追蹤系統，並附上其版本、簡短且不含敏感資訊的
   輸入、預期結果、實際結果，以及重現步驟。
2. 清單描述的是伺服器；它不會獨立驗證伺服器的程式碼、
   權限、維護狀況或相容性。
3. 此要求會檢查實際伺服器所宣告的版本和功能，
   而不是依賴用戶端在本機建立的探索結果。

</details>

你可以執行 [選用的 CSV 練習](samples/python/README.md)來練習，接著
試試看在 [擴充工具](#extend-the-tool)中的改進功能。如果你分享
變更，請遵循目標專案的貢獻政策。

## 其他資源

- [Python SDK `v2.3.0` 原始碼](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Python SDK 貢獻指南](https://github.com/modelcontextprotocol/python-sdk/blob/main/CONTRIBUTING.md)
- [MCP 社群專案](https://github.com/topics/model-context-protocol)

## 接下來呢？

上一頁： [進階主題](../05-AdvancedTopics/README.md) |
選用練習： [本機 CSV 範例](samples/python/README.md) |
下一頁： [早期採用的經驗](../07-LessonsfromEarlyAdoption/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->