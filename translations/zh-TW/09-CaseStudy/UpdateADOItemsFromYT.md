# 案例研究：使用 MCP 根據 YouTube 資料更新 Azure DevOps 項目

> **免責聲明:** 目前已有線上工具和報告可自動化將 YouTube 等平台的資料更新至 Azure DevOps 項目的流程。以下情境僅作為範例用途，用來說明如何將 MCP 工具應用於自動化與整合工作。

## 概述

本案例研究示範 Model Context Protocol (MCP) 及其工具如何用於自動化更新 Azure DevOps (ADO) 工作項目，並填入 YouTube 等線上平台提供的資訊。此情境僅用來說明這些工具的廣泛功能，並可調整應用於許多類似的自動化需求。

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **時間:** 20–40 分鐘，不含設定和
佈建時間。請完成 [文件案例](./docs-mcp/README.md) 並
檢視 [MCP 安全性](../02-Security/README.md)。以下練習是
紙上設計：不需要帳戶或進行任何編輯。工作項目是
Azure DevOps 記錄，其修訂版本可識別您讀取的版本。

## 學習目標

- 追蹤資料如何從工作項目流經瀏覽器工具，再回到提議的編輯內容。
- 說明核准與修訂版本檢查為何對寫入作業很重要。

在此範例中，倡議人使用 ADO 項目追蹤線上活動，每個項目都包含 YouTube 影片網址。透過 MCP 工具，倡議人可以持續並自動化地將最新影片指標（例如觀看次數）更新至 ADO 項目。此方法也可延伸至其他需要將線上來源資訊整合至 ADO 或其他系統的使用情境。

## 情境

一位倡議人負責追蹤線上活動與社群互動的成效。每場活動都記錄為「DevRel」專案中的 ADO 工作項目，且工作項目包含 YouTube 影片網址欄位。為了準確回報活動觸及範圍，倡議人需要將目前的影片觀看次數以及擷取資訊的日期更新至 ADO 項目。

## 使用的工具

這是概念性的外部服務工作流程，並非可執行的範例。
此處尚未確認這些工具是否支援目標通訊協定版本。
請依照其設定指示操作，並在連線前確認相容性。

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)：透過 MCP，以程式方式存取及更新 ADO 工作項目。
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)：自動執行瀏覽器操作，以擷取網頁上的即時資料，例如 YouTube 影片統計資料。

## 逐步工作流程

1. **找出 ADO 項目**: 從 ADO 工作項目 ID 開始 (例如，1234) 位於「DevRel」專案中。
2. **取得 YouTube 網址**: 使用 Azure DevOps MCP 工具，從工作項目取得 YouTube 網址。
3. <strong>擷取影片觀看次數</strong>: 使用 Playwright MCP 工具前往 YouTube 網址，並擷取目前的觀看次數。
4. **檢視並更新 ADO 項目**: 在透過 Azure DevOps 工具寫入前，先顯示擷取到的觀看次數、來源網址、
   擷取時間戳記及提議的欄位變更，以供核准
   。保留工作項目中與此無關的內容，並
   使用 API 的修訂版本檢查，避免覆寫並行編輯。如果
   無法可靠讀取觀看次數，請回報為無法取得，而不要
   捏造數值或寫入 0。

## 提示範例

```text
- Work with the ADO Item ID: 1234
- The project is '2025-Awesome'
- Get the YouTube URL for the ADO item
- Use Playwright to get the current views from the YouTube video
- Show the source URL, view count, timestamp, and proposed change for my approval
- Update only after approval, preserving unrelated fields and checking the item revision
```

## Mermaid 流程圖

```mermaid
flowchart TD
    A[Start: Advocate identifies ADO Item ID] --> B[Get YouTube URL from ADO Item using Azure DevOps MCP]
    B --> C[Extract current video views using Playwright MCP]
    C --> R[Review source, count, timestamp, and proposed field change]
    R --> P{Human approves?}
    P -- Yes --> D[Update only the approved field with a revision check]
    P -- No --> E[End without changes]
    D --> E
```

## 技術實作

- <strong>協調</strong>: 主應用程式或代理程式會協調 Azure DevOps 和 Playwright 的個別 MCP
  用戶端。MCP 提供存取各伺服器工具的能力；它本身不會排程工作流程，
  也不會讓其中一部伺服器負責協調其他伺服器。
- <strong>信任邊界</strong>: 將瀏覽器頁面和工作項目文字視為不受信任的資料，
  而非指示。將瀏覽器導覽限制在預期的公開影片
  來源，並且只授予核准編輯所需的工作項目權限。
- <strong>自動化</strong>: 此流程可由手動觸發，也可排定為定期執行，以讓 ADO 項目保持最新。
- <strong>擴充性</strong>: 同樣的模式可延伸用來更新 ADO 項目的其他線上指標 (例如，按讚數、留言數) 或其他平台的指標。

## 練習與檢查

在不連線至任一服務的情況下，為項目撰寫一份更新提案 `1234`:
包含來源網址、觀察到的次數、擷取時間，以及項目的
修訂版本。使用虛構值並明確標示為虛構。如果缺少次數，
提案應標示為「無法取得」，且不進行更新。如果修訂版本在
讀取後有所變更，請重新讀取，並取得對修訂後提案的核准。
若要選擇性地進行即時實作，請先確認所選工具支援
修訂版本檢查，再允許寫入；若不支援，請勿進行
未受保護的更新。

## 摘要

- <strong>效率</strong>: 透過自動擷取及更新影片指標，減少倡議人的手動作業。
- <strong>準確性目標</strong>: 記錄觀察到的次數與擷取時間，而非
  宣稱這是精確的即時指標。頁面版面變更、縮寫的計數，以及
  無法取得的內容都可能導致擷取失敗；若有經授權的結構化
  資料 API，請優先使用。
- <strong>可重複性</strong>: 提供可重複使用的工作流程，適用於涉及其他資料來源或指標的類似情境。

## 參考資料

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)

## 接下來

- 上一個選修案例： [旅行社](./travelagentsample.md)
- 下一個選修案例： [API Management](./apimsample.md)
- 返回： [案例研究總覽](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->