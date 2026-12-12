# GitHub 工作流程 MCP 伺服器

了解如何明確授權 Git 複製與啟動編輯器。
本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 CPython **3.13.17**, MCP SDK **2.3.0**, 選用的 debugpy **1.8.22**,
以及選用的 Inspector **2.18.0**. 這些本機教學工具並非
經過驗證的正式環境服務。

這是 [Lab 4](../../README.md)的可執行搭配教材。伺服器提供
兩個工具，但操作者必須明確授權其副作用。
允許清單是操作者允許使用的存放庫 URL 清單。

## 安裝與執行

在 PowerShell 中從此目錄執行：

```powershell
python -m venv "$env:TEMP\mcp10-github"
$python = "$env:TEMP\mcp10-github\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

端點是 `http://127.0.0.1:3001/mcp`。對於 stdio 用戶端，請使用相同的
直譯器，並加上 `src\__init__.py stdio`。兩個工具會立即列出，
但在操作者設定權限之前，系統會拒絕執行副作用。
完成後，按 Ctrl+C 停止 HTTP 伺服器。

使用 uv 時，請將 `UV_PROJECT_ENVIRONMENT` 設為較短且專用的路徑，例如
`$env:TEMP\mcp10-github-uv`。若要使用已提交的傳遞相依性解析結果，請執行
`uv sync --frozen --extra dev
--python 3.13.17`，然後執行 `uv run --frozen python src/__init__.py http`.
請參閱 [模組的設定與平台注意事項](../../../README.md#install-and-test-the-complete-module).

## 授權特定工作流程

變更環境設定前，請先停止監聽器。在您自己的終端機中，
選擇一個已存在且專用的工作區，而非課程教材的 checkout。
請使用您有權讀取的 HTTPS GitHub 存放庫：

```powershell
$env:MCP_WORKSPACE = "C:\mcp-workshop"
$env:MCP_ALLOWED_REPOSITORIES = "https://github.com/YOUR-OWNER/YOUR-REPOSITORY"
# Optional, only after approving desktop launches:
$env:MCP_ALLOW_EDITOR = "1"
$env:MCP_VSCODE_EXE = "C:\PATH-TO-TRUSTED-VSCODE\Code.exe"
& $python .\src\__init__.py http
```

請先自行建立 `C:\mcp-workshop` ；伺服器不會替您選擇工作區
在 macOS/和 Linux 上，請使用絕對路徑的原生 VS Code 可執行檔路徑，而不要使用
shell 包裝程式。Insiders 使用 `MCP_VSCODE_INSIDERS_EXE` 以及
`use_insiders: true` 工具引數。

| 工具 | 引數 | 成功時的結構化結果 |
| --- | --- | --- |
| `git_clone_repo` | `repo_url`, `target_folder` | 資料夾與 URL |
| `open_in_vscode` | `folder_path`, `use_insiders` | 資料夾與編輯器 |

請使用允許清單中的完整 URL，以及新的相對目標資料夾來複製存放庫。
啟動編輯器時，需指定已存在的相對資料夾，並可選擇提供 `use_insiders`.
多個核准的存放庫 URL 可用逗號分隔。不接受萬用字元、
URL 中的認證資訊、本機 Git URL 或任意主機。
不會遞迴複製子模組。資料夾路徑必須嚴格解析在
工作區內。請勿授予不受信任的本機使用者對該工作區的寫入權限：
路徑檢查無法防範並行檔案系統變更，因此並非安全沙箱。

請先使用
[共用的 Inspector 操作說明](../../../inspector/README.md)測試工具探索與拒絕行為。實際複製
需要操作者核准及網路存取。工具結果若確認已啟動編輯器，
並不能證明其圖形介面已呈現，或專案值得信任。
啟用擴充功能、
工作或專案指令碼之前，請先檢查複製的程式碼，並使用 VS Code 工作區信任功能。

## 偵錯與測試

停止監聽器，並在 debugpy 下啟動：

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

在 VS Code 中選取環境，並連接至連接埠 5678 上的 Python Debugger。
請分別連線 MCP 用戶端；目前沒有自動的 Toolkit 啟動設定檔。

若要在不執行外部 GitHub 或桌面操作的情況下測試工具，請使用
[模組根目錄驗證環境](../../../README.md#install-and-test-the-complete-module).
在模組目錄中執行：

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

測試會使用暫存 Git 存放庫、攔截的編輯器程序，以及實際的 MCP
工具派送。測試不會從 GitHub 複製存放庫、不會修改課程教材的 checkout，
也不會啟動實際的編輯器。

## 部署界線

HTTP 會繫結至迴圈位址，並使用精確的 Host/和 Origin 允許清單。設定 `PORT` 即可變更
此設定，並更新所有用戶端 URL。請勿公開未經驗證的監聽器。
桌面應用程式請優先使用 stdio。正式環境使用時，需要
[授權與隔離控管](../../../README.md#connect-and-deploy-safely)
如模組概觀所述。

## 疑難排解

- 若複製遭拒，請確認 URL 與
  `MCP_ALLOWED_REPOSITORIES`中的項目完全一致，且 `MCP_WORKSPACE` 已存在。變更環境變數後，請重新啟動
  伺服器。
- 若目標已存在，請選擇其他相對資料夾。發生
  逾時後，請先檢查任何部分建立的目標，再重試。
- 若啟動編輯器遭拒，請確認您已核准、 `MCP_ALLOW_EDITOR`,
  原生可執行檔路徑正確，且資料夾已存在。嘗試啟動
  並不能證明編輯器視窗已開啟。
- 若連接埠 3001 已被占用，請停止其他監聽器，或設定 `PORT` 並更新
  用戶端 URL。

返回 [Lab 4](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->