# GitHub 工作流程 MCP 伺服器

了解 Git 複製及啟動編輯器的明確授權方式。
本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 CPython **3.13.17**, MCP SDK **2.3.0**, 可選的 debugpy **1.8.22**,
及可選的 Inspector **2.18.0**. 這些本機教學工具並非
經身份驗證的正式服務。

這是 [Lab 4](../../README.md)的可執行配套。伺服器提供
兩個工具，但操作人員必須明確授權其副作用。
允許清單是操作人員准許使用的儲存庫 URL 集合。

## 安裝及執行

在 PowerShell 中從此目錄執行：

```powershell
python -m venv "$env:TEMP\mcp10-github"
$python = "$env:TEMP\mcp10-github\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

端點為 `http://127.0.0.1:3001/mcp`。對於 stdio 用戶端，請使用相同的
直譯器，並加上 `src\__init__.py stdio`。兩個工具會立即列出，
但操作人員設定權限前，系統會拒絕執行副作用。
完成後，按 Ctrl+C 停止 HTTP 伺服器。

使用 uv 時，請將 `UV_PROJECT_ENVIRONMENT` 設為簡短的專用路徑，例如
`$env:TEMP\mcp10-github-uv`。若要使用已提交的傳遞相依項解析結果，請執行
`uv sync --frozen --extra dev
--python 3.13.17`，然後 `uv run --frozen python src/__init__.py http`.
請參閱 [模組的設定及平台備註](../../../README.md#install-and-test-the-complete-module).

## 授權特定工作流程

變更環境前，請先停止監聽程式。在自己的終端機中，
選擇一個現有的專用工作區，該工作區不可是課程教材的檢出目錄。
使用你獲授權讀取的 HTTPS GitHub 儲存庫：

```powershell
$env:MCP_WORKSPACE = "C:\mcp-workshop"
$env:MCP_ALLOWED_REPOSITORIES = "https://github.com/YOUR-OWNER/YOUR-REPOSITORY"
# Optional, only after approving desktop launches:
$env:MCP_ALLOW_EDITOR = "1"
$env:MCP_VSCODE_EXE = "C:\PATH-TO-TRUSTED-VSCODE\Code.exe"
& $python .\src\__init__.py http
```

先自行建立 `C:\mcp-workshop` ；伺服器不會代你選擇工作區
。在 macOS/Linux 上，請使用絕對路徑指定原生 VS Code 可執行檔，而非
shell 包裝程式。Insiders 版本使用 `MCP_VSCODE_INSIDERS_EXE` 及
`use_insiders: true` 工具引數。

| 工具 | 引數 | 成功時的結構化結果 |
| --- | --- | --- |
| `git_clone_repo` | `repo_url`, `target_folder` | 資料夾及 URL |
| `open_in_vscode` | `folder_path`, `use_insiders` | 資料夾及編輯器 |

複製儲存庫時，請使用完全相符的允許清單 URL 及新的相對目標資料夾。
啟動編輯器時，請指定現有的相對資料夾，並可選擇指定 `use_insiders`.
多個已批准的儲存庫 URL 可以逗號分隔。不接受萬用字元、
URL 中的憑證、本機 Git URL 或任意主機。
不會遞迴複製子模組。資料夾引數解析後必須嚴格位於
工作區之內。請勿授予不受信任的本機用戶對該工作區的寫入權限：
路徑檢查無法防止並行檔案系統變更，亦不是沙箱。

請先使用
[共用的 Inspector 指引](../../../inspector/README.md)測試工具探索及拒絕操作的行為。實際複製
需要操作人員批准及網絡存取。工具結果確認已啟動編輯器，
並不代表其圖形介面已顯示，也不代表專案可信。
請檢查複製的程式碼，並在啟用擴充功能、
工作或專案指令碼前，使用 VS Code 工作區信任功能。

## 偵錯及測試

停止監聽程式，並在 debugpy 下啟動：

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

在 VS Code 中選擇環境，並使用 Python Debugger 連接至連接埠 5678。
請另外連接 MCP 用戶端；目前沒有自動 Toolkit 啟動設定檔。

若要在不執行外部 GitHub 或桌面操作的情況下測試工具，請使用
[模組根目錄驗證環境](../../../README.md#install-and-test-the-complete-module).
在模組目錄中執行：

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

測試會使用臨時 Git 儲存庫、擷取的編輯器程序，以及實際的 MCP
工具派送。測試不會從 GitHub 複製內容、不會修改課程教材的檢出目錄，
亦不會啟動實際的編輯器。

## 部署界限

HTTP 會繫結至迴路位址，並採用精確的 Host/及 Origin 允許清單。設定 `PORT` 即可變更
此設定，並更新所有用戶端 URL。請勿公開未經身份驗證的監聽程式。
桌面應用程式應優先使用 stdio。正式環境使用時，必須具備
[授權及隔離控制](../../../README.md#connect-and-deploy-safely)
（如模組概覽所述）。

## 疑難排解

- 若複製操作遭拒，請檢查 URL 是否與
  `MCP_ALLOWED_REPOSITORIES`中的項目完全相符，並確認 `MCP_WORKSPACE` 已存在。變更環境變數後，請重新啟動
  伺服器。
- 若目標已存在，請選擇另一個相對資料夾。發生逾時後，
  請先檢查任何未完成的目標，再重試。
- 若啟動編輯器遭拒，請確認你的批准、 `MCP_ALLOW_EDITOR`,
  原生可執行檔路徑及現有資料夾。嘗試啟動
  並不代表編輯器視窗已開啟。
- 若連接埠 3001 正被使用，請停止其他監聽程式，或設定 `PORT` 並更新
  用戶端 URL。

返回 [Lab 4](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->