# 社群與貢獻

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **預計時間:** 20–40 分鐘，不包括設定時間。
選修的 [CSV 實作練習](samples/python/README.md) 預計需時
45–90 分鐘，不包括設定時間。

**開始前:** 完成 [Module 05 進階主題](../05-AdvancedTopics/README.md),
，或按需要重溫相關課程。你應該知道 MCP 客戶端如何呼叫
伺服器的工具，並且能夠閱讀 Python 函式和 JSON。進行選修練習時，
你亦需要終端機和 Python；範例 README
提供設定指引。

[![如何為 MCP 作出貢獻：工具、文件、程式碼等](../../../translated_images/zh-HK/07.1179f6de46ff196e.webp)](https://youtu.be/v1pvCYAWpRE)

選取圖片以觀看課程。如果影片顯示較舊的 SDK 語法或貢獻程序，請使用
下方附有版本的來源。

## 概覽

透過文件、問題回報、軟件開發套件 (MCP) 修正、
SDK (軟件開發套件) 修正，以及獨立維護的
伺服器，為模型上下文協定作出貢獻。本課程將社群指引與可執行的
逗號分隔值 (CSV)配對；CSV 是一種表格資料文字格式。

SDK 是協助你實作協定的程式庫。範例使用
Python SDK `mcp==2.3.0` 和 CPython `3.13.17`。其套件版本與
協定修訂版是不同的識別資訊。

## 學習目標

完成本課程後，你將能夠：

- 尋找合適的 MCP 社群和貢獻渠道。
- 分辨規格變更與 SDK 及伺服器貢獻。
- 執行及探索自訂 MCP 工具。
- 準備附有可重現證據、焦點明確的貢獻。
- 解釋如何分享伺服器，而不虛構協定層級的套件 API。

## MCP 社群生態系統

協定維護者、SDK 維護者、伺服器作者、整合服務提供者
和使用者會在不同的儲存庫作出貢獻。請先參閱專案的
貢獻指南，不要假設所有地方都採用相同流程。
「 <strong>問題</strong> 」描述問題或提案；「 **提取要求 (PR)** 」則提出
具體變更供他人審核。伺服器會公開稱為
<strong>工具</strong>, 的操作，而客戶端會代表其主機請求這些操作。

### 官方渠道與資源

- [MCP GitHub 組織](https://github.com/modelcontextprotocol)
- [MCP 文件](https://modelcontextprotocol.io/)
- [MCP 規格](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP 溝通渠道](https://modelcontextprotocol.io/community/communication)
- [工作小組及興趣小組](https://modelcontextprotocol.io/community/working-interest-groups)
- [參考伺服器](https://github.com/modelcontextprotocol/servers)
- [官方 SDK 概覽](https://modelcontextprotocol.io/docs/sdk)
- [MCP Registry](https://modelcontextprotocol.io/registry/about)

### 社群資源

由社群維護的目錄，例如
[Awesome MCP Servers](https://github.com/wong2/awesome-mcp-servers) 和
[PulseMCP](https://www.pulsemcp.com/) 可協助你尋找專案，但它們並不能
證明伺服器安全、有人維護，或與你的主機相容。
請檢查其原始碼、發布記錄、所要求的權限和測試證據。
請使用官方溝通頁面尋找目前的討論渠道，
不要依賴未經核實的邀請或標籤。

## 為 MCP 作出貢獻

### 選擇合適的貢獻方式

「 <strong>結構描述</strong> 」描述資料的結構。「 <strong>回歸測試</strong> 」會在
先前出現的問題再次發生時捕捉到它。

| 貢獻類型 | 應包括的證據 |
| --- | --- |
| 規格或結構描述 | 問題、修訂版、小組討論、原型 |
| SDK 錯誤修正 | 確切版本、重現步驟、失敗的回歸測試 |
| 文件 | 有來源支持的修正、連結、可執行範例 |
| 新工具或伺服器 | 版本、結構描述、限制、測試、安裝方式 |
| 社群支援 | 不含私人資料的重現詳情 |

協定變更請參閱規格貢獻指南；SDK 錯誤請使用相關
SDK 的問題追蹤系統；文件修正則請遵循文件儲存庫的指南。
新伺服器可以存放在各自的儲存庫。

文件編寫、問題分類、測試、指導及無障礙改善
同樣是有價值的貢獻。請遵守各儲存庫的行為守則、
授權、貢獻要求，以及披露 AI 協助的政策。

### 規格貢獻流程

官方 [貢獻指南](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md)
要求提供具體的實作證據，並指示提案須經由
[規格增強提案 (SEP) 流程處理](https://modelcontextprotocol.io/community/sep-guidelines).
起草提案前，先與相關工作小組討論，並在將 SEP 提取要求標記為可供審核前
取得贊助。

截至查核日期，只有 `modelcontextprotocol` GitHub
組織的成員可以向規格儲存庫開啟提取要求。
非成員應使用其問題範本或工作小組，讓變更得到考慮。
這項限制並非適用於 SDK 或獨立
伺服器儲存庫的通則；請閱讀各自的指南。

### 設定目標儲存庫

處理規格工作時，請遵循目前的
[設定指示](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md#getting-started).
使用其 `.nvmrc` (Node 版本) 和鎖定檔中的 (相依性版本)，不要使用無關 SDK 的
執行環境要求。以下指令名稱已按
[`package.json` 下列位置的 `a9a4523`](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/a9a45238191648195b4ebff61afe88d9dfdc0a8b/package.json):

| 工作 | 上游指令碼 |
| --- | --- |
| 驗證 TypeScript 結構描述來源 | `npm run check:schema:ts` |
| 重新產生結構描述成品 | `npm run generate:schema` |
| 檢查文件 | `npm run check:docs` |
| 格式化原始碼和文件 | `npm run format` |
| 預覽文件 | `npm run serve:docs` |

本地 CSV 練習不會執行這些上游指令。有些指令需要
POSIX 相容的 shell，例如 Bash；請參閱上游指南以了解你的
環境。不要手動編輯產生的結構描述成品。

## 貢獻練習：本地 CSV 伺服器

MCP 工具是伺服器公開的操作，並非從
協定定義的「標準程式庫」衍生的子類別。本課程編寫的範例使用官方 Python SDK 的
，以及 `MCPServer` 和 `@mcp.tool()` API。

開啟 [可執行範例及設定指示](samples/python/README.md).
練習屬選修：你可以閱讀貢獻指引，然後直接繼續 Module 07，無須安裝任何內容。
它透過標準
輸入和輸出 (stdio)通訊，這是一種本機程序間的通訊渠道。
完整來源包括：

- [伺服器](../../../06-CommunityContributions/samples/python/csv_server.py)：摘要 CSV、按
  字面子字串篩選資料列，或將資料列轉換為 JSON 相容記錄。
- [客戶端](../../../06-CommunityContributions/samples/python/client.py)：透過 stdio 啟動伺服器，發送
  探索請求、列出其工具，並測試每項操作。
- [測試](../../../06-CommunityContributions/samples/python/test_csv_server.py)：驗證 CSV 行為、輸入限制、可見錯誤，
  以及實際的協定請求。

練習只接受 CSV 文字。它不會擷取 URL、讀取本機檔案、
載入模型，亦不需要 pandas。輸入上限為 16,384 個 UTF-8 位元組、
(一種字元編碼)、100 個資料列和 32 欄。它會拒絕
重複或空白標題，以及欄數不一致的資料列。CSV 值會保留為
字串：轉換不會推斷
數值類型、執行公式或修改檔案。

### 貢獻錯誤修正

假設 CSV 篩選器錯誤地將使用者的搜尋值視為正規
運算式。字面字元 `.` 便會匹配幾乎所有資料列，而非只匹配一個
句號。範例中的
[`test_literal_filter`](../../../06-CommunityContributions/samples/python/test_csv_server.py) 會透過實際工具呼叫
呈現預期行為。這是課程練習，並非聲稱官方 SDK 存在該錯誤。
（此處文字承接上句。）

要為現有專案作出貢獻：

1. 針對確切版本重現回報的行為。
2. 加入有針對性的回歸測試，確保修正前測試會失敗。
3. 作出最小幅度的修正，並執行專案規定的檢查。
4. 在 PR 中說明成因、預期行為和實際結果。

### 擴充工具

選擇一項改進，例如選取部分欄。定義
輸入/輸出契約，保留現有限制，拒絕未知欄，
並在更改實作前加入真實客戶端測試。不要為尚未實作的操作
回報成功。

伺服器目前已實作摘要、篩選和轉換。轉換
操作刻意沒有公開；新增它屬於擴充工作，
而非藏在成功回應背後的未完成流程。

### 了解目前的協定行為

MCP `2026-07-28` 會在每個請求中傳送版本、身分和功能；
它不會使用初始化交握或 MCP 工作階段 ID。請參閱
[版本控制與相容性](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

範例客戶端會發出 `server/discover` 請求，詢問伺服器支援哪些協定
版本和功能。它會驗證回覆並選取目標修訂版。固定版本的 Python 客戶端也可以使用本機建立的
探索結果，因此這項明確請求會檢查實際伺服器。接着它會
列出工具並透過 stdio 發出實際呼叫。
（此處文字承接上句。）

SDK 會根據工具的註解函式簽章產生並驗證輸入結構描述， (即
所接受引數的描述。應用程式) 仍會驗證 UTF-8 位元組和資料列限制。
無效的 CSV 會傳回錯誤工具結果，而非虛構資料或成功的
空回應。測試亦會檢查是否拒絕不受支援的協定修訂版。
（此處文字承接上句。）

## 建立及分享 MCP 伺服器

### 使用官方 SDK

SDK [概覽](https://modelcontextprotocol.io/docs/sdk) 提供各種語言
實作及其支援程度的連結。若使用其他語言，請參閱其最新範例和套件清單，
不要把 Python 類別名稱照搬成臆測的 API。
（此處文字承接上句。）

本模組的可執行範例使用 Python。若使用其他語言，請遵循其
SDK 貢獻指南，並在發布前核實所選版本。

### 分享程式碼和安裝指示

分享伺服器儲存庫時，應附有授權、固定版本的相依項目、可執行
原始碼、測試和 README。說明其傳輸方式、支援的協定
修訂版、輸入/輸出結構描述、錯誤情況、權限和資源限制。
區分本機 stdio 程序與遠端服務。

如要發佈 Python 套件，請遵循
[Python Packaging User Guide](https://packaging.python.org/en/latest/tutorials/packaging-projects/).
使用其目前的 `pyproject.toml` 工作流程，並在乾淨環境中測試安裝已建置的
成品。不要假設匯入虛構的
`mcp_tools` 或 `mcp_server` 套件便會實作 MCP SDK。此處使用的官方 SDK
相依項目是 `mcp`.

本練習不會發布套件、提交 Registry 清單，或部署
遠端服務。發布需要你自己的套件識別資訊、憑證，
以及發布審核。切勿將憑證放入原始碼或記錄。

### 使用現有的 MCP Registry

官方 [MCP Registry](https://modelcontextprotocol.io/registry/about)
已提供伺服器中繼資料探索功能。它會連結至套件或遠端
伺服器；它不是套件主機，也不是個別工具呼叫的登錄庫。
目前文件將它標示為預覽版，因此提交中繼資料前，請先查看最新的結構描述和
[發布指南](https://modelcontextprotocol.io/registry/quickstart)
。

對於社群專案，可考慮改善文件，或根據其文件化 API 建立
唯讀目錄。不要把記憶體內的 CRUD 示範誤當作正式登錄庫。發布和刪除需要身分
驗證、授權、持久儲存、防濫用控制，以及
負責營運的人員。Registry 清單不能取代伺服器審核。
（此處文字承接上句。）

### 實驗：探索不等於信任

[探索不等於信任](discover-vs-trust/README.md) (45–60 分鐘，
另加 15 分鐘選修內容) 會比較 Registry 清單、Server
Card、 `server/discover`和 `tools/list`。你會根據固定版本的結構描述及其套件中繼資料驗證本機 `server.json`
項目，固定工具定義，以便描述變更時重新取得批准，並將探索與
權限分開。
中的 [擴充功能比較](discover-vs-trust/extensions-comparison.md)
會標示 Skills、Server Cards 和 Events 已發布的生命週期階段。
不會向真實 Registry 發布任何內容。

## 協作與分享的最佳做法

保持提取要求聚焦，並以建設性的態度回應審核意見。有效的
審核會檢查：

- **清晰度:** 其他貢獻者能否安裝並理解範例？
- **正確性:** 測試是否涵蓋真實協定行為和失敗情況？
- **相容性:** 是否清楚列明 SDK、執行環境和協定修訂版？
- **權限:** 資料存取、外部呼叫和副作用是否清楚說明？
- **完整性:** 是否記錄相依項目、限制和指令？

請透過目標專案的安全政策，私下回報安全問題。不要在公開問題或 PR 中
放入未披露的細節、權杖、私人 CSV 資料或敏感的
重現記錄。

## 重點摘要

- 選擇合適的儲存庫，並遵循其最新的貢獻流程。
- 使用官方 SDK API，並如實標明課程範例。
- 透過真實傳輸方式測試成功操作和失敗情況。
- 分享可重現的證據，不要聲稱未執行的範例能正常運作。
- 區分套件發佈、伺服器探索和工具呼叫。

## 檢查你是否理解

1. 伺服器對字面值篩選器傳回錯誤的資料列。你會在哪裏回報
   這個問題？哪些證據有助維護者重現問題？
2. 為甚麼登錄表中的項目不能證明伺服器可以安全執行？
3. 為甚麼範例會明確要求 `server/discover`?

<details>
<summary>建議答案</summary>

1. 使用該伺服器的問題追蹤器，並附上其版本、一份小型且不含敏感資料的
   輸入、預期結果、實際結果，以及重現步驟。
2. 登錄表只會介紹伺服器；它不會獨立驗證伺服器的程式碼、
   權限、維護狀況或相容性。
3. 這個要求會檢查實際伺服器所宣告的版本和功能，
   而不是依賴用戶端在本機建立的探索結果。

</details>

如要練習，請進行 [選做的 CSV 練習](samples/python/README.md)，然後
試試 [擴充工具](#extend-the-tool)中的改進。如果你分享一項
改動，請遵循目標專案的貢獻政策。

## 其他資源

- [Python SDK `v2.3.0` 原始碼](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Python SDK 貢獻指南](https://github.com/modelcontextprotocol/python-sdk/blob/main/CONTRIBUTING.md)
- [MCP 社群專案](https://github.com/topics/model-context-protocol)

## 下一步

上一節： [進階主題](../05-AdvancedTopics/README.md) |
選做練習： [本機 CSV 範例](samples/python/README.md) |
下一節： [早期採用的經驗教訓](../07-LessonsfromEarlyAdoption/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->