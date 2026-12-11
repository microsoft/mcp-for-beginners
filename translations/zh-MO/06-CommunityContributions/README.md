# 社群與貢獻

本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **預計時間:** 20–40 分鐘，不包括設定時間。
可選的 [CSV 實作練習](samples/python/README.md) 預計需時
45–90 分鐘，不包括設定時間。

**開始前:** 完成 [模組 05 進階主題](../05-AdvancedTopics/README.md),
，或按需要重溫相關課程。你應了解 MCP 客戶端如何呼叫
伺服器工具，並能閱讀 Python 函數和 JSON。若要進行可選練習，
亦需要終端機和 Python；範例 README
提供設定說明。

[![如何為 MCP 作出貢獻：工具、文件、程式碼等](../../../translated_images/zh-MO/07.1179f6de46ff196e.webp)](https://youtu.be/v1pvCYAWpRE)

選取圖片觀看課程。如果影片顯示的是較舊的 SDK 語法或貢獻程序，請使用
以下版本化來源。

## 概覽

透過文件、問題 (MCP) 回報、軟件開發套件
SDK (修正，以及由社群獨立維護的) 伺服器，為模型上下文協定作出貢獻。本課程結合社群指引與可執行的
工具，介紹
逗號分隔值 (CSV)，一種表格資料的文字格式。

SDK 是協助你實作協定的程式庫。本範例使用
Python SDK `mcp==2.3.0` 及 CPython `3.13.17`。其套件版本與
協定修訂版本是不同的識別項。

## 學習目標

完成本課程後，你將能夠：

- 找到合適的 MCP 社群和貢獻渠道。
- 分辨規範變更與 SDK 及伺服器貢獻。
- 執行並探索自訂 MCP 工具。
- 準備有明確範圍且附有可重現證據的貢獻。
- 說明如何分享伺服器，而不虛構協定層級的套件 API。

## MCP 社群生態系統

協定維護者、SDK 維護者、伺服器作者、整合服務供應者
及使用者會在不同的程式碼庫中作出貢獻。請先查看專案的
貢獻指南，不要假設所有地方都採用同一套流程。
一則 <strong>問題</strong> 描述問題或提案；一個 **合併請求 (PR)** 則提出
一項具體變更，供其他人審查。伺服器會提供稱為
<strong>工具</strong>, 的操作，而客戶端則代表其主機要求執行這些操作。

### 官方渠道與資源

- [MCP GitHub 組織](https://github.com/modelcontextprotocol)
- [MCP 文件](https://modelcontextprotocol.io/)
- [MCP 規範](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP 溝通渠道](https://modelcontextprotocol.io/community/communication)
- [工作組與興趣小組](https://modelcontextprotocol.io/community/working-interest-groups)
- [參考伺服器](https://github.com/modelcontextprotocol/servers)
- [官方 SDK 概覽](https://modelcontextprotocol.io/docs/sdk)
- [MCP Registry](https://modelcontextprotocol.io/registry/about)

### 社群資源

由社群維護的目錄，例如
[Awesome MCP Servers](https://github.com/wong2/awesome-mcp-servers) 及
[PulseMCP](https://www.pulsemcp.com/) 有助你發掘專案，但它們並非
伺服器安全、持續維護或與你的主機相容的證據。
請檢視其原始碼、發佈記錄、所要求的權限及測試證據。
請透過官方溝通頁面尋找現行討論渠道，
不要依賴未經核實的邀請連結或標籤。

## 為 MCP 作出貢獻

### 選擇合適的貢獻類型

「 <strong>結構描述</strong> 」描述資料的結構。「 <strong>回歸測試</strong> 」則能在
先前出現的問題再次發生時捕捉到它。

| 貢獻類型 | 應附上的證據 |
| --- | --- |
| 規範或結構描述 | 問題、修訂版本、工作組討論、原型 |
| SDK 錯誤修正 | 確切版本、重現方法、失敗的回歸測試 |
| 文件 | 以來源為依據的更正、連結、可執行範例 |
| 新工具或伺服器 | 版本、結構描述、限制、測試、安裝方式 |
| 社群支援 | 不含私人資料的重現詳情 |

協定變更請使用規範貢獻指南；SDK 錯誤請使用相關
SDK 的問題追蹤器；文件修正則請遵循文件程式碼庫的指南。
新伺服器可以放在自己的程式碼庫中。

文件撰寫、問題分類、測試、指導及無障礙改善
同樣都是有價值的貢獻。請遵守各程式碼庫的行為守則、
授權條款、貢獻要求，以及披露 AI 協助的政策。

### 規範貢獻流程

官方 [貢獻指南](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md)
要求提供具體的實作證據，並規定提案須經由
[規範改進提案 (SEP) 流程](https://modelcontextprotocol.io/community/sep-guidelines).
撰寫草案前，請先與相關工作組討論提案，並在將 SEP 拉取請求標記為準備審查前
取得提案贊助。

在查核日期，只有 `modelcontextprotocol` GitHub
組織成員可以向規範程式碼庫提交拉取請求。
非成員應使用其問題範本或工作組，讓變更獲得考慮。此限制並非適用於所有 SDK 或獨立
伺服器程式碼庫的通用規則；請查閱各自的指南。
，

### 設定目標程式碼庫

如要處理規範相關工作，請遵循現行的
[設定指示](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md#getting-started).
使用其 `.nvmrc` (Node 版本) 及鎖定檔指定的 (依賴項版本)，不要使用無關 SDK 的
執行環境要求。以下指令名稱已按
[`package.json` 核對 `a9a4523`](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/a9a45238191648195b4ebff61afe88d9dfdc0a8b/package.json):

| 工作 | 上游指令 |
| --- | --- |
| 驗證 TypeScript 結構描述來源 | `npm run check:schema:ts` |
| 重新產生結構描述產物 | `npm run generate:schema` |
| 檢查文件 | `npm run check:docs` |
| 格式化來源和文件 | `npm run format` |
| 預覽文件 | `npm run serve:docs` |

本機 CSV 練習不會執行這些上游指令。有些指令需要
POSIX 相容的 Shell，例如 Bash；請參閱上游指南，了解你的環境。
不要手動編輯產生的結構描述產物。

## 貢獻練習：本機 CSV 伺服器

MCP 工具是伺服器提供的操作，並非協定定義的「標準程式庫」中的
子類別。本課程編寫的範例使用
官方 Python SDK 的 `MCPServer` 和 `@mcp.tool()` API。

開啟 [可執行範例及設定說明](samples/python/README.md).
本練習為可選項：你可以閱讀貢獻指引，然後直接繼續
模組 07，無需安裝任何內容。範例透過標準
輸入和輸出 (stdio)進行通訊，這是一種本機程序間的通道。
完整的來源包括：

- [伺服器](../../../06-CommunityContributions/samples/python/csv_server.py)：摘要 CSV、按
  字面子字串篩選資料列，或將資料列轉換為相容 JSON 的記錄。
- [客戶端](../../../06-CommunityContributions/samples/python/client.py)：透過 stdio 啟動伺服器、傳送
  探索請求、列出其工具，並測試各項操作。
- [測試](../../../06-CommunityContributions/samples/python/test_csv_server.py)：驗證 CSV 行為、輸入限制、
  可見的錯誤，以及實際的協定請求。

本練習只接受 CSV 文字。不會擷取 URL、讀取本機檔案、
載入模型或要求安裝 pandas。輸入限制為 16,384 個 UTF-8 位元組、
(一種字元編碼)、100 個資料列及 32 欄。系統會拒絕
重複或空白的標題，以及欄數不一致的資料列。CSV 值會保留為
字串：轉換不會推斷
數值類型、執行公式或修改檔案。

### 貢獻錯誤修正

假設 CSV 篩選器錯誤地將使用者的搜尋值視為正規
表達式。字面字元 `.` 便會匹配幾乎所有資料列，而非只匹配
句點。範例中的
[`test_literal_filter`](../../../06-CommunityContributions/samples/python/test_csv_server.py) 會透過實際工具呼叫呈現預期
行為。這是課程練習，並非聲稱官方 SDK 存在此錯誤。
。

如要向現有專案作出貢獻：

1. 針對確切版本重現回報的行為。
2. 新增精簡的回歸測試，確保修正前測試會失敗。
3. 作出最小幅度的修正，並執行專案指定的檢查。
4. 在 PR 中說明原因、預期行為及觀察結果。

### 擴充工具

選擇一項改進，例如只選取部分欄位。先定義
輸入/輸出契約，保留現有的限制，拒絕未知欄位，
並在修改實作前加入實際的客戶端測試。不要為尚未實作的操作
回覆成功訊息。

伺服器目前已實作摘要、篩選及轉換功能。它刻意沒有提供 transform
操作；新增此操作屬於擴充工作，
而不是藏在成功回覆後的未完成流程。

### 了解目前的協定行為

MCP `2026-07-28` 會在每個請求中傳遞版本、識別資訊及功能；
不會使用初始化交握或 MCP 工作階段 ID。請參閱
[版本控制與相容性](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

範例客戶端會發出 `server/discover` 請求，詢問伺服器支援哪些協定
版本及功能。它會驗證回覆並選取目標修訂版本。固定版本的 Python 客戶端在其他情況下可以使用本機建立的
探索結果，因此這個明確請求會檢查實際伺服器。接着，客戶端會
列出工具並透過 stdio 發出實際呼叫。
。

SDK 會根據工具函數的註解簽章，產生並驗證輸入結構描述 (，即
可接受的引數) 說明。應用程式的
驗證仍會強制執行 UTF-8 位元組數及資料列數限制。
無效 CSV 會傳回錯誤工具結果，而非虛構資料或成功的
空回覆。測試亦會檢查系統是否拒絕不支援的協定修訂版本。

## 建立及分享 MCP 伺服器

### 使用官方 SDK

SDK [概覽](https://modelcontextprotocol.io/docs/sdk) 列出不同語言的
實作及其支援程度。如要使用其他語言，請參考其現行範例和套件清單，
不要把 Python 類別名稱直接翻譯成猜測的 API。
。

本模組的可執行範例使用 Python。如要使用其他語言，請遵循其
SDK 貢獻指南，並在發佈前核實所選版本。

### 分享程式碼及安裝指示

分享伺服器程式碼庫時，應提供授權條款、固定版本的依賴項、可執行
來源、測試及 README。請說明其傳輸方式、支援的協定
修訂版本、輸入/輸出結構描述、錯誤情況、權限及資源限制。
清楚區分本機 stdio 程序和遠端服務。

如要發佈 Python 套件，請遵循
[Python 套件使用者指南](https://packaging.python.org/en/latest/tutorials/packaging-projects/).
使用其現行 `pyproject.toml` 工作流程，並在乾淨環境中測試安裝已建置的
成品。不要假設匯入虛構的
`mcp_tools` 或 `mcp_server` 套件便會實作 MCP SDK。此處使用的官方 SDK
依賴項是 `mcp`.

本練習不會發佈套件、提交 Registry 清單或部署
遠端服務。發佈需要你自己的套件識別資訊、憑證，
以及發佈審查。切勿將憑證放入原始碼或記錄中。

### 使用現有的 MCP Registry

官方 [MCP Registry](https://modelcontextprotocol.io/registry/about)
已提供伺服器中繼資料探索功能。它會指向套件或遠端伺服器；
它不是套件託管平台，也不是個別工具呼叫的登錄庫。
目前文件將其列為預覽版，因此提交中繼資料前，請先查看現行的結構描述及
[發佈指南](https://modelcontextprotocol.io/registry/quickstart)
。

如要參與社群專案，可考慮改善文件，或根據其已記錄的 API 建立
唯讀目錄。不要把記憶體內 CRUD 示範誤當成正式環境的登錄服務。發佈及刪除需要身分
驗證、授權、持久儲存、濫用防護，並須有
負責營運的人員。Registry 清單並不能取代伺服器審查。
。

### 實驗：發現不等於信任

[發現不等於信任](discover-vs-trust/README.md) (45–60 分鐘，
另加 15 分鐘的可選延伸練習) 比較 Registry 清單、Server
Card， `server/discover`以及 `tools/list`。你會按照固定版本的結構描述及其套件中繼資料驗證本機 `server.json`
項目，固定工具定義，確保描述變更時需要重新核准，並將探索與
權限分開處理。
「 [擴充功能比較](discover-vs-trust/extensions-comparison.md)
」會標示 Skills、Server Cards 和 Events 已公佈的生命週期階段。
不會向真實 Registry 發佈任何內容。

## 協作與分享的最佳做法

保持拉取請求範圍明確，並以建設性態度回應審查意見。良好的
審查會檢查：

- **清晰度:** 其他貢獻者能否安裝並理解範例？
- **正確性:** 測試是否涵蓋實際協定行為和錯誤情況？
- **相容性:** 是否明確列出 SDK、執行環境及協定修訂版本？
- **權限:** 是否清楚說明資料存取、外部呼叫及副作用？
- **完整性:** 是否記錄依賴項、限制及指令？

請透過目標專案的安全政策，私下回報安全疑慮。切勿在公開問題或 PR 中
披露未公開的詳情、權杖、私人 CSV 資料或敏感
重現記錄。

## 重點摘要

- 選擇合適的程式碼庫，並遵循其現行貢獻流程。
- 使用官方 SDK API，並如實說明課程範例的性質。
- 透過實際傳輸方式測試成功操作及錯誤情況。
- 分享可重現的證據，而非聲稱未執行的範例可正常運作。
- 區分套件發佈、伺服器探索及工具呼叫。

## 檢查你是否理解

1. 伺服器對文字篩選條件傳回錯誤的資料列。你會在哪裏回報
   問題？哪些證據有助維護者重現問題？
2. 為甚麼登錄清單不能證明伺服器可以安全執行？
3. 為甚麼範例會明確要求 `server/discover`?

<details>
<summary>建議答案</summary>

1. 請使用該伺服器的問題追蹤系統，並提供其版本、一份不含敏感資料的簡短
   輸入、預期結果、實際結果，以及重現步驟。
2. 清單只介紹伺服器；它不會獨立驗證其程式碼、
   權限、維護狀況或相容性。
3. 此請求會檢查實際伺服器所宣告的版本和功能，
   而不是依賴用戶端在本機建立的探索結果。

</details>

如要練習，請執行 [可選的 CSV 練習](samples/python/README.md)，然後
試試 [擴充工具](#extend-the-tool)。如果你分享一項
變更，請遵循目標專案的貢獻政策。

## 其他資源

- [Python SDK `v2.3.0` 源碼](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Python SDK 貢獻指南](https://github.com/modelcontextprotocol/python-sdk/blob/main/CONTRIBUTING.md)
- [MCP 社群專案](https://github.com/topics/model-context-protocol)

## 接下來

上一課： [進階主題](../05-AdvancedTopics/README.md) |
可選練習： [本機 CSV 範例](samples/python/README.md) |
下一課： [早期採用的經驗](../07-LessonsfromEarlyAdoption/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->