# 實驗 4：自動化 GitHub 與 VS Code 工作流程

建置 MCP 工具，複製經明確授權的 GitHub 存放庫，並在 VS Code 中開啟
使用 MCP SDK 在 VS Code 中開啟複製後的資料夾 **2.3.0**.
本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**程度:** 中級。 **時間:** 45–90 分鐘，不含環境設定、下載
與雲端資源佈建。

## 學習目標

- 區分模型意圖與操作者授權。
- 在將工具加入代理程式之前，限制檔案系統與程序的存取權限。
- 傳回具型別的結果與明確的執行錯誤。
- 使用隔離的測試樣本，透過實際 MCP 路由測試會產生副作用的工具。
- 區分本機教學程式碼與經過驗證的正式環境服務。

## 先備條件

完成 [實驗 1–3](../README.md#learning-path)。安裝 CPython **3.13.17**
與 Git。實際啟動編輯器還需要 VS Code 或 VS Code
Insiders，並取得操作者的明確核准。除錯時可選擇使用 debugpy
**1.8.22** 與 [Inspector **2.18.0**](../inspector/README.md).
測試不需要模型訂閱。

## 設計工具

閱讀 [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/src/server.py)。它提供
`git_clone_repo` 以及 `open_in_vscode`；複製而來的天氣工具已移除。
這些工具會傳回 Pydantic 模型，讓用戶端取得機器可讀的輸出。

操作者 (執行伺服器的人) 會設定一個專用且已存在的
`MCP_WORKSPACE`。允許清單是明確列出的允許值集合。
每個要求的資料夾都必須嚴格解析至允許清單範圍內。複製存放庫還
需要在 `MCP_ALLOWED_REPOSITORIES`.
中提供完全相符的 HTTPS GitHub URL。拒絕使用已存在的目標。Git 程序不會遞迴處理子模組
，並設有逾時上限。此處不使用 shell。

開啟專案是另一項獨立的副作用。必須要求 `MCP_ALLOW_EDITOR=1`
，並在 `MCP_VSCODE_EXE` 或
`MCP_VSCODE_INSIDERS_EXE`中指定受信任的原生可執行檔。這些工具不會將模型提供的路徑轉換成
shell 命令，也不會依賴 Windows 檔案關聯。

像 `destructiveHint: false` 這樣的註解
只是描述性中繼資料，並非
授權許可。經過驗證的部署仍需要個別使用者權限，並在複製存放庫或啟動編輯器前提供確認流程。

## 執行範例

請依照 [範例中的確切設定步驟與命令](code/github_mcp_server/README.md).
進行操作。預設情況下，探索功能可正常使用，但兩項工具都會拒絕產生副作用。在 Inspector 中探索結構描述與錯誤結果時，請維持此預設值。
。
使用 `git_clone_repo` 搭配 HTTPS GitHub URL 與新的相對資料夾
進行測試，但不要設定允許清單。預期會收到指出存放庫不在
中的錯誤 `MCP_ALLOWED_REPOSITORIES`；不應開始複製作業。

若要使用桌面版 Agent Builder 或 Copilot 代理程式模式，請手動加入本機
Streamable HTTP 端點，或設定 stdio 程序。僅使用支援目標通訊協定的主機
版本，並且只核准預期使用的工具。
請選擇帳戶中可用的模型；不要依賴
舊版工作坊中的模型名稱。

操作者設定好工作區、存放庫允許清單與編輯器之後，
提示範例如下：

```text
Clone the approved repository into a new lesson-project folder.
Show the result and ask before opening that folder in the editor.
Don't change, commit, push, or deploy anything in the cloned repository.
```

工具提示不能取代由主機強制執行的確認流程。請勿提供
憑證，也不要在自動化
驗證期間對真實存放庫執行此提示。

## 在不產生外部異動的情況下進行測試

請從 [模組根目錄驗證環境](../README.md#install-and-test-the-complete-module):

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

執行。Git 測試會建立並複製暫存的本機存放庫。它只會替換遠端 GitHub 來源，
因此實際的 Git 與檔案系統行為都會在測試樣本中執行。編輯器測試會擷取確切的原生程序呼叫
，但不會開啟應用程式。重複目標、無效 URL、路徑逸出、
權限與逾時等情況，都會透過 MCP 傳回明確錯誤。
。

這些測試無法證明實際 GitHub 複製作業或桌面 GUI 的行為。只有在取得
個別許可且使用專用目錄時，才執行這類檢查。部署前請參閱
[正式環境注意事項](../README.md#connect-and-deploy-safely) 。
任何會啟動程序的服務。

## 檢查與疑難排解

為什麼範例提示不足以構成授權？模型可以要求使用工具，但
伺服器會強制執行工作區、URL 允許清單與編輯器
切換限制；正式環境的主機還需要使用者專屬的確認流程。如果呼叫
在核准後仍遭拒絕，請依照
中的範例說明，檢查確切的 URL、既有工作區與 [相對資料夾。](code/github_mcp_server/README.md#troubleshooting).

## 工作坊成果

你已練習模型選擇、新式工具探索、瀏覽器自動化、
具型別的天氣功能，以及具授權意識的工作流程工具。
上一個單元： [實驗 3：建置並除錯天氣伺服器](../lab3/README.md).
繼續前往
[模組 11](../../11-MCPServerHandsOnLabs/README.md)，或重新檢視
[模組 10 概覽](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->