# 實驗課 4：自動化 GitHub 和 VS Code 工作流程

建立 MCP 工具，以複製獲明確授權的 GitHub 儲存庫，並在 VS Code 中開啟
使用 MCP SDK 將生成的資料夾 **2.3.0**.
本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**程度:** 中級。 **時間:** 45–90 分鐘，不包括設定、下載，
及雲端資源佈建。

## 學習目標

- 區分模型意圖與操作者授權。
- 在向代理程式新增工具前，限制檔案系統和程序的存取權限。
- 傳回具型別的結果和明確的執行錯誤。
- 使用隔離的測試資料，透過實際 MCP 路由測試會產生副作用的工具。
- 區分本機教學程式碼與經過身份驗證的正式服務。

## 先備條件

完成 [實驗課 1–3](../README.md#learning-path)。安裝 CPython **3.13.17**
及 Git。實際啟動編輯器還需要 VS Code 或 VS Code
Insiders，並須取得操作者的明確批准。除錯可選用 debugpy
**1.8.22** 及 [Inspector **2.18.0**](../inspector/README.md).
測試不需要模型訂閱。

## 設計工具

閱讀 [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/src/server.py)。它提供
`git_clone_repo` 及 `open_in_vscode`；已移除複製過來的天氣工具。
這些工具會傳回 Pydantic 模型，讓用戶端取得機器可讀的輸出。

操作者 (即執行伺服器的人) 會設定一個專用且已存在的
`MCP_WORKSPACE`。允許清單是明確列出的准許值集合。
每個要求的資料夾都必須嚴格位於該清單範圍內。複製儲存庫還
必須在 `MCP_ALLOWED_REPOSITORIES`.
中使用完全相符的 HTTPS GitHub 網址。系統會拒絕已存在的目標。Git 程序不會遞迴處理子模組
，並設有時限。系統不會使用 shell。

開啟專案是另一項會產生副作用的操作。必須要求 `MCP_ALLOW_EDITOR=1`
，並在 `MCP_VSCODE_EXE` 或
`MCP_VSCODE_INSIDERS_EXE`中指定可信任的原生可執行檔。這些工具不會將模型提供的路徑轉換為
shell 指令，也不會依賴 Windows 檔案關聯。

例如 `destructiveHint: false` 這類註解
只是描述性中繼資料，並非授權許可。經過身份驗證的部署仍需要個別使用者權限，並須在複製儲存庫或啟動編輯器前取得確認。
授權許可。經過身份驗證的部署仍需要個別使用者權限，並須在複製儲存庫或啟動編輯器前取得確認。

## 執行範例

按照 [範例中的指定設定和指令](code/github_mcp_server/README.md).
預設情況下，系統可以探索工具，但兩項工具都會拒絕執行有副作用的操作。探索結構描述和錯誤結果時，請保留此
預設設定，在 Inspector 中探索結構描述和錯誤結果。
嘗試使用 `git_clone_repo` 搭配 HTTPS GitHub 網址和新的相對資料夾
但不要設定允許清單。預期會出現指出儲存庫不在
內的錯誤 `MCP_ALLOWED_REPOSITORIES`；不應開始複製。

若要使用桌面版 Agent Builder 或 Copilot 代理程式模式，請手動新增本機
Streamable HTTP 端點，或設定 stdio 程序。只使用支援目標通訊協定的宿主版本，並只批准預定使用的工具。
選擇帳戶中可用的模型；不要依賴舊工作坊提及的模型名稱。
選擇帳戶中可用的模型；不要依賴舊工作坊提及的模型名稱。
選擇帳戶中可用的模型；不要依賴舊工作坊提及的模型名稱。

操作者設定工作區、儲存庫允許清單和編輯器後，
提示範例如下：

```text
Clone the approved repository into a new lesson-project folder.
Show the result and ask before opening that folder in the editor.
Don't change, commit, push, or deploy anything in the cloned repository.
```

工具提示不能取代由宿主端強制執行的確認流程。不要提供
憑證，也不要在自動化驗證期間對實際儲存庫執行此提示。
憑證，也不要在自動化驗證期間對實際儲存庫執行此提示。

## 在不造成外部變更的情況下進行測試

在 [模組根目錄的驗證環境](../README.md#install-and-test-the-complete-module):

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Git 測試會建立並複製一個暫存本機儲存庫。測試只會取代遠端 GitHub 來源，因此實際的 Git 和檔案系統操作都會在測試資料中執行。編輯器測試會擷取原生程序的完整呼叫內容，但不會開啟應用程式。重複目標、無效網址、路徑越界、權限和逾時等情況，都會透過 MCP 傳回明確錯誤。
Git 測試會建立並複製一個暫存本機儲存庫。測試只會取代遠端 GitHub 來源，因此實際的 Git 和檔案系統操作都會在測試資料中執行。編輯器測試會擷取原生程序的完整呼叫內容，但不會開啟應用程式。重複目標、無效網址、路徑越界、權限和逾時等情況，都會透過 MCP 傳回明確錯誤。
Git 測試會建立並複製一個暫存本機儲存庫。測試只會取代遠端 GitHub 來源，因此實際的 Git 和檔案系統操作都會在測試資料中執行。編輯器測試會擷取原生程序的完整呼叫內容，但不會開啟應用程式。重複目標、無效網址、路徑越界、權限和逾時等情況，都會透過 MCP 傳回明確錯誤。
Git 測試會建立並複製一個暫存本機儲存庫。測試只會取代遠端 GitHub 來源，因此實際的 Git 和檔案系統操作都會在測試資料中執行。編輯器測試會擷取原生程序的完整呼叫內容，但不會開啟應用程式。重複目標、無效網址、路徑越界、權限和逾時等情況，都會透過 MCP 傳回明確錯誤。
Git 測試會建立並複製一個暫存本機儲存庫。測試只會取代遠端 GitHub 來源，因此實際的 Git 和檔案系統操作都會在測試資料中執行。編輯器測試會擷取原生程序的完整呼叫內容，但不會開啟應用程式。重複目標、無效網址、路徑越界、權限和逾時等情況，都會透過 MCP 傳回明確錯誤。

這些測試不能證明實際 GitHub 複製或桌面 GUI 運作正常。只有在取得另行許可並使用專用目錄時，才執行這類檢查。請先查看
部署前，請參閱
[正式環境注意事項](../README.md#connect-and-deploy-safely) 再部署
任何會啟動程序的服務。

## 檢查和疑難排解

為甚麼範例提示不足以構成授權？模型可以要求使用工具，但伺服器會強制執行工作區、網址允許清單和編輯器
切換限制；正式環境的宿主端還需要按使用者個別設定的確認流程。如果通過批准後呼叫仍被拒絕，請使用
範例指示
檢查準確的網址、已存在的工作區，以及
相對資料夾。 [範例指示](code/github_mcp_server/README.md#troubleshooting).

## 工作坊成果

你已練習選擇模型、使用新式工具探索、進行瀏覽器自動化、運用具型別的天氣功能，以及建立具授權意識的工作流程工具。
你已練習選擇模型、使用新式工具探索、進行瀏覽器自動化、運用具型別的天氣功能，以及建立具授權意識的工作流程工具。
上一課： [實驗課 3：建立及除錯天氣伺服器](../lab3/README.md).
繼續前往
[模組 11](../../11-MCPServerHandsOnLabs/README.md)，或重新檢視
[模組 10 概覽](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->