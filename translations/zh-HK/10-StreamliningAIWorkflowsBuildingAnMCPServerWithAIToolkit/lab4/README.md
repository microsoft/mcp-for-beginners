# 實驗 4：自動化 GitHub 與 VS Code 工作流程

建立 MCP 工具，以複製明確獲授權的 GitHub 儲存庫，並在
使用 MCP SDK 於 VS Code 開啟建立的資料夾 **2.3.0**.
本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**程度:** 中級。 **時間:** 45–90 分鐘，不包括設定、下載
及雲端佈建。

## 學習目標

- 區分模型意圖與操作人員的授權。
- 在向代理新增工具前，限制檔案系統和程序的存取權限。
- 傳回具類型的結果及明確的執行錯誤。
- 使用隔離的測試資料，透過實際 MCP 路由測試會產生副作用的工具。
- 區分本機教學程式碼與已驗證的正式服務。

## 先備條件

完成 [實驗 1–3](../README.md#learning-path)。安裝 CPython **3.13.17**
和 Git。要實際啟動編輯器，還需要 VS Code 或 VS Code
Insiders，並取得操作人員的明確批准。除錯會使用選用的 debugpy
**1.8.22** 及 [Inspector **2.18.0**](../inspector/README.md).
測試不需要模型訂閱。

## 設計工具

閱讀 [src//server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/src/server.py)。其中提供
`git_clone_repo` 及 `open_in_vscode`；已移除複製過來的天氣工具。
這些工具會傳回 Pydantic 模型，讓用戶端收到機器可讀的輸出。

操作人員 (執行伺服器的人) 會設定一個專用且已存在的
`MCP_WORKSPACE`。允許清單是一組明確列出的允許值。
每個要求的資料夾都必須嚴格解析至清單範圍內。複製操作還
需要一個完全相符的 HTTPS GitHub 網址，位於 `MCP_ALLOWED_REPOSITORIES`.
目標已存在時會拒絕操作。Git 程序不會遞迴處理子模組
，並設有逾時上限。過程不會使用 shell。

開啟專案是另一項獨立的副作用。必須要求 `MCP_ALLOW_EDITOR=1`
，並在 `MCP_VSCODE_EXE` 或
`MCP_VSCODE_INSIDERS_EXE`中使用可信任的原生可執行檔。這些工具不會把模型提供的路徑轉換成
shell 指令，也不會依賴 Windows 檔案關聯。

例如 `destructiveHint: false` 這類註解只是描述性中繼資料，並不代表
已獲授權。已驗證的部署仍需要逐位使用者權限，並須在複製或啟動編輯器前
提供確認流程。

## 執行範例

請按照 [範例提供的確切設定步驟和指令](code/github_mcp_server/README.md).
預設情況下，工具可以探索，但兩項工具都會拒絕產生副作用。探索結構描述和錯誤結果時，請維持此
預設設定，並在 Inspector 中進行。
試用 `git_clone_repo` ，提供 HTTPS GitHub 網址和新的相對資料夾
，但不要設定允許清單。預期會收到指出儲存庫不在
內 `MCP_ALLOWED_REPOSITORIES`的錯誤；複製操作不應開始。

如要使用桌面版 Agent Builder 或 Copilot 代理模式，請手動新增本機
Streamable HTTP 端點，或設定 stdio 程序。只使用支援目標協定的主機
版本，並只批准預期使用的工具。
選擇你帳戶中可用的模型；不要依賴
舊工作坊中的模型名稱。

操作人員設定工作區、儲存庫允許清單及編輯器後，
範例提示如下：

```text
Clone the approved repository into a new lesson-project folder.
Show the result and ask before opening that folder in the editor.
Don't change, commit, push, or deploy anything in the cloned repository.
```

工具提示不能取代由主機強制執行的確認流程。請勿提供
憑證，亦不要在自動化
驗證期間對真實儲存庫執行此提示。

## 在不造成外部變更的情況下測試

請在 [模組根目錄驗證環境中執行：](../README.md#install-and-test-the-complete-module):

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Git 測試會建立並複製一個暫存本機儲存庫。測試只會替換
遠端 GitHub 來源，因此實際的 Git 和檔案系統操作都會在
測試資料中執行。編輯器測試會擷取確切的原生程序呼叫，
而不會開啟應用程式。重複目標、無效網址、路徑逸出、
權限及逾時等情況，都會透過 MCP 傳回明確錯誤。

這些測試不能證明實際 GitHub 複製或桌面圖形介面可正常運作。只在獲得
獨立許可並使用專用目錄時，才執行這類檢查。部署前請參閱
[正式環境的限制](../README.md#connect-and-deploy-safely) ，然後再部署
任何會啟動程序的服務。

## 檢查與疑難排解

為甚麼範例提示不足以作為授權？模型可以要求使用
工具，但伺服器會強制執行工作區、網址允許清單及編輯器
切換；正式環境的主機亦需要逐位使用者確認。如果呼叫在批准後
仍遭拒絕，請透過
檢查確切網址、現有工作區及相對資料夾。 [範例指示](code/github_mcp_server/README.md#troubleshooting).

## 工作坊成果

你已練習選擇模型、使用新式工具探索、瀏覽器自動化、
具類型的天氣功能，以及具授權意識的工作流程工具。
上一個： [實驗 3：建立及除錯天氣伺服器](../lab3/README.md).
繼續前往
[模組 11](../../11-MCPServerHandsOnLabs/README.md)，或返回
[模組 10 概覽](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->