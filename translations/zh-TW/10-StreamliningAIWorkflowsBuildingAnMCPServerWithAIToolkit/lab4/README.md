# 實驗 4：自動化 GitHub 與 VS Code 工作流程

建置 MCP 工具，以複製經明確授權的 GitHub 儲存庫，並在 VS Code 中開啟
使用 MCP SDK 開啟產生的資料夾 **2.3.0**.
本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**程度:** 中級。 **時間:** 45–90 分鐘，不含環境設定、下載，
及雲端資源佈建。

## 學習目標

- 區分模型的意圖與操作者的授權。
- 在將工具加入代理程式之前，限制檔案系統與程序存取權限。
- 回傳具型別的結果和明確的執行錯誤。
- 使用隔離的測試資料，透過實際 MCP 路由測試會產生副作用的工具。
- 區分本機教學程式碼與需要驗證的正式環境服務。

## 先備條件

完成 [實驗 1–3](../README.md#learning-path)。安裝 CPython **3.13.17**
和 Git。若要實際啟動編輯器，還需要 VS Code 或 VS Code
Insiders，並取得操作者的明確核准。除錯時可選擇使用 debugpy
**1.8.22** 和 [Inspector **2.18.0**](../inspector/README.md).
測試不需要模型訂閱。

## 設計工具

閱讀 [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/src/server.py)。其中提供
`git_clone_repo` 和 `open_in_vscode`；複製過來的天氣工具已移除。
工具會回傳 Pydantic 模型，讓用戶端取得機器可讀的輸出。

操作者 (（執行伺服器的人）) 會設定一個專用且已存在的
`MCP_WORKSPACE`。允許清單是明確列出允許值的集合。
每個要求的資料夾都必須嚴格位於允許清單範圍內。複製儲存庫還
要求必須在 `MCP_ALLOWED_REPOSITORIES`.
中提供完全相符的 HTTPS GitHub URL。若目標已存在，就會拒絕操作。Git 程序不會遞迴處理子模組
，且設有逾時上限。不會使用 shell。

開啟專案是另一項獨立的副作用。必須要求 `MCP_ALLOW_EDITOR=1`
，並在 `MCP_VSCODE_EXE` 或
`MCP_VSCODE_INSIDERS_EXE`中指定受信任的原生執行檔。這些工具不會將模型提供的路徑轉換成
shell 命令，也不會依賴 Windows 檔案關聯。

像 `destructiveHint: false` 這樣的註記
只是描述性中繼資料，並非
授權許可。經驗證的部署仍需要個別使用者權限，並在複製儲存庫或啟動編輯器之前提供確認流程。

## 執行範例

依照 [範例中的確切設定步驟與命令](code/github_mcp_server/README.md).
預設情況下，雖然可以探索工具，但兩者都會拒絕產生副作用。在 Inspector 中探索結構描述和錯誤結果時，請維持此預設設定。
。
試著使用 `git_clone_repo` 搭配 HTTPS GitHub URL 和新的相對資料夾
，但不要設定允許清單。預期會收到指出儲存庫不在
中的 `MCP_ALLOWED_REPOSITORIES`錯誤；不應開始複製。

若要用於桌面版 Agent Builder 或 Copilot 代理程式模式，請手動新增本機
Streamable HTTP 端點，或設定 stdio 程序。只使用支援目標通訊協定的主機
版本，並且只核准預定使用的工具。
選擇帳戶中可用的模型；不要依賴
舊版工作坊提到的模型名稱。

操作者設定好工作區、儲存庫允許清單和編輯器之後，
範例提示詞如下：

```text
Clone the approved repository into a new lesson-project folder.
Show the result and ask before opening that folder in the editor.
Don't change, commit, push, or deploy anything in the cloned repository.
```

工具提示詞不能取代由主機強制執行的確認流程。請勿提供
憑證，也不要在自動化
驗證期間對真實儲存庫執行此提示詞。

## 在不造成外部變更的情況下進行測試

從 [模組根目錄的驗證環境](../README.md#install-and-test-the-complete-module):

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

執行。Git 測試會建立並複製暫存的本機儲存庫。它只會替換
遠端 GitHub 來源，因此實際的 Git 和檔案系統操作都會在
測試資料中執行。編輯器測試會擷取原生程序呼叫的完整內容，
但不會開啟應用程式。重複目標、無效 URL、路徑逸出、
權限和逾時等情況，都會透過 MCP 回傳明確錯誤。

這些測試無法證明實際的 GitHub 複製或桌面 GUI 運作正常。只有在取得額外許可並使用專用目錄時，才執行這類
檢查。部署
[任何會啟動程序的服務之前，請參閱](../README.md#connect-and-deploy-safely) 正式環境注意事項
。

## 檢查與疑難排解

為什麼範例提示詞不足以構成授權？模型可以要求呼叫
工具，但伺服器會強制執行工作區、URL 允許清單和編輯器
設定；正式環境的主機還需要個別使用者的確認。如果呼叫
在核准後仍遭拒絕，請檢查 URL 是否完全相符、工作區是否已存在，以及
相對資料夾是否正確，並參閱 [範例說明](code/github_mcp_server/README.md#troubleshooting).

## 工作坊成果

你已練習選擇模型、使用新式工具探索、進行瀏覽器自動化、
建置具型別的天氣功能，以及打造具授權意識的工作流程工具。
上一個： [實驗 3：建置並除錯天氣伺服器](../lab3/README.md).
繼續前往
[模組 11](../../11-MCPServerHandsOnLabs/README.md)，或回顧
[模組 10 概覽](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->