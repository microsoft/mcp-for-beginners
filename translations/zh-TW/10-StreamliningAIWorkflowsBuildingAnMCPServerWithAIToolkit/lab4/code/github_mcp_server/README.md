# GitHub 工作流程 MCP 伺服器

學習如何明確授權 Git 複製與編輯器啟動。
本課程適用於 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 CPython **3.13.17**, MCP SDK **2.3.0**, 選用的 debugpy **1.8.22**,
以及選用的 Inspector **2.18.0**. 這些本機教學工具並非
經過驗證的正式服務。

這是 [Lab 4](../../README.md)的可執行配套內容。伺服器提供
兩個工具，但操作人員必須明確授權其副作用。
允許清單是操作人員允許使用的儲存庫 URL 集合。

## 安裝與執行

在 PowerShell 中從此目錄執行：

```powershell
python -m venv "$env:TEMP\mcp10-github"
$python = "$env:TEMP\mcp10-github\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

端點為 `http://127.0.0.1:3001/mcp`。對於 stdio 用戶端，請使用相同的
直譯器搭配 `src\__init__.py stdio`。兩個工具會立即列出，
但在操作人員設定權限前，會拒絕執行副作用。
完成後按 Ctrl+C 停止 HTTP 伺服器。

對 uv 而言，將 `UV_PROJECT_ENVIRONMENT` 設為簡短且專用的路徑，例如
`$env:TEMP\mcp10-github-uv`。若要使用已提交的傳遞相依性解析結果，請執行
`uv sync --frozen --extra dev
--python 3.13.17`，接著執行 `uv run --frozen python src/__init__.py http`.
請參閱 [模組的設定與平台注意事項](../../../README.md#install-and-test-the-complete-module).

## 授權特定工作流程

變更環境之前，請先停止監聽器。在自己的終端機中，
選擇一個專用且已存在的工作區，不要使用課程教材 checkout。
使用你有權讀取的 HTTPS GitHub 儲存庫：

```powershell
$env:MCP_WORKSPACE = "C:\mcp-workshop"
$env:MCP_ALLOWED_REPOSITORIES = "https://github.com/YOUR-OWNER/YOUR-REPOSITORY"
# Optional, only after approving desktop launches:
$env:MCP_ALLOW_EDITOR = "1"
$env:MCP_VSCODE_EXE = "C:\PATH-TO-TRUSTED-VSCODE\Code.exe"
& $python .\src\__init__.py http
```

請先自行建立 `C:\mcp-workshop` ；伺服器不會替你選擇工作區
和/Linux 上，使用原生 VS Code 可執行檔的絕對路徑，而非
shell 包裝指令。Insiders 版本使用 `MCP_VSCODE_INSIDERS_EXE` 以及
`use_insiders: true` 工具引數。

| 工具 | 引數 | 成功時的結構化結果 |
| --- | --- | --- |
| `git_clone_repo` | `repo_url`, `target_folder` | 資料夾與 URL |
| `open_in_vscode` | `folder_path`, `use_insiders` | 資料夾與編輯器 |

複製時請使用完全相符的允許清單 URL，以及新的相對目標資料夾。
編輯器啟動會使用既有的相對資料夾，並可選擇性提供 `use_insiders`.
多個核准的儲存庫 URL 可以用逗號分隔。不接受萬用字元、
URL 中的憑證、本機 Git URL 或任意主機。
不會遞迴複製子模組。資料夾引數解析後必須嚴格位於
工作區內。請勿授予不受信任的本機使用者此
工作區的寫入權限：路徑檢查無法防範並行檔案系統變更。

請先使用
[共用的 Inspector 指示](../../../inspector/README.md)來測試工具探索與拒絕行為。實際複製
需要操作人員核准及網路存取。工具結果確認已啟動編輯器，
並不能證明其 GUI 已呈現，也不能證明專案值得信任。
檢查複製的程式碼，並在啟用擴充功能、
工作或專案指令碼前使用 VS Code 工作區信任功能。

## 偵錯與測試

停止監聽器，並在 debugpy 下啟動：

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

在 VS Code 中選取環境，並將 Python Debugger 附加至連接埠 5678。
分別連線 MCP 用戶端；不存在自動 Toolkit 啟動設定檔。

若要在不執行外部 GitHub 或桌面操作的情況下測試工具，請使用
[模組根目錄驗證環境](../../../README.md#install-and-test-the-complete-module).
從模組目錄執行：

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

測試會使用暫存 Git 儲存庫、擷取的編輯器程序，以及實際的 MCP
工具派送。它們不會從 GitHub 複製、修改課程教材 checkout，
或啟動實際的編輯器。

## 部署界線

HTTP 綁定至 loopback，並使用精確的 Host/Origin 允許清單。設定 `PORT` 以變更
它，並更新所有用戶端 URL。請勿公開未經驗證的監聽器。
桌面應用程式請優先使用 stdio。正式環境使用需要
[授權與隔離控制](../../../README.md#connect-and-deploy-safely)
，如模組總覽所述。

## 疑難排解

- 如果複製遭拒，請確認 URL 與
  `MCP_ALLOWED_REPOSITORIES`中的項目完全相符，而且 `MCP_WORKSPACE` 存在。變更環境變數後，請重新啟動
  伺服器。
- 如果目標已存在，請選擇其他相對資料夾。逾時後，
  請檢查任何部分複製的目標，再重試。
- 如果編輯器啟動遭拒，請確認你的核准、 `MCP_ALLOW_EDITOR`,
  原生可執行檔路徑，以及資料夾已存在。嘗試啟動
  不代表編輯器視窗已開啟。
- 如果連接埠 3001 正忙碌，請停止其他監聽器，或設定 `PORT` 並更新
  用戶端 URL。

返回 [Lab 4](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->