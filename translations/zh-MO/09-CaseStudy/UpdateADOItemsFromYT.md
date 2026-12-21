# 案例研究：使用 MCP 根據 YouTube 資料更新 Azure DevOps 項目

> **免責聲明:** 目前已有網上工具和報告可自動使用 YouTube 等平台的資料更新 Azure DevOps 項目。以下情境純粹作為示例用途，以說明如何將 MCP 工具應用於自動化及整合工作。

## 概覽

本案例研究展示一個範例，說明如何使用 Model Context Protocol (MCP) 及其工具，自動更新 Azure DevOps (ADO) 工作項目，並從 YouTube 等網上平台取得相關資訊。此情境只是這些工具更廣泛功能的一個示例，亦可應用於許多類似的自動化需求。

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **所需時間:** 20–40 分鐘，不包括設定及
配置。請完成 [文件案例](./docs-mcp/README.md) 並
閱讀 [MCP 安全性](../02-Security/README.md)。以下練習是一項
紙上設計：毋須帳戶或進行任何修改。工作項目是 Azure DevOps 記錄，而其修訂版本標示了你所讀取的版本。
在此範例中，一名倡導者使用 ADO 項目追蹤網上活動，而每個項目都包含 YouTube 影片網址。透過運用 MCP 工具，倡導者可以自動且重複地更新 ADO 項目中的最新影片指標，例如觀看次數。此方法亦可推廣至其他需要將網上來源資訊整合至 ADO 或其他系統的應用情境。

## 學習目標

- 追蹤資料如何從工作項目傳送至瀏覽器工具，再返回成為建議的修改。
- 說明為何寫入操作需要審批及修訂版本檢查。

在此範例中，一名倡導者使用 ADO 項目追蹤網上活動，而每個項目都包含 YouTube 影片網址。透過運用 MCP 工具，倡導者可以自動且重複地更新 ADO 項目中的最新影片指標，例如觀看次數。此方法亦可推廣至其他需要將網上來源資訊整合至 ADO 或其他系統的應用情境。

## 情境

一名倡導者負責追蹤網上活動及社群交流的影響。每場活動都會在「DevRel」專案中記錄為 ADO 工作項目，而工作項目包含 YouTube 影片網址欄位。為準確報告活動的觸及範圍，倡導者需要使用目前的影片觀看次數，以及擷取該資料的日期更新 ADO 項目。

## 所用工具

這是一個概念性的外部服務工作流程，並非可執行的範例。
此處尚未確認這些工具是否支援目標協定修訂版本。
請遵循其設定指示，並在連線前確認相容性。

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)：透過 MCP 提供以程式方式存取及更新 ADO 工作項目的功能。
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)：自動執行瀏覽器操作，從網頁擷取即時資料，例如 YouTube 影片統計數據。

## 逐步工作流程

1. **識別 ADO 項目**: 先找出 ADO 工作項目 ID (例如 1234) ，並確認其位於「DevRel」專案中。
2. **取得 YouTube 網址**: 使用 Azure DevOps MCP 工具，從工作項目取得 YouTube 網址。
3. <strong>擷取影片觀看次數</strong>: 使用 Playwright MCP 工具前往 YouTube 網址，並擷取目前的觀看次數。
4. **檢閱並更新 ADO 項目**: 在寫入前，顯示已擷取的觀看次數、來源網址、
   擷取時間戳記及擬議的欄位變更，以供審批
   再透過 Azure DevOps 工具寫入。保留工作項目中無關的內容，並
   使用 API 的修訂版本檢查，避免覆蓋並行修改。如果
   無法可靠地讀取觀看次數，請報告為無法提供，而不要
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

- <strong>協調</strong>: 主機應用程式或代理負責協調 Azure DevOps 和 Playwright 的不同 MCP
  用戶端。MCP 提供存取各伺服器工具的功能；它本身不會排程工作流程，亦不會指定任何一部伺服器作為協調者。
  信任邊界
- **將瀏覽器頁面及工作項目文字視為不可信資料，**: 而非指示。限制瀏覽器只前往預期的公開影片
  來源，並只授予完成已審批修改所需的工作項目權限。
  自動化
- **此流程可手動觸發，亦可排程定期執行，以保持 ADO 項目更新。**: 可擴充性
- **同一模式可延伸至使用其他網上指標更新 ADO 項目**: 例如讚好數、留言數 (，或從其他平台取得的指標。) 練習與檢查

## 在不連線至任何一項服務的情況下，為項目撰寫一份擬議更新

包括來源網址、觀察到的數量、擷取時間，以及項目的 `1234`:
修訂版本。使用虛構數值並註明其為虛構。如果缺少數量，
你的建議應標示為「無法提供」，且不要進行更新。如果讀取後
修訂版本有所變更，請重新讀取並就修訂後的建議取得審批。
如要選擇進行即時實作，請先確認所選工具支援
修訂版本檢查，然後才允許寫入；若不支援，請勿進行
未受保護的更新。
摘要

## 效率

- **透過自動擷取及更新影片指標，減少倡導者的手動工作。**: 準確性目標
- **記錄觀察到的數量及擷取時間，而非**: 聲稱這是精確的即時指標。頁面版面變更、縮寫數量及
  無法取得的內容都可能妨礙擷取；如有可用的授權
  結構化資料 API，應優先使用。
  可重複使用
- **為涉及其他資料來源或指標的類似情境提供可重用的工作流程。**: 參考資料

## Azure DevOps MCP

- [Playwright MCP](https://github.com/microsoft/azure-devops-mcp)
- [Model Context Protocol](https://github.com/microsoft/playwright-mcp)
- [MCP (下一步)](https://modelcontextprotocol.io/)

## 上一個選修案例：

- 旅行代理 [下一個選修案例：](./travelagentsample.md)
- API Management [返回：](./apimsample.md)
- 案例研究概覽 [案例研究概覽](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->