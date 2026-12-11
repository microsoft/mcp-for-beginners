# 案例研究：使用 MCP 從 YouTube 資料更新 Azure DevOps 項目

> **免責聲明:** 目前已有線上工具和報告可自動化使用 YouTube 等平台的資料更新 Azure DevOps 項目。以下情境純粹是範例用途，旨在說明如何將 MCP 工具應用於自動化和整合工作。

## 概覽

本案例研究示範模型情境協定 (MCP) 及其工具如何用來自動化更新 Azure DevOps (ADO) 工作項目，並填入來自 YouTube 等線上平台的資訊。此情境僅是這些工具更廣泛功能的一個示例，可調整應用於許多類似的自動化需求。

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **時間:** 20–40 分鐘，不含設定和
佈建時間。請完成 [文件案例](./docs-mcp/README.md) 並
檢視 [MCP 安全性](../02-Security/README.md)。以下練習是
紙上設計：不需要帳戶，也不需要進行編輯。工作項目是
Azure DevOps 記錄，而其修訂版本可識別您讀取的版本。

## 學習目標

- 追蹤資料如何從工作項目經由瀏覽器工具處理，再回到建議的編輯內容。
- 說明為何核准和修訂版本檢查對寫入操作至關重要。

在此範例中，一位開發者倡議者使用 ADO 項目追蹤線上活動，每個項目都包含 YouTube 影片網址。透過運用 MCP 工具，這位開發者倡議者可以用可重複且自動化的方式，讓 ADO 項目保持最新的影片指標，例如觀看次數。此方法也可推廣至其他需要將線上來源資訊整合到 ADO 或其他系統的使用情境。

## 情境

一位開發者倡議者負責追蹤線上活動和社群參與的影響。每場活動都會記錄為「DevRel」專案中的 ADO 工作項目，且工作項目包含 YouTube 影片網址欄位。為了準確回報活動觸及人數，這位開發者倡議者需要在 ADO 項目中更新影片目前的觀看次數，以及擷取此資訊的日期。

## 使用的工具

這是概念性的外部服務工作流程，不是可執行的範例。
此處尚未確認這些工具是否支援目標協定修訂版本。
請依照其設定說明操作，並在連線前確認相容性。

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)：透過 MCP 提供對 ADO 工作項目的程式化存取和更新功能。
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)：自動執行瀏覽器操作，以擷取網頁上的即時資料，例如 YouTube 影片統計資料。

## 逐步工作流程

1. **識別 ADO 項目**: 從 ADO 工作項目 ID 開始 (例如 1234) （位於「DevRel」專案中）。
2. **取得 YouTube 網址**: 使用 Azure DevOps MCP 工具，從工作項目取得 YouTube 網址。
3. <strong>擷取影片觀看次數</strong>: 使用 Playwright MCP 工具前往 YouTube 網址，並擷取目前的觀看次數。
4. **檢視並更新 ADO 項目**: 在寫入前，顯示擷取到的次數、來源網址、
   擷取時間戳記和建議的欄位變更，以供核准
   再透過 Azure DevOps 工具寫入。保留工作項目中無關的內容，並
   使用 API 的修訂版本檢查，避免覆寫同時進行的編輯。如果
   無法可靠讀取觀看次數，請回報為無法取得，而不是
   捏造數值或寫入零。

## 範例提示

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
  用戶端。MCP 提供存取各伺服器工具的功能；
  但 MCP 本身不會排定工作流程，也不會讓其中一個伺服器負責協調。
- <strong>信任邊界</strong>: 將瀏覽器頁面和工作項目文字視為不受信任的資料，
  而非指令。將瀏覽器導覽限制在預期的公開影片
  來源，並僅授予已核准編輯所需的工作項目權限。
- <strong>自動化</strong>: 此流程可手動觸發，也可排程定期執行，以讓 ADO 項目保持最新。
- <strong>擴充性</strong>: 同樣的模式可擴充至使用其他線上指標更新 ADO 項目 (例如喜歡次數、留言) 或其他平台的資料。

## 練習與檢查

在不連線至任一服務的情況下，為項目撰寫一份建議更新內容 `1234`:
包含來源網址、觀察到的次數、擷取時間，以及項目的
修訂版本。請使用虛構值並標明是虛構的。如果沒有次數，
建議內容應註明「無法取得」，且不進行任何更新。如果修訂版本
在讀取後有所變更，請重新讀取，並取得對修訂後建議內容的核准。
若要選擇性地進行即時實作，請先確認所選工具支援
修訂版本檢查，再允許寫入；若不支援，請勿進行
沒有保護措施的更新。

## 摘要

- <strong>效率</strong>: 透過自動擷取和更新影片指標，減少開發者倡議者的手動作業。
- <strong>準確性目標</strong>: 記錄觀察到的次數和擷取時間，而非
  聲稱這是精確的即時指標。頁面版面變更、縮寫後的次數，以及
  無法取得的內容，都可能導致擷取失敗；若有經授權的結構化
  資料 API，請優先使用。
- <strong>可重複性</strong>: 提供可重複使用的工作流程，適用於涉及其他資料來源或指標的類似情境。

## 參考資料

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [模型情境協定 (MCP)](https://modelcontextprotocol.io/)

## 接下來

- 上一個選用案例： [旅行社](./travelagentsample.md)
- 下一個選用案例： [API Management](./apimsample.md)
- 返回： [案例研究總覽](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->