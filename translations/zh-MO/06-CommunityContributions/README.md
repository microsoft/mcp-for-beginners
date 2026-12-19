# 社群與貢獻

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **預計時間:** 20–40 分鐘，不包括設定時間。
可選的 [CSV 實作練習](samples/python/README.md) 預計需要
45–90 分鐘，不包括設定時間。

**開始前:** 完成 [Module 05 進階主題](../05-AdvancedTopics/README.md),
，或按需要複習相關課程。你應了解 MCP 用戶端如何呼叫
伺服器的工具，並能閱讀 Python 函式和 JSON。要進行可選練習，你亦需要終端機和 Python；範例 README
提供設定指引。
。

[![如何為 MCP 作出貢獻：工具、文件、程式碼及更多](../../../translated_images/zh-MO/07.1179f6de46ff196e.webp)](https://youtu.be/v1pvCYAWpRE)

選取圖片以觀看課程。若影片展示的是較舊的 SDK 語法或貢獻程序，請使用以下
版本化來源。

## 概覽

透過文件、問題 (MCP) 回報、軟件開發套件
SDK (修正，以及由社群獨立維護的) 伺服器，為 Model Context Protocol 作出貢獻。本課程將社群指引與可執行的
工具結合，該工具可處理逗號分隔值
CSV (，一種表格式文字格式。)。

SDK 是協助你實作協定的程式庫。範例使用
Python SDK `mcp==2.3.0` 及 CPython `3.13.17`。其套件版本與
協定修訂版本是不同的識別資料。

## 學習目標

完成本課程後，你將能夠：

- 找到合適的 MCP 社群及貢獻渠道。
- 分辨規格變更與 SDK 和伺服器貢獻。
- 執行及探索自訂 MCP 工具。
- 準備具體且附有可重現證據的貢獻。
- 說明如何分享伺服器，而不虛構協定層級的套件 API。

## MCP 社群生態系統

協定維護者、SDK 維護者、伺服器作者、整合服務供應商
及用戶會在不同的儲存庫作出貢獻。請先查閱專案的
貢獻指南，不要假設所有地方都採用相同流程。
一項 <strong>問題</strong> 描述問題或建議；而 **拉取請求 (PR)** 則提出
具體變更供他人審閱。伺服器會提供稱為
<strong>工具</strong>, 的操作，而用戶端會代表其主機要求執行這些操作。

### 官方渠道及資源

- [MCP GitHub 組織](https://github.com/modelcontextprotocol)
- [MCP 文件](https://modelcontextprotocol.io/)
- [MCP 規格](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP 溝通渠道](https://modelcontextprotocol.io/community/communication)
- [工作組及興趣小組](https://modelcontextprotocol.io/community/working-interest-groups)
- [參考伺服器](https://github.com/modelcontextprotocol/servers)
- [官方 SDK 概覽](https://modelcontextprotocol.io/docs/sdk)
- [MCP Registry](https://modelcontextprotocol.io/registry/about)

### 社群資源

由社群維護的目錄，例如
[Awesome MCP Servers](https://github.com/wong2/awesome-mcp-servers) 及
[PulseMCP](https://www.pulsemcp.com/) ，可協助你尋找專案。但它們並不能
證明伺服器安全、有人維護，或與你的主機相容。
請檢查其原始碼、發佈紀錄、所要求的權限及測試證據。
請使用官方溝通頁面尋找最新的討論渠道，
不要依賴未經核實的邀請或標籤。

## 為 MCP 作出貢獻

### 選擇合適的貢獻類型

一個 <strong>結構描述</strong> 描述資料的結構。一項 <strong>回歸測試</strong> 會在問題再次出現時捕捉該
問題。

| 貢獻類型 | 應提供的證據 |
| --- | --- |
| 規格或結構描述 | 問題、修訂版本、工作組討論、原型 |
| SDK 錯誤修正 | 確切版本、重現步驟、失敗的回歸測試 |
| 文件 | 有來源支持的修正、連結、可執行範例 |
| 新工具或伺服器 | 版本、結構描述、限制、測試、安裝方式 |
| 社群支援 | 不含私人資料的重現細節 |

協定變更請遵循規格貢獻指南；SDK 錯誤請使用相關
SDK 的問題追蹤系統；文件修正則請遵循文件儲存庫的指南。
新伺服器可放在自己的儲存庫中。

文件編寫、問題分類、測試、指導及無障礙改善
同樣是有價值的貢獻。請遵循各儲存庫的行為準則、
授權、貢獻要求，以及披露 AI 協助情況的政策。

### 規格貢獻流程

官方 [貢獻指南](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md)
要求提供具體的實作證據，並指示提案須透過
[規格增強提案 (SEP) 流程提出](https://modelcontextprotocol.io/community/sep-guidelines).
。起草提案前，先與相關工作組討論，並取得贊助者支持，
然後才將 SEP 拉取請求標記為可供審閱。

截至查核日期，只有 `modelcontextprotocol` GitHub
組織成員能向規格儲存庫提交拉取請求。
非成員應使用該儲存庫的問題範本，或聯絡工作組以提交變更供考慮。
此限制並非適用於所有 SDK 或獨立伺服器
儲存庫的通用規則；請查閱它們各自的指南。

### 設定目標儲存庫

如要處理規格工作，請遵循最新的
[設定指引](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md#getting-started).
請使用該指引指定的 `.nvmrc` (Node 版本) 及鎖定檔中的 (相依項目版本)，而非
不相關 SDK 的執行環境要求。以下指令碼名稱已對照該指引核實，
[`package.json` 網址為 `a9a4523`](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/a9a45238191648195b4ebff61afe88d9dfdc0a8b/package.json):

| 工作 | 上游指令碼 |
| --- | --- |
| 驗證 TypeScript 結構描述來源 | `npm run check:schema:ts` |
| 重新產生結構描述產物 | `npm run generate:schema` |
| 檢查文件 | `npm run check:docs` |
| 格式化來源及文件 | `npm run format` |
| 預覽文件 | `npm run serve:docs` |

本地 CSV 練習不會執行這些上游指令。有些指令需要
與 POSIX 相容的 Shell，例如 Bash；請參閱上游指南以了解你的環境。
不要手動編輯產生的結構描述產物。

## 貢獻練習：本地 CSV 伺服器

MCP 工具是伺服器提供的一項操作，並非協定定義的「標準程式庫」的
子類別。這個由課程編寫的範例使用官方 Python SDK 的
，包括 `MCPServer` 和 `@mcp.tool()` API。

開啟 [可執行範例及設定指引](samples/python/README.md).
此練習屬可選項：你可以閱讀貢獻指引，然後繼續學習
Module 07，而毋須安裝任何內容。此練習透過標準
輸入和輸出 (stdio)通訊，這是本機程序之間的通道。
完整的原始碼包括：

- [伺服器](../../../06-CommunityContributions/samples/python/csv_server.py)：摘要 CSV、按
  字面子字串篩選資料列，或將資料列轉換為 JSON 相容記錄。
- [用戶端](../../../06-CommunityContributions/samples/python/client.py)：透過 stdio 啟動伺服器、傳送
  探索請求、列出其工具，並測試每項操作。
- [測試](../../../06-CommunityContributions/samples/python/test_csv_server.py)：驗證 CSV 行為、輸入限制、可見錯誤及實際協定請求。
  。

此練習只接受 CSV 文字。它不會擷取網址、讀取本機檔案、
載入模型，亦不需要 pandas。輸入限制為 16,384 個 UTF-8 位元組、
(一種字元編碼)、100 個資料列及 32 欄。它會拒絕重複或空白的標題，以及欄數不一致的資料列。
CSV 值會保留為字串：轉換不會推斷
數值型別、執行公式或修改檔案。
。

### 貢獻錯誤修正

假設 CSV 篩選器錯誤地將用戶搜尋值視為正規
表示式。若搜尋值是字面 `.` 內容，它便會匹配幾乎所有資料列，而非只匹配句點。範例中的
會透過實際工具呼叫
[`test_literal_filter`](../../../06-CommunityContributions/samples/python/test_csv_server.py) 表達預期
行為。這是課程練習，並非聲稱官方 SDK 存在該錯誤。
。

如要為現有專案作出貢獻：

1. 針對確切版本重現已回報的行為。
2. 加入具體的回歸測試，確保修正前測試會失敗。
3. 作出最小幅度的修正，並執行專案指定的檢查。
4. 在 PR 中說明成因、預期行為及觀察結果。

### 擴展工具

選擇一項改進，例如選取部分欄位。先定義
輸入/與輸出合約，保留現有的限制，拒絕未知欄位，
並在修改實作前加入實際用戶端測試。不要為尚未實作的操作
回報成功。

伺服器已實作摘要、篩選及轉換功能。它刻意沒有公布 transform
操作；加入該功能是擴展工作，
而不是某個被隱藏在成功回應後的未完成流程。

### 了解目前的協定行為

MCP `2026-07-28` 會在每個請求中傳送版本、身分及功能；
它不使用初始化交握或 MCP 工作階段 ID。請參閱
[版本管理與相容性](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

範例用戶端會要求 `server/discover` ，以詢問伺服器支援哪些協定
版本及功能。它會驗證回覆並選取目標修訂版本。若沒有明確提出請求，
已固定版本的 Python 用戶端可能會使用本地建立的探索結果，因此此處的明確請求會檢查實際伺服器。接着它會
列出工具並透過 stdio 進行實際呼叫。
。

SDK 會根據工具的已註釋函式簽名 (（即對
可接受參數的描述）) 產生並驗證輸入結構描述。應用程式層級的
驗證仍會強制 UTF-8 位元組及資料列限制。
無效 CSV 會傳回錯誤工具結果，而非捏造資料或成功的
空回應。測試亦會檢查系統是否拒絕不受支援的協定修訂版本。

## 建立及分享 MCP 伺服器

### 使用官方 SDK

SDK [概覽](https://modelcontextprotocol.io/docs/sdk) 會連結至不同語言的
實作及其支援程度。若使用其他語言，請參考該語言目前的範例和套件清單，
不要將 Python 類別名稱直接翻譯成猜測出來的 API。
。

本單元的可執行範例使用 Python。若使用其他語言，請遵循其 SDK 貢獻指南，
並在發佈前核實所選版本。

### 分享程式碼及安裝指引

分享伺服器儲存庫時，應附有授權、固定版本的相依項目、可執行的
原始碼、測試及 README。請說明其傳輸方式、支援的協定
修訂版本、輸入/／輸出結構描述、錯誤情況、權限及資源限制。
分清本機 stdio 程序與遠端服務。

如要發佈 Python 套件，請遵循
[Python Packaging User Guide](https://packaging.python.org/en/latest/tutorials/packaging-projects/).
並使用其最新的 `pyproject.toml` 工作流程，在乾淨環境中測試安裝已建置的
產物。不要假設匯入虛構的
`mcp_tools` 或 `mcp_server` 套件就能實作 MCP SDK。此處使用的官方 SDK
相依項目是 `mcp`.

此練習不會發佈套件、提交 Registry 清單，或部署
遠端服務。發佈需要你自己的套件識別資料、憑證
及發佈審核。切勿將憑證放在原始碼或記錄中。

### 使用現有的 MCP Registry

官方 [MCP Registry](https://modelcontextprotocol.io/registry/about)
已提供伺服器中繼資料探索功能。它會指向套件或遠端
伺服器；它並非套件主機，也不是個別工具呼叫的登錄庫。
目前文件將其列為預覽版，因此提交中繼資料前，請先查看最新的結構描述及
[發佈指南](https://modelcontextprotocol.io/registry/quickstart)
。

對於社群專案，可考慮改進文件，或根據其已說明的 API 建立
唯讀目錄。不要將記憶體內 CRUD 示範誤當作正式登錄庫。發佈及刪除需要
身分驗證、授權、持久儲存、防濫用控制，並須有
負責營運的人員。Registry 清單不能取代伺服器審查。
。

### 實驗：探索不等於信任

[探索不等於信任](discover-vs-trust/README.md) (45–60 分鐘，
另有 15 分鐘的可選選修內容) 會比較 Registry 清單、Server
Card， `server/discover`及 `tools/list`。你會使用固定版本的結構描述及套件中繼資料驗證本地 `server.json`
項目；固定工具定義，確保描述變更後須重新取得批准；並將探索與
權限分開。
此 [擴充功能比較](discover-vs-trust/extensions-comparison.md)
會標示 Skills、Server Cards 及 Events 已公佈的生命週期階段。
不會向真實 Registry 發佈任何內容。

## 協作及分享最佳做法

保持拉取請求內容集中，並以建設性態度回應審閱意見。有用的
審閱會檢查：

- **清晰度:** 其他貢獻者能否安裝並理解範例？
- **正確性:** 測試是否涵蓋實際協定行為及失敗情況？
- **相容性:** 是否清楚列明 SDK、執行環境及協定修訂版本？
- **權限:** 資料存取、外部呼叫及副作用是否清楚說明？
- **完整性:** 是否已記錄相依項目、限制及指令？

請按照目標專案的安全政策，私下回報安全問題。不要在公開問題或 PR 中
公開尚未披露的細節、權杖、私人 CSV 資料或敏感的
重現記錄。

## 重點摘要

- 選擇合適的儲存庫，並遵循其最新的貢獻流程。
- 使用官方 SDK API，並如實標明課程範例。
- 透過實際傳輸方式測試成功操作及失敗情況。
- 分享可重現的證據，而非聲稱未執行的範例能正常運作。
- 分清套件發佈、伺服器探索及工具呼叫。

## 檢查你是否理解

1. 伺服器對字面值篩選器傳回了錯誤的資料列。你會在哪裏回報
   這個問題？哪些證據有助維護者重現問題？
2. 為何登錄表中的清單不能證明伺服器可以安全執行？
3. 為何範例會明確要求 `server/discover`?

<details>
<summary>參考答案</summary>

1. 使用該伺服器的問題追蹤系統，並提供其版本、一份小型且不含敏感資料的
   輸入、預期結果、實際結果，以及重現步驟。
2. 清單介紹的是伺服器；它並不會獨立驗證其程式碼、
   權限、維護狀況或相容性。
3. 此請求會檢查實際伺服器所公告的版本和功能，
   而不是依賴用戶端在本機建立的探索結果。

</details>

如要練習，請執行 [可選的 CSV 練習](samples/python/README.md)，然後
在 [Extend the tool](#extend-the-tool)中嘗試這項改進。如果你分享了
變更，請遵循目標專案的貢獻政策。

## 其他資源

- [Python SDK `v2.3.0` 原始碼](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Python SDK 貢獻指南](https://github.com/modelcontextprotocol/python-sdk/blob/main/CONTRIBUTING.md)
- [MCP 社群專案](https://github.com/topics/model-context-protocol)

## 接下來

上一頁： [進階主題](../05-AdvancedTopics/README.md) |
可選練習： [本機 CSV 範例](samples/python/README.md) |
下一頁： [早期採用的經驗](../07-LessonsfromEarlyAdoption/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->