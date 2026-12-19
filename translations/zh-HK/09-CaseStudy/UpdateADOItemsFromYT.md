# 案例研究：使用 MCP 根據 YouTube 數據更新 Azure DevOps 項目

> **免責聲明:** 現有網上工具和報告可自動化將 YouTube 等平台的數據用於更新 Azure DevOps 項目的流程。以下情境純粹是示例用途，用以說明如何將 MCP 工具應用於自動化和整合工作。

## 概覽

本案例研究示範模型上下文協定 (MCP) 及其工具如何用於自動化更新 Azure DevOps (ADO) 工作項目，並使用 YouTube 等網上平台的資料。所述情境只是這些工具廣泛功能的一個示例，亦可按需要調整，以應對許多類似的自動化需求。

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **時間:** 20–40 分鐘，不包括設定和
佈建。請完成 [文件案例](./docs-mcp/README.md) 以及
閱讀 [MCP 安全性](../02-Security/README.md)。以下練習是一項
紙上設計：無須帳戶或進行任何編輯。工作項目是 Azure DevOps 記錄，而其修訂版本用來識別你讀取的版本。
學習目標

## 概覽

- 追蹤資料如何從工作項目經由瀏覽器工具流轉，再回到建議的編輯內容。
- 說明為何核准和修訂版本檢查對寫入操作十分重要。

在此例子中，一名倡導專員使用 ADO 項目追蹤網上活動，每個項目都包含 YouTube 影片網址。透過運用 MCP 工具，倡導專員可以重複且自動化地更新 ADO 項目中的最新影片數據，例如觀看次數。此方法亦可推廣至其他需要將網上來源資訊整合至 ADO 或其他系統的用途。

## 情境

一名倡導專員負責追蹤網上活動及社群參與的成效。每場活動均記錄為「DevRel」專案中的 ADO 工作項目，而工作項目內有一個欄位用來填寫 YouTube 影片網址。為準確匯報活動的觸及率，倡導專員需要在 ADO 項目中更新影片目前的觀看次數，以及擷取該資訊的日期。

## 所用工具

這是概念性的外部服務工作流程，並非可執行的示例。
此處尚未核實這些工具是否支援目標協定版本。
連線前，請依照其設定指示操作並確認相容性。

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)：透過 MCP 提供以程式方式存取及更新 ADO 工作項目的功能。
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)：自動執行瀏覽器操作，以擷取網頁上的即時數據，例如 YouTube 影片統計資料。

## 逐步工作流程

1. **識別 ADO 項目**: 先找出 ADO 工作項目 ID (例如 1234) 以及所屬的「DevRel」專案。
2. **擷取 YouTube 網址**: 使用 Azure DevOps MCP 工具，從工作項目取得 YouTube 網址。
3. <strong>擷取影片觀看次數</strong>: 使用 Playwright MCP 工具前往 YouTube 網址並擷取目前的觀看次數。
4. **檢視並更新 ADO 項目**: 在寫入前，先顯示擷取到的次數、來源網址、
   擷取時間戳記及建議的欄位變更，以供核准
   再透過 Azure DevOps 工具寫入。保留工作項目中無關的內容，並
   使用 API 的修訂版本檢查，避免覆寫並行編輯。如果
   無法可靠地讀取觀看次數，請報告為無法取得，而不要
   捏造數值或寫入零。

## 提示詞示例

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

- <strong>協調</strong>: 主機應用程式或代理程式會協調 Azure DevOps 和 Playwright 的獨立 MCP
  用戶端。MCP 提供存取各伺服器工具的功能；
  但本身不會安排工作流程，也不會令任何一部伺服器成為協調者。
- <strong>信任邊界</strong>: 請將瀏覽器頁面和工作項目文字視為不可信資料，
  而非指示。將瀏覽器導覽限制在預期的公開影片
  來源，並只授予已核准編輯所需的工作項目權限。
- <strong>自動化</strong>: 此流程可由手動觸發，或安排定期執行，以保持 ADO 項目更新。
- <strong>可擴充性</strong>: 同一模式可延伸至使用其他網上指標更新 ADO 項目 (例如讚好、留言) 或其他平台的數據。

## 練習與檢查

在不連接任何一項服務的情況下，為項目撰寫一份建議更新 `1234`:
當中包括來源網址、觀察到的次數、擷取時間，以及項目的
修訂版本。請使用虛構數值並標明是虛構數值。如果缺少次數，
你的建議應標示為「無法取得」，而且不作任何更新。如果修訂版本
在讀取後有所變更，請重新讀取並就修訂後的建議取得核准。
如要選擇進行即時實作，請先確認所選工具支援
修訂版本檢查，然後才允許寫入；如不支援，請勿進行
未受保護的更新。

## 摘要

- <strong>效率</strong>: 透過自動擷取和更新影片數據，減少倡導專員的手動工作。
- <strong>準確度目標</strong>: 記錄觀察到的次數和擷取時間，而非
  聲稱這是精確的即時數據。頁面版面變更、縮寫的數值，以及
  無法取得的內容都可能令擷取失敗；如有經授權的結構化
  數據 API，應優先使用。
- <strong>可重複性</strong>: 為涉及其他數據來源或指標的類似情境，提供可重用的工作流程。

## 參考資料

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [模型上下文協定 (MCP)](https://modelcontextprotocol.io/)

## 下一步

- 上一個選修案例： [旅遊代理](./travelagentsample.md)
- 下一個選修案例： [API Management](./apimsample.md)
- 返回： [案例研究總覽](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->