# GitHub 工作流程 MCP 伺服器

學習 Git 複製及編輯器啟動的明確授權。
本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 CPython **3.13.17**, MCP SDK **2.3.0**, 可選的 debugpy **1.8.22**,
及可選的 Inspector **2.18.0**. 這些本機教學工具並非
經驗證的正式環境服務。

這是 [Lab 4](../../README.md)的可執行配套內容。伺服器提供
兩個工具，但操作者必須明確授權其副作用。
允許清單是操作者准許使用的儲存庫 URL 集合。

## 安裝及執行

在 PowerShell 的此目錄中執行：

```powershell
python -m venv "$env:TEMP\mcp10-github"
$python = "$env:TEMP\mcp10-github\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

端點為 `http://127.0.0.1:3001/mcp`。如使用 stdio 用戶端，請使用相同的
解譯器並加上 `src\__init__.py stdio`。兩個工具會立即列出，
但在操作者設定權限前，系統會拒絕執行副作用。
完成後，按 Ctrl+C 停止 HTTP 伺服器。

使用 uv 時，請將 `UV_PROJECT_ENVIRONMENT` 設為短而專用的路徑，例如
`$env:TEMP\mcp10-github-uv`。若要使用已提交的傳遞相依項解析結果，請執行
`uv sync --frozen --extra dev
--python 3.13.17`，然後 `uv run --frozen python src/__init__.py http`.
請參閱 [模組的設定及平台備註](../../../README.md#install-and-test-the-complete-module).

## 授權特定工作流程

更改其環境前，請先停止監聽程式。在你自己的終端機中，
選擇一個專用且已存在的工作區，而該工作區不可是課程資料庫的 checkout。
使用你獲授權讀取的 HTTPS GitHub 儲存庫：

```powershell
$env:MCP_WORKSPACE = "C:\mcp-workshop"
$env:MCP_ALLOWED_REPOSITORIES = "https://github.com/YOUR-OWNER/YOUR-REPOSITORY"
# Optional, only after approving desktop launches:
$env:MCP_ALLOW_EDITOR = "1"
$env:MCP_VSCODE_EXE = "C:\PATH-TO-TRUSTED-VSCODE\Code.exe"
& $python .\src\__init__.py http
```

先自行建立 `C:\mcp-workshop` ；伺服器不會替你選擇工作區
。在 macOS/／Linux 上，請使用絕對的原生 VS Code 可執行檔路徑，而非
shell 包裝程式。Insiders 版本使用 `MCP_VSCODE_INSIDERS_EXE` ，以及
`use_insiders: true` 工具引數。

| 工具 | 引數 | 成功的結構化結果 |
| --- | --- | --- |
| `git_clone_repo` | `repo_url`, `target_folder` | 資料夾及 URL |
| `open_in_vscode` | `folder_path`, `use_insiders` | 資料夾及編輯器 |

複製時請使用完全相符的允許清單 URL，以及新的相對目標資料夾。
啟動編輯器時，需使用現有的相對資料夾，以及可選的 `use_insiders`.
多個已批准的儲存庫 URL 可用逗號分隔。不接受萬用字元、
URL 中的憑證、本機 Git URL 或任意主機。
不會遞迴複製子模組。資料夾引數必須嚴格解析至
工作區內。不要允許不受信任的本機使用者對該工作區擁有寫入權限：
路徑檢查無法防範並行檔案系統變更，因此並非沙盒。

首先使用
[共用的 Inspector 指示](../../../inspector/README.md)來測試工具探索及拒絕行為。實際複製
需要操作者批准及網絡存取。工具結果確認編輯器
已啟動，並不代表其 GUI 已顯示，亦不代表專案可信。
檢閱複製的程式碼，並在啟用擴充功能、
工作或專案指令碼前使用 VS Code 工作區信任。

## 偵錯及測試

停止監聽程式，然後在 debugpy 下啟動：

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

在 VS Code 中選擇環境，並將 Python Debugger 附加至連接埠 5678。
另行連接 MCP 用戶端；目前沒有自動 Toolkit 啟動設定檔。

如要在不執行外部 GitHub 或桌面操作的情況下測試工具，請使用
[模組根目錄驗證環境](../../../README.md#install-and-test-the-complete-module).
在模組目錄中執行：

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

測試會使用暫存 Git 儲存庫、擷取的編輯器程序，以及實際的 MCP
工具派送。測試不會從 GitHub 複製內容、不會修改課程資料庫的 checkout，
亦不會啟動實際的編輯器。

## 部署界線

HTTP 會繫結至 loopback，並使用精確的 Host/Origin 允許清單。設定 `PORT` 即可更改
它，並更新所有用戶端 URL。不要公開未經驗證的監聽程式。
桌面應用程式建議使用 stdio。正式環境使用需要
[模組概覽中所述的授權及隔離控制](../../../README.md#connect-and-deploy-safely)
。

## 疑難排解

- 如果複製遭拒，請檢查 URL 是否與
  `MCP_ALLOWED_REPOSITORIES`中的項目完全相符，以及 `MCP_WORKSPACE` 是否存在。更改環境變數後，請重新啟動
  伺服器。
- 如果目標已存在，請選擇另一個相對資料夾。發生
  逾時後，請在重試前檢查任何部分複製的目標。
- 如果編輯器啟動遭拒，請確認你的批准、 `MCP_ALLOW_EDITOR`,
  原生可執行檔路徑及現有資料夾。嘗試啟動
  不代表編輯器視窗已開啟。
- 如果連接埠 3001 正忙碌，請停止其他監聽程式，或設定 `PORT` 並更新
  用戶端 URL。

返回 [Lab 4](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->