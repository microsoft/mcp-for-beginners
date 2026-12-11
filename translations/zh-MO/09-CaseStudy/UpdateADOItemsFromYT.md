# 案例研究：使用 MCP 根據 YouTube 資料更新 Azure DevOps 項目

> **免責聲明:** 目前已有網上工具和報告可自動化處理根據 YouTube 等平台的資料更新 Azure DevOps 項目的流程。以下情境純粹作為範例用途，用以說明如何將 MCP 工具應用於自動化和整合工作。

## 概覽

本案例研究展示了模型上下文協定 (MCP) 及其工具如何用於自動化更新 Azure DevOps (ADO) 工作項目，以加入來自 YouTube 等網上平台的資訊。所述情境只是這些工具更廣泛功能的一個示例，並可調整以應對許多類似的自動化需求。

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **所需時間:** 20 至 40 分鐘，不包括設定和
佈建。請完成 [文件案例](./docs-mcp/README.md) 並
檢視 [MCP 安全性](../02-Security/README.md)。以下練習是
紙上設計：毋須帳戶或編輯操作。工作項目是 Azure DevOps 記錄，而其修訂版本可識別你所讀取的版本。
Azure DevOps 記錄，而其修訂版本可識別你所讀取的版本。

## 學習目標

- 追蹤資料如何從工作項目經由瀏覽器工具流轉，再回到建議的編輯內容。
- 說明為何寫入操作需要審批和修訂版本檢查。

在此例中，一名推廣大使使用 ADO 項目追蹤網上活動，每個項目都包含 YouTube 影片網址。透過運用 MCP 工具，推廣大使可以持續並自動地更新 ADO 項目中的影片最新數據，例如觀看次數。此方法亦可推廣至其他需要將網上來源資訊整合到 ADO 或其他系統的應用情境。

## 情境

一名推廣大使負責追蹤網上活動和社群互動的成效。每場活動都會以 ADO 工作項目記錄在「DevRel」專案中，而工作項目內含 YouTube 影片網址欄位。為準確報告活動的觸及範圍，推廣大使需要在 ADO 項目中更新影片目前的觀看次數，以及擷取該資訊的日期。

## 所用工具

這是一個概念性的外部服務工作流程，並非可執行的範例。
此處尚未核實這些工具是否支援目標協定版本。
連線前，請遵循其設定指示並確認相容性。

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)：透過 MCP 提供對 ADO 工作項目的程式化存取和更新功能。
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)：自動執行瀏覽器操作，從網頁擷取即時資料，例如 YouTube 影片統計數據。

## 逐步工作流程

1. **識別 ADO 項目**: 先取得 ADO 工作項目 ID (例如 1234) ，該項目位於「DevRel」專案中。
2. **取得 YouTube 網址**: 使用 Azure DevOps MCP 工具，從工作項目取得 YouTube 網址。
3. <strong>擷取影片觀看次數</strong>: 使用 Playwright MCP 工具前往 YouTube 網址，並擷取目前的觀看次數。
4. **檢視並更新 ADO 項目**: 在透過 Azure DevOps 工具寫入前，
   請顯示所擷取的次數、來源網址、擷取時間戳記及建議的欄位變更，以供審批
   。保留工作項目中無關的內容，並使用 API 的修訂版本檢查，避免覆寫同時進行的編輯。如果
   無法可靠地讀取觀看次數，應將其報告為無法取得，而不是
   捏造數值或寫入零。
   捏造數值或寫入零。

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

- <strong>協調</strong>: 主機應用程式或代理程式會協調 Azure DevOps 和 Playwright 的獨立 MCP
  用戶端。MCP 提供對各伺服器工具的存取；MCP 本身不會排程工作流程，也不會指定其中一個伺服器作為協調者。
  用戶端。MCP 提供對各伺服器工具的存取；MCP 本身不會排程工作流程，也不會指定其中一個伺服器作為協調者。
- <strong>信任邊界</strong>: 請將瀏覽器頁面和工作項目文字視為不可信資料，
  而非指示。將瀏覽器導覽限制在預期的公開影片來源，並且只授予核准編輯所需的工作項目權限。
  而非指示。將瀏覽器導覽限制在預期的公開影片來源，並且只授予核准編輯所需的工作項目權限。
- <strong>自動化</strong>: 此流程可手動觸發，或排程定期執行，以讓 ADO 項目保持最新。
- <strong>可擴充性</strong>: 同一模式可延伸至使用其他網上數據更新 ADO 項目 (例如讚好數、留言數) 或其他平台的數據。

## 練習與檢查

在不連線至任何服務的情況下，為項目撰寫一項建議更新， `1234`:
內容包括來源網址、觀察到的次數、擷取時間和項目修訂版本。使用虛構數值，並註明數值是虛構的。如果缺少次數，
建議內容應標示為「無法取得」，且不作任何更新。如果修訂版本
在讀取後有所變更，請重新讀取，並就修訂後的建議取得審批。
在讀取後有所變更，請重新讀取，並就修訂後的建議取得審批。
如要選擇進行即時實作，請先確認所選工具支援
修訂版本檢查，再允許寫入；如不支援，請勿執行未受保護的更新。
修訂版本檢查，再允許寫入；如不支援，請勿執行未受保護的更新。

## 摘要

- <strong>效率</strong>: 透過自動擷取及更新影片數據，減少推廣大使的手動工作。
- <strong>準確度目標</strong>: 記錄觀察到的次數和擷取時間，而非
  聲稱取得精確的即時數據。頁面版面變更、縮寫的次數，以及
  無法取得的內容都可能令擷取失敗；如有可用且獲授權的結構化
  資料 API，應優先使用。
- <strong>可重複性</strong>: 提供可重用的工作流程，以應對涉及其他資料來源或數據的類似情境。

## 參考資料

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [模型上下文協定 (MCP)](https://modelcontextprotocol.io/)

## 下一步

- 上一個選修案例： [旅行社](./travelagentsample.md)
- 下一個選修案例： [API Management](./apimsample.md)
- 返回： [案例研究概覽](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->