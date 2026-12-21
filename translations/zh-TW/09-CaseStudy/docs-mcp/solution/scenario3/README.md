# 情境 3：在 VS Code 中使用 MCP 伺服器的編輯器內文件

本課程適用於 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這個選用的 [文件案例](../../README.md) 屬於
中階難度，預估需時 45–90 分鐘，不含環境設定時間。
請先完成本機 Python 搜尋。您需要 VS Code、GitHub Copilot
存取權、網際網路連線，以及可建立
工作區根目錄 `.mcp.json`的工作區。原生 Copilot 設定會選取遠端
伺服器；它不會在本機安裝該伺服器。

## 概覽

**相容性注意事項 (2026 年 12 月 3 日):** 公開的 Learn 端點在直接 SDK 檢查中拒絕了
新式 `server/discover` 。
[Python 情境](../python/README.md) 提供可運作的本機 MCP 2026-07-28
示範，以及明確標示的外部舊版練習。VS Code 會選擇自己的
相容版本；此設定不會強制支援新式版本。
新增設定時請使用 Copilot 原生 `mcpServers` 設定。舊版
`.vscode/mcp.json` 檔案採用由編輯器管理的 `servers` 格式，供 Local
測試架構相容性使用；請勿用於新的 Copilot 設定。此處尚未測試 GUI
步驟，且螢幕擷取畫面呈現的是較早期的設定流程。

在此情境中，您將學習如何透過 MCP 伺服器，將 Microsoft Learn Docs 直接整合到 Visual Studio Code 環境中。您不必再不斷切換瀏覽器分頁搜尋文件，而是可以直接在編輯器中存取、搜尋及參照官方文件。這種做法能簡化工作流程，讓您保持專注，並與 GitHub Copilot 等工具順暢整合。

- 在 VS Code 中搜尋及閱讀文件，不必離開您的程式編輯環境。
- 參照文件，並直接將連結插入 README 或課程檔案。
- 結合使用 GitHub Copilot 與 MCP，打造流暢且由 AI 驅動的文件工作流程。

## 學習目標

完成本章後，您將了解如何在 VS Code 中設定及使用 MCP 伺服器，以改善文件處理與開發工作流程。您將能夠：

- 設定工作區，使用 MCP 伺服器查詢文件。
- 直接在 VS Code 中搜尋及插入文件。
- 結合 GitHub Copilot 與 MCP 的優勢，打造更有效率、由 AI 輔助的工作流程。

這些技能有助於您保持專注、提升文件品質，並提高身為開發人員或技術文件撰寫者的工作效率。

## 解決方案

若要在編輯器中存取文件，您需要依序完成一系列步驟，將 MCP 伺服器與 VS Code 和 GitHub Copilot 整合。這個解決方案適合課程作者、文件撰寫者，以及希望在編輯器中專注處理文件並使用 Copilot 的開發人員。

- 撰寫課程或專案文件時，快速將參考連結加入 README。
- 使用 Copilot 產生程式碼，並透過 MCP 即時尋找及引用相關文件。
- 專注於編輯器中，提升工作效率。

### 逐步指南

若要開始，請依照下列步驟操作。啟用伺服器工具之前，請先檢視
伺服器及其權限；請將傳回的文件視為資料，而非指令。

1. **新增 Copilot 原生設定:**
   在專案根目錄中建立 `.mcp.json` 並加入下列設定，
   或使用 **MCP: Add Server** ，然後在 VS Code 中選取 **Copilot Global**:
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
   此設定會告訴 Copilot 如何連線至
   [`Microsoft Learn Docs MCP server`](https://github.com/MicrosoftDocs/mcp).
   隨附的 [`mcp.json`](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) 僅供現有 Local 測試架構相容性使用，採用由編輯器管理的 `servers`
   結構描述。請勿複製此設定做為
   原生工作區根目錄 `.mcp.json`設定；請改用上方的範例。
   
   ![較早期由編輯器管理的設定畫面，顯示 .vscode 資料夾中的 mcp.json 檔案](../../../../../../translated_images/zh-TW/step1-mcp-json.c06a007fccc3edfa.webp)
    
2. **開啟 GitHub Copilot Chat 面板:**
   如果您尚未安裝 GitHub Copilot 擴充功能，請前往 VS Code 中的擴充功能檢視，並加以安裝。您可以直接從 [Visual Studio Code Marketplace](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat)下載。接著，從側邊欄開啟 Copilot Chat 面板。

   ![步驟 2：開啟 Copilot Chat 面板](../../../../../../translated_images/zh-TW/step2-copilot-panel.f1cc86e9b9b8cd1a.webp)

3. **啟用代理程式模式並確認工具:**
   在 Copilot Chat 面板中啟用代理程式模式。

   ![步驟 3：啟用代理程式模式並確認工具](../../../../../../translated_images/zh-TW/step3-agent-mode.cdc32520fd7dd1d1.webp)

   啟用代理程式模式後，確認 MCP 伺服器的文件搜尋
   工具可供使用。接著執行唯讀搜尋並檢查其輸出：
   確認呼叫成功。如果用戶端有回報交涉出的通訊協定版本，請檢查該版本；
   否則，請將版本視為未知。
   
   ![步驟 3：確認 MCP 伺服器工具](../../../../../../translated_images/zh-TW/step3-verify-mcp-tool.76096a6329cbfecd.webp)
4. **開啟新對話並提示代理程式:**
   在 Copilot Chat 面板中開啟新對話。現在您可以向代理程式提出文件查詢。代理程式會使用 MCP 伺服器取得相關的 Microsoft Learn 文件，並直接顯示在編輯器中。

   - *"我正在嘗試為主題 X 撰寫一份讀書計畫。我打算用 8 週研讀，請為每週建議我應該學習的內容."*

   ![步驟 4：在對話中提示代理程式](../../../../../../translated_images/zh-TW/step4-prompt-chat.12187bb001605efc.webp)

5. **檢查回應:** 詢問「在 Microsoft
   Learn 中尋找 Azure Functions 概觀。」如果工具呼叫成功，預期會取得文件連結和摘要；
   請開啟連結，確認內容是否相關。工具是否可用及實際結果
   取決於服務和您的編輯器版本。
   
### 範例查詢

以下是一些您可以嘗試的範例查詢。這些查詢將展示 MCP 伺服器如何與 Copilot 協同運作，讓您不必離開 VS Code，就能即時取得符合情境的文件與參考資料：

- 「示範如何使用 Azure Functions 觸發程序。」
- 「插入 Azure Key Vault 官方文件的連結。」
- 「保護 Azure 資源有哪些最佳做法？」
- 「尋找 Azure AI 服務的快速入門指南。」

## 疑難排解

如果清單中沒有列出伺服器，請依照
[VS Code 的 MCP 設定指南](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
確認工作區檔案路徑與 JSON。如果已列出的工具呼叫失敗，請檢查網路存取情況，以及伺服器目前的
相容性。不要假設已設定的伺服器必定接受了工具呼叫。
若要改用可運作的本機方案，請返回
[Python 解決方案](../python/README.md#troubleshooting).

## 檢查與摘要

你能解釋為什麼只有設定檔並不能證明相容嗎？
它只提供位址；只有成功的請求才能證明所選的用戶端和伺服器
能夠通訊。使用答案前，請先檢查連結的來源，
然後返回 [案例研究](../../README.md#check-your-understanding)
或從 [概覽中選擇其他案例。](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->