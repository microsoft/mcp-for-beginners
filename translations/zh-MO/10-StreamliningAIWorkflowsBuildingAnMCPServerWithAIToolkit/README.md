# 使用 Microsoft Foundry Toolkit 建立 MCP 工作流程

上一課： [模組 07：早期採用的經驗](../07-LessonsfromEarlyAdoption/README.md).
將 MCP 概念應用於瀏覽器代理程式、天氣伺服器，以及
已授權的 Git/編輯器工作流程。
本課以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

本課是 <strong>中級</strong> 進階內容。請先完成
有關 MCP 用戶端、伺服器和工具的前置課程。每個實驗需時
**45–90 分鐘**, 不包括安裝軟件、下載及任何雲端
資源佈建時間。各實驗環環相扣；Inspector 頁面是
實驗 2–4 使用的選讀參考資料。

代理程式 <strong>代理程式</strong> 是一種使用模型和工具執行
任務的應用程式。 <strong>主機</strong> 負責執行代理程式，而 MCP <strong>用戶端</strong> 則將其連接至
<strong>伺服器</strong>, ，伺服器會提供工具等功能。工具用於執行操作；資源用於提供資料；提示則提供可重用的訊息
範本。
部署 <strong>部署</strong> 是指服務提供者為模型指定的實例名稱。
例如，瀏覽器實驗中的 Python 代理程式就是主機， `mcp.Client` 則是
用戶端，而瀏覽器介接器則是伺服器。
**stdio** 透過標準輸入和輸出連接本機用戶端與伺服器。
Streamable HTTP 則改用 HTTP 要求； `127.0.0.1` 是目前
電腦的迴路位址，而非公用網絡位址。

## 學習路徑

| 實驗 | 你將學到的內容 | 可執行範例 |
| --- | --- | --- |
| [1：探索模型和代理程式](lab1/README.md) | 比較部署、設計提示，並識別主機、/用戶端/伺服器之間的界線 | 這個僅使用介面的練習不會用到 MCP 伺服器 |
| [2：連接瀏覽器代理程式](lab2/README.md) | 探索工具、自動化 Chromium，並將工具呼叫轉換為模型服務提供者所需的格式 | [瀏覽器介接器和代理程式](lab2/code/README.md) |
| [3：建立天氣伺服器](lab3/README.md) | 發佈具型別的工具、資源和提示；偵錯 stdio 和 HTTP | [天氣範例](lab3/code/weather_mcp/README.md) |
| [4：自動化開發工作流程](lab4/README.md) | 授權 GitHub 複製存放庫及啟動編輯器；在不對外部作出寫入的情況下進行測試 | [Git/編輯器範例](lab4/code/github_mcp_server/README.md) |

原有的 [工作坊影片](https://youtu.be/r34Csn3rkeQ) 及螢幕截圖
早於這次遷移。請使用已納入存放庫的程式碼和命令，而非
重建舊版 Toolkit 範本檔案。

## 版本及先決條件

可重現的基準版本為 CPython **3.13.17**, MCP Python SDK **2.3.0**,
OpenAI Python SDK **3.65.0**, Playwright **1.65.2**, debugpy **1.8.22**,
pytest **9.2.0**, 及可選的 Inspector **2.18.0** 搭配 Node.js **26.14.0 LTS**.
模型服務提供者和瀏覽器程式庫所指定的版本，是經測試可用的版本，
並非聲稱它們是最新發佈的套件。

請先安裝 Python 和 Git。如要進行視覺化練習，請安裝 VS Code、
Python 和 Python Debugger 擴充功能，以及
[Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools).
GitHub Copilot 為選用項目。使用預設的瀏覽器和
天氣/流程或執行自動化測試，均不需要 Azure 資源或憑證。

**Microsoft Foundry** 是目前的產品名稱。Toolkit 介面標籤及
服務提供者的可用情況，視乎擴充功能版本和帳戶而定。模型
部署名稱屬於你的資源；請勿以舊螢幕截圖中的模型名稱代替。選用的代理程式會使用
Azure OpenAI in Microsoft Foundry Models 的 v1 API
[Azure OpenAI in Microsoft Foundry Models 的 v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
並透過 `/openai/v1/`，而非已停用的 GitHub Models 端點或過時的預覽 API。

## 安裝並測試整個模組

請在此目錄中執行以下 PowerShell 命令。較短的虛擬環境
路徑可避免觸及 Windows 的舊版最大路徑限制，並用於安裝 `pywin32` 相依套件。
請使用新的環境，不要重用其他專案的直譯器。

```powershell
python --version
python -m venv "$env:TEMP\mcp10-env"
$python = "$env:TEMP\mcp10-env\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python -m pytest -q tests
& $python .\lab2\code\agent.py
```

預期會有若干測試，且全部通過。代理程式以預設設定執行時，會啟動
Chromium、前往隨附頁面，並輸出 `resultType: "complete"` ，其
`structuredContent.title` 等於 `MCP browser lesson`。此流程不會呼叫模型。
在 macOS/Linux 上，請使用 `python3`、較短的路徑，例如 `/tmp/mcp10-env`，並使用該
環境的 `bin/python`；Playwright 在 Linux 上可能需要系統先決條件
`python -m playwright install --with-deps chromium`.

已提交的鎖定檔記錄了確切的相依套件版本及雜湊值。除了 pip 之外，
亦可選擇安裝 uv **0.13.10** 然後執行：

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

這些課程會直接執行原始碼，並非已安裝的 Python 發佈套件。如果
套件代管服務無法使用，請使用獲批准的鏡像，或解決 TLS
問題；請勿停用憑證驗證。請參閱
[Inspector 設定](inspector/README.md) 以了解其選用的從原始碼建置方式。

### 變更相依套件

請讓 `pyproject.toml`, `uv.lock`、以及 `requirements.lock` 保持同步。完成
有意進行的相依套件變更後，請使用文件所述的 uv 版本，在此目錄中重新產生
兩個鎖定檔：

```powershell
uv lock
uv export --frozen --extra dev --no-emit-project -o requirements.lock
```

有需要時請更新上方的版本基準。Sample 驗證工作流程會
檢查資訊清單是否與 `uv.lock` 一致，以及經雜湊驗證的
requirements 是否與凍結匯出版本相符。接着會在兩個獨立的全新環境中，測試文件所述的兩種安裝
方式，包括本機 HTTP 用戶端和/伺服器
測試，以及瀏覽器代理程式預設的本機頁面流程。這些檢查不會
驗證可選的即時模型存取、Azure 登入或對外部 GitHub 的寫入操作。

## 了解連線方式

在這些範例中，用戶端可透過探索功能了解伺服器的身分、
支援的版本和功能。用戶端會使用
`Client(..., mode="2026-07-28")` 然後使用
`client.session.send_discover("2026-07-28")`，驗證具型別的回應，
並採用該回應。這會繞過由明確版本模式填入的模擬探索快取。
此流程會檢查所公告的版本，絕不會
改用 `initialize`。SDK 2.3.0 會處理每個要求的版本、用戶端功能、
身分中繼資料、HTTP `Mcp-Method`/`Mcp-Name` 標頭、伺服器身分、
快取提示，以及 `resultType`。每個 HTTP 要求均可獨立處理；這些
範例不使用 `Mcp-Session-Id`、可續傳的 SSE 或隱含連線狀態。

測試會涵蓋 SDK 中工具、資源和提示的路由。測試使用
模擬天氣、暫存的本機 Git 存放庫、已擷取的編輯器
呼叫，以及模擬的服務提供者回應。測試不會建立 GitHub
存放庫、開啟編輯器、部署至 Azure，或產生模型費用。

## 安全地連線和部署

桌面工具宜使用 stdio。HTTP 只會繫結至 `127.0.0.1`；其 Host/Origin
允許清單已啟用。託管於雲端的代理程式無法存取你的本機迴路
位址。實驗中的 HTTP 伺服器沒有驗證機制，並非適用於正式環境的
服務。請勿透過公用通道公開這些伺服器，或更改繫結位址
作為 `0.0.0.0` 捷徑。

如要用於正式環境，請實作 TLS、使用受眾限制權杖的 MCP 授權、
每位使用者的工具權限、明確的來源允許清單、配額、逾時設定，
以及隔離的工作者。請勿將服務提供者憑證轉交 MCP 伺服器，亦不要
將伺服器/頁面上的文字視為執行變更操作的授權。部署前請參閱
[MCP 安全最佳做法](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
。

## 疑難排解

- 如果 `python --version` 不是 3.13.17，請安裝該版本，並在安裝鎖定檔之前重新建立
  環境。
- 如果尚未安裝 Chromium，請使用相同的 `playwright install chromium` 命令
  ，並指定執行代理程式時所用的 `$python` 直譯器重新執行。
- 如果連接埠 3001 已被使用，請在啟動
  下一個伺服器前停止其他伺服器，或設定 `PORT` 並更新用戶端 URL。
- 如果 `server/discover` 逾時，請檢查 Python 版本、環境及
  伺服器錯誤。探索完成之前，執行都不算成功。
- 使用測試固定項目的測試，並不能證明即時服務提供者、GitHub 複製存放庫，
  或桌面主機可以正常運作。請分別按照各實驗的選用即時操作步驟進行。

## 後續步驟

從 [實驗 1](lab1/README.md)開始。完成實驗 4 後，請接着學習
[模組 11：MCP 伺服器實作實驗](../11-MCPServerHandsOnLabs/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->