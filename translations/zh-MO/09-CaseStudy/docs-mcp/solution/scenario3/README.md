# 情境 3：在 VS Code 中使用 MCP 伺服器查看編輯器內文件

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這個可選分支的 [文件情境](../../README.md) 屬於
中級，預計需時 45 至 90 分鐘，不包括設定時間。
請先完成本機 Python 搜尋。你需要 VS Code、GitHub Copilot
存取權、網絡連線，以及可建立
workspace-root `.mcp.json`的工作區。原生 Copilot 設定會選取遠端
伺服器；並不會在本機安裝該伺服器。

## 概覽

**相容性說明 (2026 年 12 月 3 日):** 公開的 Learn 端點在直接 SDK 檢查中拒絕了
現代版 `server/discover` 。
[Python 情境](../python/README.md) 提供可運作的本機 MCP 2026-07-28 示範，以及明確標示的外部舊版練習。VS Code 會選擇
本身相容的修訂版本；此設定不會強制支援現代版本。
對於新的設定，請使用 Copilot 原生
設定。較舊的 `mcpServers` 檔案會使用由編輯器管理的
`.vscode/mcp.json` 格式，以配合本機 `servers` 測試工具的相容性；請勿用於新的 Copilot 設定。此處未有測試圖形介面
的操作步驟，而截圖則展示了較早期的設定流程。
在此情境中，你將學習如何使用 MCP 伺服器，將 Microsoft Learn Docs 直接整合至 Visual Studio Code 環境。你無須不斷切換瀏覽器分頁搜尋文件，即可在編輯器內存取、搜尋及引用官方文件。這種做法可簡化工作流程，讓你保持專注，並與 GitHub Copilot 等工具無縫整合。

在此情境中，你將學習如何使用 MCP 伺服器，將 Microsoft Learn Docs 直接整合至 Visual Studio Code 環境。你無須不斷切換瀏覽器分頁搜尋文件，即可在編輯器內存取、搜尋及引用官方文件。這種做法可簡化工作流程，讓你保持專注，並與 GitHub Copilot 等工具無縫整合。

- 無須離開編碼環境，即可在 VS Code 中搜尋及閱讀文件。
- 引用文件，並直接在 README 或課程檔案中插入連結。
- 結合使用 GitHub Copilot 與 MCP，建立流暢的 AI 文件工作流程。

## 學習目標

完成本章後，你將了解如何在 VS Code 中設定及使用 MCP 伺服器，以改善文件和開發工作流程。你將能夠：

- 設定工作區，以使用 MCP 伺服器查找文件。
- 直接在 VS Code 中搜尋及插入文件。
- 結合 GitHub Copilot 與 MCP 的優勢，提升工作效率，並運用 AI 輔助工作流程。

這些技能有助你保持專注、提升文件質素，並提高身為開發人員或技術文件撰寫者的工作效率。

## 解決方案

要在編輯器內存取文件，你將按照一系列步驟，將 MCP 伺服器與 VS Code 及 GitHub Copilot 整合。此解決方案適合課程作者、文件撰寫者及開發人員，讓他們在編輯器中查閱文件並使用 Copilot 時保持專注。

- 編寫課程或專案文件時，快速在 README 中加入參考連結。
- 使用 Copilot 產生程式碼，並使用 MCP 即時查找及引用相關文件。
- 專注於編輯器中，提升工作效率。

### 逐步指南

請按照以下步驟開始。在啟用伺服器工具前，先檢視伺服器及其權限；
並將其傳回的文件視為資料，而非指令。

1. **加入原生 Copilot 設定:**
   在專案根目錄中建立 `.mcp.json` 並加入以下設定，
   或使用 VS Code 中的 **MCP: Add Server** ，然後選取 **Copilot Global**:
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
   隨附的 [`mcp.json`](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) 則使用由編輯器管理的 `servers`
   結構描述，僅供現有本機測試工具相容性之用。請勿將它複製作為
   原生 workspace-root `.mcp.json`；請改用上方的範例。
   
   ![較早期的編輯器管理設定，顯示 .vscode 資料夾中的 mcp.json 檔案](../../../../../../translated_images/zh-MO/step1-mcp-json.c06a007fccc3edfa.webp)
    
2. **開啟 GitHub Copilot Chat 面板:**
   如果你尚未安裝 GitHub Copilot 擴充功能，請前往 VS Code 的擴充功能檢視並安裝。你可以直接從 [Visual Studio Code Marketplace](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat)下載。然後，從側邊欄開啟 Copilot Chat 面板。

   ![步驟 2：開啟 Copilot Chat 面板](../../../../../../translated_images/zh-MO/step2-copilot-panel.f1cc86e9b9b8cd1a.webp)

3. **啟用代理程式模式並驗證工具:**
   在 Copilot Chat 面板中，啟用代理程式模式。

   ![步驟 3：啟用代理程式模式並驗證工具](../../../../../../translated_images/zh-MO/step3-agent-mode.cdc32520fd7dd1d1.webp)

   啟用代理程式模式後，確認 MCP 伺服器的文件搜尋
   工具可供使用。然後執行唯讀搜尋並檢視其輸出：
   確認呼叫成功。如果用戶端有回報協商後的通訊協定版本，
   請檢查該版本；否則，將版本視為未知。
   
   ![步驟 3：驗證 MCP 伺服器工具](../../../../../../translated_images/zh-MO/step3-verify-mcp-tool.76096a6329cbfecd.webp)
4. **開始新對話並向代理程式輸入提示:**
   在 Copilot Chat 面板中開啟新對話。現在你可以向代理程式輸入文件查詢。代理程式會使用 MCP 伺服器，直接在編輯器中擷取並顯示相關的 Microsoft Learn 文件。

   - *"我正在嘗試為主題 X 撰寫學習計劃。我會用 8 週學習，請為每週建議我應學習的內容."*

   ![步驟 4：在聊天中向代理程式輸入提示](../../../../../../translated_images/zh-MO/step4-prompt-chat.12187bb001605efc.webp)

5. **檢查回應:** 詢問「在 Microsoft
   Learn 中尋找 Azure Functions 概覽。」如果工具呼叫成功，預期會看到文件連結和摘要；
   請開啟連結，檢查內容是否相關。工具是否可用及實際結果
   取決於服務和你的編輯器版本。
   
### 範例查詢

以下是一些可嘗試的範例查詢。這些查詢將示範 MCP 伺服器與 Copilot 如何協同運作，在無須離開 VS Code 的情況下，即時提供符合情境的文件及參考資料：

- 「示範如何使用 Azure Functions 觸發程序。」
- 「插入 Azure Key Vault 官方文件的連結。」
- 「保護 Azure 資源有哪些最佳做法？」
- 「尋找 Azure AI 服務的快速入門指南。」

## 疑難排解

如果清單中沒有顯示伺服器，請根據
[VS Code 的 MCP 設定指南](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
檢查工作區檔案路徑和 JSON。如果清單中的工具失敗，請檢查網絡連線及伺服器目前的
相容性。請勿假設已設定的伺服器必定已接受工具呼叫。
如需可正常運作的本機替代方案，請返回
[Python 解決方案](../python/README.md#troubleshooting).

## 檢查與摘要

你能否解釋為何單憑設定檔並不能證明相容性？
設定檔只提供位址；只有成功的請求才能證明所選用的
用戶端和伺服器可以通訊。使用答案前，請先檢查連結來源，
然後返回 [個案研究](../../README.md#check-your-understanding)
或從 [概覽中選擇其他情境。](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->