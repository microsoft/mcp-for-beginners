# 實驗 4：自動化 GitHub 和 VS Code 工作流程

建置 MCP 工具，以複製已明確獲授權的 GitHub 存放庫，並在 VS Code 中開啟
使用 MCP SDK 將所得資料夾 **2.3.0**.
本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**程度:** 中級。 **時間:** 45–90 分鐘，不包括設定、下載，
及雲端資源配置。

## 學習目標

- 區分模型意圖與操作者授權。
- 在向代理程式加入工具前，限制檔案系統和程序存取權。
- 傳回具型別的結果和明確的執行錯誤。
- 使用隔離的測試資料，透過實際 MCP 路由測試會產生副作用的工具。
- 區分本機教學程式碼和已驗證的正式服務。

## 先決條件

完成 [實驗 1–3](../README.md#learning-path)。安裝 CPython **3.13.17**
和 Git。要實際啟動編輯器，還需要 VS Code 或 VS Code
Insiders，並取得操作者的明確批准。除錯時可選擇使用 debugpy
**1.8.22** 和 [Inspector **2.18.0**](../inspector/README.md).
測試不需要模型訂閱。

## 設計工具

閱讀 [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/src/server.py)。它提供
`git_clone_repo` 和 `open_in_vscode`；已移除複製過來的天氣工具。
工具會傳回 Pydantic 模型，讓用戶端收到機器可讀的輸出。

操作者 (（執行伺服器的人）) 會設定專用且已存在的
`MCP_WORKSPACE`。允許清單是明確列出的獲准值集合。
每個要求的資料夾都必須嚴格位於其中。複製操作亦
要求在 `MCP_ALLOWED_REPOSITORIES`.
中提供完全相符的 HTTPS GitHub URL。目標位置如已存在則會拒絕操作。Git 程序不會遞迴處理子模組，
而且設有逾時上限。程式不會使用 shell。

開啟專案是另一項獨立的副作用。必須要求 `MCP_ALLOW_EDITOR=1`
，並在 `MCP_VSCODE_EXE` 或
`MCP_VSCODE_INSIDERS_EXE`中指定受信任的原生可執行檔。這些工具不會將模型提供的路徑轉換成
shell 命令，也不會依賴 Windows 檔案關聯。

例如 `destructiveHint: false` 這類註解
只是描述性中繼資料，並非
授權許可。已驗證的部署仍需要按使用者設定權限，並在複製存放庫或啟動編輯器前提供確認流程。

## 執行範例

按照 [範例中的確切設定步驟和命令](code/github_mcp_server/README.md).
預設情況下，探索功能正常，但兩項工具都會拒絕執行副作用。探索結構描述和 Inspector 中的錯誤結果時，請保持此
預設設定。
使用 `git_clone_repo` 配合 HTTPS GitHub URL 和新的相對資料夾
試用，但不要設定允許清單。預期會出現存放庫不在
中的 `MCP_ALLOWED_REPOSITORIES`錯誤；不應開始複製。

對於桌面版 Agent Builder 或 Copilot 代理程式模式，請手動新增本機
Streamable HTTP 端點，或設定 stdio 程序。只使用支援目標協定的主機
版本，並只批准預期使用的工具。
在你的帳戶中選擇可用的模型；不要依賴
舊工作坊中的模型名稱。

操作者設定好工作區、存放庫允許清單和編輯器後，
範例提示可以是：

```text
Clone the approved repository into a new lesson-project folder.
Show the result and ask before opening that folder in the editor.
Don't change, commit, push, or deploy anything in the cloned repository.
```

工具提示不能取代由主機強制執行的確認程序。驗證期間，請勿提供
憑證，也不要對真實存放庫執行此提示
進行自動化驗證。

## 在不造成外部變更的情況下測試

在 [模組根目錄的驗證環境中執行](../README.md#install-and-test-the-complete-module):

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Git 測試會建立並複製一個暫存本機存放庫。測試只會替換遠端 GitHub 來源，因此實際的 Git 和檔案系統操作都會在
測試資料中執行。編輯器測試會擷取確切的原生程序呼叫，
但不會開啟任何應用程式。對已存在目標、無效 URL、路徑越界、
權限和逾時等情況，MCP 都會傳回明確錯誤。
。

這些測試不能證明實際的 GitHub 複製或桌面圖形介面正常運作。只有在獲得
另外批准並使用專用資料夾時，才執行這些檢查。部署
[前請參閱](../README.md#connect-and-deploy-safely) 正式環境的界線
任何會啟動程序的服務。

## 檢查和疑難排解

為甚麼範例提示不足以構成授權？模型可以要求使用工具，但伺服器會強制執行工作區、URL 允許清單和編輯器
切換；正式環境的主機亦需要按使用者提供確認。如果呼叫在獲得批准後
仍遭拒絕，請檢查確切的 URL、現有工作區，以及
相對資料夾；請參閱
中的 [範例指示。](code/github_mcp_server/README.md#troubleshooting).

## 工作坊成果

你已練習選擇模型、探索新式工具、自動化瀏覽器、使用具型別的天氣功能，以及建立留意授權的工作流程工具。
上一課：
實驗 3：建置及除錯天氣伺服器 [繼續前往](../lab3/README.md).
模組 11
[，或重溫](../../11-MCPServerHandsOnLabs/README.md)模組 10 概覽
[。](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->