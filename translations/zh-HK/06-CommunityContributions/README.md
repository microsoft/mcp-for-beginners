# 社群與貢獻

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **預計時間:** 20–40 分鐘，不包括設定時間。
選修的 [CSV 實作練習](samples/python/README.md) 預計需時
45–90 分鐘，不包括設定時間。

**開始前:** 完成 [Module 05 進階主題](../05-AdvancedTopics/README.md),
，或按需要重溫相關課程。你應了解 MCP 用戶端如何呼叫
伺服器工具，並能夠閱讀 Python 函式和 JSON。進行
選修練習亦需要終端機和 Python；範例 README
提供設定指示。

[![如何為 MCP 作出貢獻：工具、文件、程式碼等](../../../translated_images/zh-HK/07.1179f6de46ff196e.webp)](https://youtu.be/v1pvCYAWpRE)

選取圖片觀看課程。如果影片顯示較舊的 SDK 語法或貢獻程序，請使用
下方有版本標記的來源。

## 概覽

透過文件、問題 (MCP) 報告、軟件開發套件
SDK (修正，以及由社群獨立維護的) 伺服器，為 Model Context Protocol 作出貢獻。本課程將社群指引與可執行的
逗號分隔值
CSV (文字格式)配合起來，用於表示表格資料。

SDK 是協助你實作通訊協定的程式庫。此範例使用
Python SDK `mcp==2.3.0` 和 CPython `3.13.17`。其套件版本與
通訊協定修訂版本是不同的識別項。

## 學習目標

完成本課程後，你將能夠：

- 找出合適的 MCP 社群和貢獻渠道。
- 區分規格變更與 SDK 及伺服器方面的貢獻。
- 執行並探索自訂 MCP 工具。
- 準備聚焦明確並附有可重現證據的貢獻。
- 說明如何分享伺服器，而不虛構通訊協定層級的套件 API。

## MCP 社群生態系統

通訊協定維護者、SDK 維護者、伺服器作者、整合服務供應商
和用戶會在不同的程式碼庫作出貢獻。請先參閱專案的
貢獻指南，不要假設所有地方都採用同一套流程。
「 <strong>問題</strong> 」描述問題或提案；「 **合併要求 (PR)** 」則提出
具體變更供他人審核。伺服器會提供稱為
<strong>工具</strong>, 的操作，而用戶端會代表其宿主要求執行這些操作。

### 官方渠道和資源

- [MCP GitHub 組織](https://github.com/modelcontextprotocol)
- [MCP 文件](https://modelcontextprotocol.io/)
- [MCP 規格](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP 溝通渠道](https://modelcontextprotocol.io/community/communication)
- [工作小組和興趣小組](https://modelcontextprotocol.io/community/working-interest-groups)
- [參考伺服器](https://github.com/modelcontextprotocol/servers)
- [官方 SDK 概覽](https://modelcontextprotocol.io/docs/sdk)
- [MCP Registry](https://modelcontextprotocol.io/registry/about)

### 社群資源

由社群維護的目錄，例如
[Awesome MCP Servers](https://github.com/wong2/awesome-mcp-servers) 和
[PulseMCP](https://www.pulsemcp.com/) 可協助你尋找專案，但它們並不能
證明伺服器安全、有人維護，或與你的宿主相容。
請檢視其原始碼、發布紀錄、所需權限和測試證據。
請使用官方溝通頁面尋找目前的討論渠道，
不要依賴未經核實的邀請連結或標記。

## 為 MCP 作出貢獻

### 選擇合適的貢獻方式

「 <strong>結構描述</strong> 」描述資料的結構。「 <strong>回歸測試</strong> 」可在
曾出現的問題再次發生時將其偵測出來。

| 貢獻類別 | 應提供的證據 |
| --- | --- |
| 規格或結構描述 | 問題、修訂版本、小組討論、原型 |
| SDK 錯誤修正 | 確切版本、重現步驟、失敗的回歸測試 |
| 文件 | 有來源支持的更正、連結、可執行範例 |
| 新工具或伺服器 | 版本、結構描述、限制、測試、安裝方式 |
| 社群支援 | 不含私人資料的重現詳情 |

通訊協定變更請使用規格貢獻指南；SDK 錯誤請使用相關
SDK 的問題追蹤系統；文件修正請使用文件程式碼庫的指南。新伺服器可放在自己的程式碼庫中。
。

文件編寫、問題分類、測試、指導，以及無障礙改善
同樣都是有價值的貢獻。請遵守各程式碼庫的行為守則、
授權條款、貢獻要求，以及披露 AI 協助的政策。

### 規格貢獻流程

「 [官方貢獻指南](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md)
」要求提供具體的實作證據，並指引提案採用
[規格增強提案 (SEP) 流程](https://modelcontextprotocol.io/community/sep-guidelines).
先與相關工作小組討論提案，再開始起草；將 SEP 合併要求標示為可供審核前，
須先取得贊助。

在查核日期，只有 `modelcontextprotocol` GitHub
組織的成員才能向規格程式碼庫提交合併要求。
非成員應使用其問題範本或工作小組，讓變更得到考慮。此限制並非適用於 SDK 或獨立
伺服器程式碼庫的通用規則；請參閱各自的指南。
。

### 設定目標程式碼庫

如要參與規格工作，請依照目前的
[設定指示](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md#getting-started).
使用其中指定的 `.nvmrc` (Node 版本) 和鎖定檔 (相依套件版本)，不要使用無關 SDK 的
執行環境要求。以下指令碼名稱已對照
[`package.json` 的內容核實。 `a9a4523`](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/a9a45238191648195b4ebff61afe88d9dfdc0a8b/package.json):

| 工作 | 上游指令碼 |
| --- | --- |
| 驗證 TypeScript 結構描述原始碼 | `npm run check:schema:ts` |
| 重新產生結構描述產物 | `npm run generate:schema` |
| 檢查文件 | `npm run check:docs` |
| 格式化原始碼和文件 | `npm run format` |
| 預覽文件 | `npm run serve:docs` |

本機 CSV 練習不會執行這些上游指令。有些指令需要
POSIX 相容的殼層，例如 Bash；請參閱上游指南了解你的環境。不要手動編輯產生的結構描述產物。
。

## 貢獻練習：本機 CSV 伺服器

MCP 工具是伺服器提供的操作，並非通訊協定定義的「標準程式庫」子類別。這個
由課程編寫的範例使用官方 Python SDK 的
、 `MCPServer` 和 `@mcp.tool()` API。

開啟 [可執行範例和設定指示](samples/python/README.md).
此練習為選修：你可以閱讀貢獻指引，然後不安裝任何東西便繼續前往
Module 07。此練習透過標準
輸入和輸出 (stdio)進行通訊，這是一種本機程序之間的通訊渠道。
完整來源包括：

- [伺服器](../../../06-CommunityContributions/samples/python/csv_server.py)：摘要 CSV、按
  字面子字串篩選資料列，或將資料列轉換為 JSON 相容的記錄。
- [用戶端](../../../06-CommunityContributions/samples/python/client.py)：透過 stdio 啟動伺服器、傳送
  探索要求、列出其工具，並測試各項操作。
- [測試](../../../06-CommunityContributions/samples/python/test_csv_server.py)：驗證 CSV 行為、輸入限制、明確顯示錯誤，以及實際的通訊協定要求。
  。

此練習只接受 CSV 文字。它不會擷取 URL、讀取本機檔案、
載入模型，亦不需要 pandas。輸入上限為 16,384 個 UTF-8
(字元)、100 個資料列和 32 欄。它會拒絕
重複或空白的標題，以及欄數不一致的資料列。CSV 值會保留為字串：
轉換不會推斷
數值類型、執行公式或修改檔案。

### 貢獻錯誤修正

假設 CSV 篩選器錯誤地把用戶的搜尋值當作正規
表示式。字面值 `.` 便會匹配幾乎所有資料列，而非只匹配
句號。範例中的
[`test_literal_filter`](../../../06-CommunityContributions/samples/python/test_csv_server.py) 會透過實際工具呼叫
捕捉預期行為。這是課程練習，並不表示官方 SDK 有此錯誤。
。

如要為現有專案作出貢獻：

1. 針對確切版本重現所回報的行為。
2. 加入聚焦明確的回歸測試，確保修正前測試會失敗。
3. 作出最小幅度的修正，並執行專案指定的檢查。
4. 在合併要求中說明成因、預期行為和觀察到的結果。

### 擴充工具

選擇一項改進，例如選取部分欄。先定義
輸入/和輸出的契約，保留現有的限制，拒絕未知欄位，
並在修改實作前加入實際用戶端測試。尚未實作的操作，不要回報成功。
。

伺服器已實作摘要、篩選和轉換功能。它刻意不會公布 transform
操作；新增此操作屬於擴充工作，
而不是藏在成功回應後面的未完成流程。

### 了解目前的通訊協定行為

MCP `2026-07-28` 會在每項要求中傳遞版本、身分和功能資訊；
它不會使用初始化交握或 MCP 工作階段 ID。請參閱
[版本管理和相容性](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

範例用戶端會要求 `server/discover` 以查詢伺服器支援的通訊協定
版本和功能。它會驗證回覆並選取目標修訂版本。已固定版本的 Python 用戶端亦可使用本機建立的
探索結果，因此明確發出要求可核實實際伺服器。接着用戶端會
列出工具並透過 stdio 發出實際呼叫。
。

SDK 會根據工具的輸入結構描述 (（即函式簽署所接受引數的
描述）自動產生並驗證結構描述。應用程式層的) 驗證仍會執行 UTF-8 位元組數和資料列數限制。
。
無效 CSV 會傳回錯誤工具結果，而非捏造資料或回覆成功的
空結果。測試亦會檢查系統是否拒絕不支援的通訊協定修訂版本。

## 建立及分享 MCP 伺服器

### 使用官方 SDK

「 [SDK 概覽](https://modelcontextprotocol.io/docs/sdk) 」連結到不同語言的
實作及其支援級別。若使用其他語言，請先參閱
其目前的範例和套件清單，不要把 Python 類別名稱直接翻譯成猜測出來的 API。
。

本模組的可執行範例使用 Python。若使用其他語言，請遵循其
SDK 貢獻指南，並在發布前核實所選版本。

### 分享程式碼和安裝指示

分享伺服器程式碼庫時，應附上授權條款、已固定版本的相依套件、可執行
原始碼、測試和 README。說明其傳輸方式、支援的通訊協定
修訂版本、輸入/和輸出結構描述、錯誤情況、權限和資源限制。
並區分本機 stdio 程序和遠端服務。

如要發佈 Python 套件，請遵循
[Python Packaging User Guide](https://packaging.python.org/en/latest/tutorials/packaging-projects/).
使用其中最新的 `pyproject.toml` 工作流程，並在乾淨環境中測試安裝已建置的
產物。不要假設匯入虛構的
`mcp_tools` 或 `mcp_server` 套件便可實作 MCP SDK。此處使用的官方 SDK
相依套件是 `mcp`.

此練習不會發佈套件、提交登錄項目或部署遠端服務。發佈需要你自行準備套件識別資料、憑證，
並進行發布審核。切勿將憑證放入原始碼或記錄檔。
。

### 使用現有的 MCP Registry

「 [官方 MCP Registry](https://modelcontextprotocol.io/registry/about)
」已提供伺服器中繼資料探索功能。它會指向套件或遠端
伺服器，但並非套件託管服務，也不是個別工具呼叫的登錄庫。
目前文件將其列為預覽版，因此提交中繼資料前，請先查看目前的結構描述和
[發布指南](https://modelcontextprotocol.io/registry/quickstart)
。

如要參與社群專案，可考慮改善文件，或根據其文件所述的 API 建立
唯讀目錄。不要把記憶體內的 CRUD 示範誤當成正式登錄庫。發布和刪除需要身分
驗證、授權、持久儲存、防濫用措施，以及
負責營運的人員。登錄項目不能取代伺服器審核。
。

### 實驗：發現不等於信任

[發現不等於信任](discover-vs-trust/README.md) (45–60 分鐘，
另加 15 分鐘選修單元) 會比較 Registry 項目、Server
Card `server/discover`和 `tools/list`。你會根據固定版本的結構描述及套件中繼資料驗證本機 `server.json`
，固定工具定義，以便描述變更時必須重新核准，並將探索與
權限分開處理。
「 [擴充功能比較](discover-vs-trust/extensions-comparison.md)
」會標示 Skills、Server Cards 和 Events 已發布的生命週期階段。
此練習不會向真實登錄庫發布任何內容。

## 協作和分享的最佳做法

保持合併要求聚焦，並以建設性的態度回應審核意見。有效的
審核會檢查：

- **清晰度:** 其他貢獻者能否安裝並理解此範例？
- **正確性:** 測試是否涵蓋實際的通訊協定行為和錯誤情況？
- **相容性:** 是否明確說明 SDK、執行環境和通訊協定修訂版本？
- **權限:** 資料存取、外部呼叫和副作用是否清楚列明？
- **完整性:** 是否記錄相依套件、限制和指令？

請依照目標專案的安全政策，私下回報安全問題。不要在公開問題或合併要求中加入未披露的詳情、權杖、私人
CSV 資料或敏感的重現記錄。
。

## 重點摘要

- 選擇合適的程式碼庫，並遵循其現行貢獻流程。
- 使用官方 SDK API，並如實說明課程範例的性質。
- 透過實際傳輸方式測試成功操作和錯誤情況。
- 分享可重現的證據，不要聲稱未執行的範例能夠運作。
- 區分套件發布、伺服器探索和工具呼叫。

## 檢查你對內容的理解

1. 伺服器在使用字面值篩選條件時傳回錯誤資料列。你會在哪裏回報
   這個問題，以及哪些證據有助維護者重現問題？
2. 為甚麼登錄清單不能證明伺服器可以安全執行？
3. 為甚麼範例會明確要求 `server/discover`?

<details>
<summary>建議答案</summary>

1. 使用該伺服器的問題追蹤器，並附上其版本、一份小型且不含敏感資料的
   輸入資料、預期結果、實際結果及重現步驟。
2. 清單只描述伺服器；它不會獨立驗證其程式碼、
   權限、維護狀況或相容性。
3. 該要求會檢查實際伺服器所公布的版本和功能，
   而不是依賴用戶端本機建立的探索結果。

</details>

要練習的話，請完成 [選修 CSV 練習](samples/python/README.md)，然後
再試試 [擴充工具](#extend-the-tool)中的改進。如果你分享一項
更改，請遵循目標專案的貢獻政策。

## 延伸資源

- [Python SDK `v2.3.0` 原始碼](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Python SDK 貢獻指南](https://github.com/modelcontextprotocol/python-sdk/blob/main/CONTRIBUTING.md)
- [MCP 社群專案](https://github.com/topics/model-context-protocol)

## 下一步

上一頁： [進階主題](../05-AdvancedTopics/README.md) |
選修練習： [本機 CSV 範例](samples/python/README.md) |
下一頁： [早期採用的經驗教訓](../07-LessonsfromEarlyAdoption/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->