# 情境 3：在 VS Code 中使用 MCP 伺服器的編輯器內文件

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此選修分支屬於 [文件記錄案例](../../README.md) ，
屬於中級程度，預計需時 45–90 分鐘，不包括設定時間。
請先完成本機 Python 搜尋。你需要 VS Code、GitHub Copilot
存取權、互聯網連線，以及一個可建立
workspace-root `.mcp.json`的工作區。原生 Copilot 設定會選取遠端
伺服器；它不會在本機安裝該伺服器。

## 概覽

**相容性注意事項 (2026 年 12 月 3 日):** 公開 Learn 端點在
modern `server/discover` 的直接 SDK 檢查中拒絕了請求。
[Python 情境](../python/README.md) 提供可運作的本機 MCP 2026-07-28
示範，以及一個明確標示為外部舊版的練習。VS Code 會選擇其
本身相容的修訂版本；此設定不會強制支援 modern。
新設定請使用 Copilot 原生 `mcpServers` 設定。較舊的
`.vscode/mcp.json` 檔案使用由編輯器管理的 `servers` 格式，以配合 Local
測試框架；請勿用於新的 Copilot 設定。此處未有測試圖形介面
步驟，而螢幕截圖展示的是較早期的設定流程。

在此情境中，你將學習如何使用 MCP 伺服器，將 Microsoft Learn Docs 直接整合至 Visual Studio Code 環境。你無需再不斷切換瀏覽器分頁搜尋文件，便可直接在編輯器內存取、搜尋及參照官方文件。這種做法可簡化工作流程、讓你保持專注，並與 GitHub Copilot 等工具無縫整合。

- 無需離開編碼環境，即可在 VS Code 內搜尋及閱讀文件。
- 參照文件，並直接在 README 或課程檔案中插入連結。
- 結合使用 GitHub Copilot 和 MCP，享受流暢的 AI 文件工作流程。

## 學習目標

完成本章後，你將了解如何在 VS Code 中設定及使用 MCP 伺服器，以提升文件處理和開發工作流程。你將能夠：

- 設定工作區，以使用 MCP 伺服器查找文件。
- 直接在 VS Code 中搜尋及插入文件。
- 結合 GitHub Copilot 和 MCP 的強大功能，打造更高效、由 AI 輔助的工作流程。

這些技能有助你保持專注、提升文件質素，並提高作為開發人員或技術撰稿人的工作效率。

## 解決方案

如要在編輯器內存取文件，你需要按照一系列步驟，將 MCP 伺服器與 VS Code 及 GitHub Copilot 整合。此解決方案適合課程作者、文件撰稿人和開發人員，讓他們在處理文件及使用 Copilot 時，能專注於編輯器內的工作。

- 撰寫課程或專案文件時，快速在 README 加入參考連結。
- 使用 Copilot 產生程式碼，並使用 MCP 即時尋找及引用相關文件。
- 專注於編輯器內的工作，提高效率。

### 逐步指南

開始使用前，請按照以下步驟操作。啟用伺服器的工具前，請先查看伺服器及其權限；
並將傳回的文件視為資料，而非指示。

1. **加入 Copilot 原生設定:**
   在專案根目錄中建立 `.mcp.json` ，並加入以下設定，
   或使用 **MCP: Add Server** （MCP：新增伺服器） **，然後在 VS Code 中選取 Copilot Global**:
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
   隨附的 [`mcp.json`](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) 使用由編輯器管理的 `servers`
   結構描述，僅供現有的 Local 測試框架相容性使用。請勿將它複製作為
   原生工作區根目錄 `.mcp.json`；請改用上方的範例。
   
   ![較早期由編輯器管理的設定，展示 .vscode 資料夾中的 mcp.json 檔案](../../../../../../translated_images/zh-HK/step1-mcp-json.c06a007fccc3edfa.webp)
    
2. **開啟 GitHub Copilot Chat 面板:**
   如果尚未安裝 GitHub Copilot 擴充功能，請前往 VS Code 的擴充功能檢視並安裝。你可以直接從 [Visual Studio Code Marketplace](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat)下載。然後從側邊欄開啟 Copilot Chat 面板。

   ![步驟 2：開啟 Copilot Chat 面板](../../../../../../translated_images/zh-HK/step2-copilot-panel.f1cc86e9b9b8cd1a.webp)

3. **啟用代理程式模式並驗證工具:**
   在 Copilot Chat 面板中啟用代理程式模式。

   ![步驟 3：啟用代理程式模式並驗證工具](../../../../../../translated_images/zh-HK/step3-agent-mode.cdc32520fd7dd1d1.webp)

   啟用代理程式模式後，確認 MCP 伺服器的文件搜尋
   工具可供使用。然後執行唯讀搜尋並檢查其輸出：
   確認呼叫成功。如果你的用戶端有回報已協商的通訊協定版本，
   請檢查該版本；否則，請將版本視為未知。
   
   ![步驟 3：驗證 MCP 伺服器工具](../../../../../../translated_images/zh-HK/step3-verify-mcp-tool.76096a6329cbfecd.webp)
4. **開始新對話並向代理程式輸入提示:**
   在 Copilot Chat 面板中開啟新對話。現在你可以向代理程式提出文件查詢。代理程式會使用 MCP 伺服器擷取相關的 Microsoft Learn 文件，並直接在編輯器中顯示。

   - *"我想為主題 X 撰寫一份學習計劃。我打算用 8 星期學習，請為每個星期建議我應該學習的內容."*

   ![步驟 4：在對話中向代理程式輸入提示](../../../../../../translated_images/zh-HK/step4-prompt-chat.12187bb001605efc.webp)

5. **檢查回應:** 詢問「在 Microsoft
   Learn 中尋找 Azure Functions 概覽。」如果工具呼叫成功，預期會收到文件連結和摘要；
   請開啟連結，確認內容是否相關。工具是否可用及具體結果，
   視乎服務和編輯器版本而定。
   
### 查詢範例

以下是一些可供嘗試的查詢。這些查詢展示 MCP 伺服器和 Copilot 如何協同運作，在無需離開 VS Code 的情況下，即時提供符合情境的文件和參考資料：

- 「向我展示如何使用 Azure Functions 觸發程序。」
- 「插入 Azure Key Vault 官方文件的連結。」
- 「保護 Azure 資源有哪些最佳做法？」
- 「尋找 Azure AI 服務的快速入門指南。」

## 疑難排解

如果清單中沒有列出伺服器，請根據
[VS Code 的 MCP 設定指南](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
檢查工作區檔案路徑和 JSON。如果列出的工具呼叫失敗，請檢查網絡存取及伺服器目前的
相容性。不要假設已設定的伺服器必定已接受工具呼叫。
如要使用可運作的本機替代方案，請返回
[Python 解決方案](../python/README.md#troubleshooting).

## 檢查與摘要

你能否解釋為甚麼單靠設定檔並不能證明相容性？
它只提供位址；只有成功的請求才能證明所選的
用戶端與伺服器可以通訊。使用答案前，請先檢查連結的來源，
然後返回 [案例研究](../../README.md#check-your-understanding)
或從 [概覽中選擇其他案例。](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->