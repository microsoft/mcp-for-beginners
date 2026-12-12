# 實驗室 4：自動化 GitHub 與 VS Code 工作流程

建置 MCP 工具，以複製明確獲授權的 GitHub 儲存庫，並在 VS Code 中開啟
產生的資料夾；使用 MCP SDK 2.3.0。 **2.3.0**.
本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**程度:** 中級。 **時間:** 45–90 分鐘，不包括設定、下載
及雲端佈建。

## 學習目標

- 將模型意圖與操作者授權分開。
- 在向代理程式新增工具之前，限制其檔案系統及程序存取權限。
- 傳回具型別的結果及明確的執行錯誤。
- 使用隔離的測試樣本，透過實際 MCP 路由測試會產生副作用的工具。
- 區分本機教學程式碼與經身份驗證的正式環境服務。

## 先決條件

完成 [實驗室 1–3](../README.md#learning-path)。安裝 CPython **3.13.17**
及 Git。實際啟動編輯器亦需要 VS Code 或 VS Code
Insiders，並須獲得操作者明確批准。偵錯時可選用 debugpy
**1.8.22** 及 [Inspector **2.18.0**](../inspector/README.md).
測試不需要模型訂閱。

## 設計工具

閱讀 [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/src/server.py)。它提供
`git_clone_repo` 及 `open_in_vscode`；複製過來的天氣工具已移除。
工具會傳回 Pydantic 模型，讓用戶端接收可供機器讀取的輸出。

操作者 (（執行伺服器的人）) 會設定一個專用的現有
`MCP_WORKSPACE`。允許清單是明確列出的許可值集合。
每個要求的資料夾都必須嚴格位於該清單範圍內。複製儲存庫時亦
必須在 `MCP_ALLOWED_REPOSITORIES`.
中提供完全相符的 HTTPS GitHub URL。目標資料夾如已存在則會拒絕操作。Git 程序不會遞迴處理子模組
，並設有逾時上限。過程不會使用 shell。

開啟專案是另一項會產生副作用的操作。必須要求 `MCP_ALLOW_EDITOR=1`
，並要求可信任的原生可執行檔位於 `MCP_VSCODE_EXE` 或
`MCP_VSCODE_INSIDERS_EXE`。這些工具不會將模型提供的路徑轉換成
shell 指令，也不會依賴 Windows 檔案關聯。

例如 `destructiveHint: false` 之類的註釋只是描述性中繼資料，並非
授權許可。經身份驗證的部署仍須設定每位使用者的權限，並在複製儲存庫或啟動編輯器前加入確認流程。
授權許可。經身份驗證的部署仍須設定每位使用者的權限，並在複製儲存庫或啟動編輯器前加入確認流程。

## 執行範例

按照 [範例中的確切設定步驟及指令](code/github_mcp_server/README.md).
預設情況下，工具探索功能可用，但兩項工具都會拒絕執行有副作用的操作。探索結構描述及錯誤結果時，請保留此預設設定
，並在 Inspector 中進行探索。
試用 `git_clone_repo` ，提供 HTTPS GitHub URL 及新的相對資料夾
，但不要設定允許清單。預期會收到指出儲存庫不在
之內 `MCP_ALLOWED_REPOSITORIES`的錯誤；不應開始複製。

如要使用桌面版 Agent Builder 或 Copilot 代理程式模式，請手動新增本機
Streamable HTTP 端點，或設定 stdio 程序。只使用支援目標協定的主機版本，並只批准預期使用的工具。
選擇帳戶中可用的模型；不要依賴舊工作坊中提及的模型名稱。
選擇帳戶中可用的模型；不要依賴舊工作坊中提及的模型名稱。
選擇帳戶中可用的模型；不要依賴舊工作坊中提及的模型名稱。

操作者設定好工作區、儲存庫允許清單及編輯器後，
提示範例如下：

```text
Clone the approved repository into a new lesson-project folder.
Show the result and ask before opening that folder in the editor.
Don't change, commit, push, or deploy anything in the cloned repository.
```

工具提示不能取代由主機強制執行的確認程序。請勿提供
憑證，也不要在自動化驗證期間對真實儲存庫執行此提示。
憑證，也不要在自動化驗證期間對真實儲存庫執行此提示。

## 在不造成外部變更的情況下進行測試

在 [模組根目錄驗證環境](../README.md#install-and-test-the-complete-module):

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

中執行。Git 測試會建立並複製一個暫存本機儲存庫。測試只會替換
遠端 GitHub 來源，因此實際的 Git 及檔案系統操作都會在測試樣本中執行。編輯器測試會擷取確切的原生程序呼叫
，但不會開啟應用程式。重複目標、無效 URL、路徑逸出、
權限及逾時等情況，都會透過 MCP 傳回明確錯誤。
權限及逾時等情況，都會透過 MCP 傳回明確錯誤。

這些測試不能證明已成功複製真實的 GitHub 儲存庫，亦不能證明桌面 GUI 運作正常。只可在已獲獨立許可並使用專用資料夾時執行這類檢查。請參閱
正式環境界線
[正式環境界線](../README.md#connect-and-deploy-safely) 再部署
任何會啟動程序的服務。

## 檢查及疑難排解

為甚麼範例提示不足以構成授權？模型可以要求使用工具，但伺服器會強制執行工作區、URL 允許清單及編輯器
選擇；正式環境主機亦須加入針對個別使用者的確認程序。如果呼叫在批准後仍遭拒絕，請根據
範例指示
檢查確切的 URL、現有工作區及
相對資料夾，並參閱 [範例指示](code/github_mcp_server/README.md#troubleshooting).

## 工作坊成果

你已練習模型選擇、新式工具探索、瀏覽器自動化、具型別的天氣功能，以及具授權意識的工作流程工具。
你已練習模型選擇、新式工具探索、瀏覽器自動化、具型別的天氣功能，以及具授權意識的工作流程工具。
上一課： [實驗室 3：建置及偵錯天氣伺服器](../lab3/README.md).
繼續前往
[模組 11](../../11-MCPServerHandsOnLabs/README.md)，或重溫
[模組 10 概覽](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->