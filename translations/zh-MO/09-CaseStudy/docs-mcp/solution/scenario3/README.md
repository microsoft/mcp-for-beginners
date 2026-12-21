# 情境 3：在 VS Code 中使用 MCP 伺服器的編輯器內文件

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此可選分支的 [文件案例](../../README.md) 屬於
中級程度，預計需時 45 至 90 分鐘，不包括設定時間。
請先完成本機 Python 搜尋。你需要 VS Code、GitHub Copilot
使用權限、網絡連線，以及一個可建立
workspace-root `.mcp.json`的工作區。原生 Copilot 設定會選取遠端
伺服器；它不會在本機安裝該伺服器。

## 概覽

**相容性注意事項 (2026 年 12 月 3 日):** 公開的 Learn 端點在直接 SDK 檢查中拒絕了
現代版 `server/discover` 。
[Python 情境](../python/README.md) 提供可正常運作的本機 MCP 2026-07-28
示範，以及明確標示為外部舊版的練習。VS Code 會選用其
自身相容的修訂版本；此設定不會強制支援現代版。
新設定請使用 Copilot 原生 `mcpServers` 設定。較舊的
`.vscode/mcp.json` 檔案採用由編輯器管理的 `servers` 格式，以配合 Local
測試框架的相容性；請勿將其用於新的 Copilot 設定。此處並未測試圖形介面
步驟，而截圖展示的是較早期的設定流程。

在此情境中，你將學習如何透過 MCP 伺服器，將 Microsoft Learn Docs 直接整合至 Visual Studio Code 環境。你無須再不斷切換瀏覽器分頁搜尋文件，而是可以直接在編輯器內存取、搜尋及參考官方文件。這種方式可簡化工作流程，讓你保持專注，並與 GitHub Copilot 等工具無縫整合。

- 無須離開編碼環境，即可在 VS Code 內搜尋及閱讀文件。
- 參考文件，並直接在 README 或課程檔案中插入連結。
- 將 GitHub Copilot 與 MCP 配合使用，打造流暢的 AI 文件工作流程。

## 學習目標

完成本章後，你將了解如何在 VS Code 中設定及使用 MCP 伺服器，以改善文件處理和開發工作流程。你將能夠：

- 設定工作區，以使用 MCP 伺服器查找文件。
- 直接在 VS Code 內搜尋及插入文件。
- 結合 GitHub Copilot 與 MCP 的強大功能，打造更高效、由 AI 輔助的工作流程。

這些技能有助你保持專注、提升文件質素，並提高身為開發人員或技術撰寫人員的工作效率。

## 解決方案

要在編輯器內存取文件，你將按照一系列步驟，將 MCP 伺服器與 VS Code 及 GitHub Copilot 整合。此解決方案適合課程作者、文件撰寫人員及開發人員，讓他們在處理文件及使用 Copilot 時能專注於編輯器。

- 撰寫課程或專案文件時，快速在 README 中加入參考連結。
- 使用 Copilot 產生程式碼，並透過 MCP 即時尋找及引用相關文件。
- 專注於編輯器中，提升工作效率。

### 逐步指南

如要開始，請按照以下步驟操作。在
啟用伺服器的工具前，先檢查伺服器及其權限；並將傳回的文件視為資料，而非指示。

1. **新增原生 Copilot 設定:**
   在專案根目錄中，建立 `.mcp.json` 並加入以下設定，
   或使用 **MCP: Add Server** ，並在 VS Code 中選取 **Copilot Global**:
   ```json
   {
     "mcpServers": {
       "LearnDocsMCP": {
         "type": "http",
         "url": "https://learn.microsoft.com/api/mcp"
       }
     }
   }
   ```
   此設定會指示 Copilot 如何連線至
   [`Microsoft Learn Docs MCP server`](https://github.com/MicrosoftDocs/mcp).
   隨附的 [`mcp.json`](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) 則使用由編輯器管理的 `servers`
   結構描述，僅供現有 Local 測試框架相容性使用。請勿將其複製為
   原生 workspace-root `.mcp.json`；請改用上方的範例。
   
   ![較早期由編輯器管理的設定，展示 .vscode 資料夾中的 mcp.json 檔案](../../../../../../translated_images/zh-MO/step1-mcp-json.c06a007fccc3edfa.webp)
    
2. **開啟 GitHub Copilot Chat 面板:**
   如果尚未安裝 GitHub Copilot 擴充功能，請前往 VS Code 中的「擴充功能」檢視並安裝。你可以直接從 [Visual Studio Code Marketplace](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat)下載。然後從側邊欄開啟 Copilot Chat 面板。

   ![步驟 2：開啟 Copilot Chat 面板](../../../../../../translated_images/zh-MO/step2-copilot-panel.f1cc86e9b9b8cd1a.webp)

3. **啟用代理程式模式並驗證工具:**
   在 Copilot Chat 面板中啟用代理程式模式。

   ![步驟 3：啟用代理程式模式並驗證工具](../../../../../../translated_images/zh-MO/step3-agent-mode.cdc32520fd7dd1d1.webp)

   啟用代理程式模式後，確認 MCP 伺服器的文件搜尋
   工具可供使用。然後執行唯讀搜尋並檢查其輸出：
   確認呼叫成功。如果
   用戶端有回報協商出的通訊協定版本，請檢查該版本；否則，請將版本視為未知。
   
   ![步驟 3：驗證 MCP 伺服器工具](../../../../../../translated_images/zh-MO/step3-verify-mcp-tool.76096a6329cbfecd.webp)
4. **開始新的聊天並向代理程式輸入提示:**
   在 Copilot Chat 面板中開啟新的聊天。現在，你可以向代理程式輸入文件查詢提示。代理程式會使用 MCP 伺服器，在編輯器內直接擷取並顯示相關的 Microsoft Learn 文件。

   - *"我想為主題 X 撰寫一份學習計劃。我會用 8 週時間學習，請為每週建議我應學習的內容."*

   ![步驟 4：在聊天中向代理程式輸入提示](../../../../../../translated_images/zh-MO/step4-prompt-chat.12187bb001605efc.webp)

5. **檢查回應:** 詢問「在 Microsoft
   Learn 中尋找 Azure Functions 概覽。」如果工具呼叫成功，預期會看到文件連結及摘要；
   請開啟連結，確認內容是否相關。工具是否可用及實際結果，
   會視乎服務和編輯器版本而有所不同。
   
### 範例查詢

以下是一些你可以嘗試的範例查詢。這些查詢將展示 MCP 伺服器與 Copilot 如何協同運作，在無須離開 VS Code 的情況下，即時提供符合情境的文件及參考資料：

- 「示範如何使用 Azure Functions 觸發程序。」
- 「插入 Azure Key Vault 官方文件的連結。」
- 「保護 Azure 資源的最佳做法是甚麼？」
- 「尋找 Azure AI 服務的快速入門指南。」

## 疑難排解

如果清單中沒有列出伺服器，請根據
[VS Code 的 MCP 設定指南](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
確認工作區檔案路徑及 JSON。如果清單中的工具無法運作，請檢查網絡存取及伺服器目前的
相容性。不要假設已設定的伺服器已接受工具呼叫。
如要使用可正常運作的本機替代方案，請返回
[Python 解決方案](../python/README.md#troubleshooting).

## 檢查與摘要

你能解釋為甚麼單靠設定檔並不能證明相容性嗎？
設定檔只提供連線位址；只有成功的請求，才能證明所選用的
用戶端與伺服器能夠通訊。使用答案前，請先檢查連結的來源，
然後返回 [案例研究](../../README.md#check-your-understanding)
或從 [概覽中選擇其他案例。](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->