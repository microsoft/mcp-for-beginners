# 使用 Microsoft Foundry Toolkit 建立 MCP 工作流程

上一課： [模組 07：早期採用的經驗](../07-LessonsfromEarlyAdoption/README.md).
將 MCP 概念應用於瀏覽器代理、天氣伺服器，以及
已授權的 Git/編輯器工作流程。
本課以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

本課是初學者學習路徑的 <strong>中級</strong> 延伸課程。請先完成有關 MCP 用戶端、伺服器和工具的
前置課程。每個實驗需時
**45–90 分鐘**, 不包括軟件設定、下載及任何雲端
資源佈建。各實驗環環相扣；Inspector 頁面是實驗 2 至 4 使用的
選讀參考資料。

代理 <strong>代理</strong> 是一種應用程式，會使用模型和工具來執行
工作。 <strong>主機</strong> 會執行代理，而 MCP <strong>用戶端</strong> 會將它連接至
<strong>伺服器</strong>, 伺服器會提供工具等功能。工具會執行
操作；資源會提供資料；提示則會提供可重用的訊息範本。
部署 <strong>部署</strong> 是服務供應商為模型指定名稱的執行個體。
例如，瀏覽器實驗中的 Python 代理是主機， `mcp.Client` 則是
用戶端，而瀏覽器介接器是伺服器。
**stdio** 會透過標準輸入和輸出連接本機用戶端和伺服器。
Streamable HTTP 則使用 HTTP 要求； `127.0.0.1` 是目前
電腦的迴送位址，而非公開網絡位址。

## 學習路徑

| 實驗 | 你將學到的內容 | 可執行範例 |
| --- | --- | --- |
| [1：探索模型和代理](lab1/README.md) | 比較部署、設計提示，並識別主機、/用戶端/伺服器之間的界線 | 此 UI 專屬練習不會使用 MCP 伺服器 |
| [2：連接瀏覽器代理](lab2/README.md) | 探索工具、自動化 Chromium，並將工具呼叫轉換為模型供應商要求 | [瀏覽器介接器和代理](lab2/code/README.md) |
| [3：建立天氣伺服器](lab3/README.md) | 發佈具型別的工具、資源和提示；偵錯 stdio 和 HTTP | [天氣範例](lab3/code/weather_mcp/README.md) |
| [4：自動化開發工作流程](lab4/README.md) | 授權 GitHub 複製和啟動編輯器；在不對外部寫入的情況下測試 | [Git/編輯器範例](lab4/code/github_mcp_server/README.md) |

原有的 [工作坊影片](https://youtu.be/r34Csn3rkeQ) 和螢幕截圖
早於這次遷移。請使用已簽入的程式碼和命令，而不要
重建舊版 Toolkit 範本檔案。

## 版本和先決條件

可重現的基準版本為 CPython **3.13.17**, MCP Python SDK **2.3.0**,
OpenAI Python SDK **3.65.0**, Playwright **1.65.2**, debugpy **1.8.22**,
pytest **9.2.0**, 以及可選的 Inspector **2.18.0** 搭配 Node.js **26.14.0 LTS**.
模型供應商和瀏覽器程式庫的固定版本，都是經測試可用的版本，
並非聲稱它們是最新發佈的套件。

請先安裝 Python 和 Git。進行視覺化練習時，請安裝 VS Code、
Python 和 Python Debugger 擴充功能，以及
[Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools).
GitHub Copilot 為可選項目。使用預設的瀏覽器和
天氣/流程或執行自動化測試，均不需要 Azure 資源或認證。

**Microsoft Foundry** 是現時的產品名稱。Toolkit UI 標籤和
供應商可用性視乎擴充功能版本和帳戶而定。模型
部署名稱屬於你的資源；請勿以舊螢幕截圖中的模型名稱代替。可選的代理會使用
可選代理使用
[Microsoft Foundry Models 的 Azure OpenAI v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
網址為 `/openai/v1/`，而非已停用的 GitHub Models 端點或已過時的預覽 API。

## 安裝並測試完整模組

請在此目錄執行以下 PowerShell 命令。較短的虛擬環境
路徑可避免 Windows 的舊式最大路徑限制，影響 `pywin32` 相依項目。
請建立新環境，不要重用其他專案的直譯器。

```powershell
python --version
python -m venv "$env:TEMP\mcp10-env"
$python = "$env:TEMP\mcp10-env\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python -m pytest -q tests
& $python .\lab2\code\agent.py
```

預期測試數目大於零，而且沒有失敗。代理的預設執行會啟動
Chromium、瀏覽內置頁面，並輸出 `resultType: "complete"` 其值為
`structuredContent.title` 等於 `MCP browser lesson`。它不會呼叫模型。
在 macOS/和 Linux 上，請使用 `python3`、例如 `/tmp/mcp10-env`這類短路徑，以及該
環境的 `bin/python`；Playwright 在 Linux 上的系統先決條件可能需要
`python -m playwright install --with-deps chromium`.

已簽入的鎖定檔案記錄了相依項目的確切版本和雜湊值。你亦可
選擇使用 pip 以外的方式，安裝 uv **0.13.10** 並執行：

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

這些是直接執行原始碼的課程，並非已安裝的 Python 發佈套件。如
套件主機無法使用，請使用已批准的鏡像，或解決 TLS
問題；請勿停用憑證驗證。請參閱
[Inspector 設定](inspector/README.md) 了解其可選的原始碼建置方式。

### 變更相依項目

請保持 `pyproject.toml`, `uv.lock`、和 `requirements.lock` 同步。若要
有意變更相依項目，請使用文件指定的 uv 版本，從此目錄重新產生
兩個鎖定檔案：

```powershell
uv lock
uv export --frozen --extra dev --no-emit-project -o requirements.lock
```

有需要時，請更新上述版本基準。Sample 驗證工作流程
會檢查資訊清單是否與 `uv.lock` 一致，以及經雜湊檢查的
requirements 是否符合凍結匯出檔。接着會在各自獨立的全新環境中，測試文件列出的兩種安裝
方式，包括本機 HTTP 用戶端和/伺服器
測試，以及瀏覽器代理預設的本機頁面流程。這些檢查不會
驗證可選的即時模型存取、Azure 登入或對外部 GitHub 的寫入。

## 了解連線

在這些範例中，用戶端可透過探索了解伺服器的識別資料、
支援的版本和功能。用戶端會使用
`Client(..., mode="2026-07-28")` 然後使用
`client.session.send_discover("2026-07-28")`，驗證具型別的回應，
並採用該回應。這會略過由明確版本模式填入的模擬探索快取。
此方式會檢查所公告的版本，而且不會
回退至 `initialize`。SDK 2.3.0 會處理每個要求的版本、用戶端功能、
和識別資料中繼資料、HTTP `Mcp-Method`/`Mcp-Name` 標頭、伺服器識別資料、
快取提示，以及 `resultType`。每個 HTTP 要求都是獨立的；這些
範例不會使用 `Mcp-Session-Id`、可恢復的 SSE 或隱式連線狀態。

測試會涵蓋 SDK 中工具、資源和提示的路由。測試使用
模擬天氣、暫存的本機 Git 存放庫、擷取到的編輯器
呼叫，以及模擬的供應商回應。測試不會建立 GitHub
存放庫、開啟編輯器、部署至 Azure，或產生模型費用。

## 安全地連接和部署

桌面工具宜使用 stdio。HTTP 只會繫結至 `127.0.0.1`；其 Host/Origin
允許清單已啟用。雲端託管的代理無法連線至你的本機迴送
位址。實驗中的 HTTP 伺服器沒有驗證機制，亦非供生產環境使用的
服務。請勿透過公開通道公開這些伺服器，或更改繫結位址
為 `0.0.0.0` 作為捷徑。

在生產環境中，請實作 TLS、使用受眾限制權杖的 MCP 授權、
每位使用者的工具權限、明確的來源允許清單、配額、逾時設定，
以及隔離的工作者。請勿將供應商認證轉交 MCP 伺服器，亦不要
接受伺服器/頁面文字作為執行變更操作的依據。部署前請參閱
[MCP 安全性最佳做法](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
。

## 疑難排解

- 如果 `python --version` 不是 3.13.17，請安裝該版本，並在安裝鎖定檔案前重新建立
  環境。
- 如果尚未安裝 Chromium，請使用相同的 `playwright install chromium` 命令
  和 `$python` 執行代理時所用的直譯器重試。
- 如果連接埠 3001 已被使用，請先停止其他伺服器，再啟動
  下一個伺服器，或設定 `PORT` 並更新用戶端 URL。
- 如果 `server/discover` 逾時，請檢查 Python 版本、環境和
  伺服器錯誤。探索完成前，執行尚未成功。
- 使用測試裝置的測試，並不能證明即時供應商、GitHub 複製操作
  或桌面主機可正常運作。請分別按照各實驗的可選即時步驟操作。

## 後續步驟

從 [實驗 1](lab1/README.md)開始。完成實驗 4 後，繼續學習
[模組 11：MCP 伺服器實作實驗](../11-MCPServerHandsOnLabs/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->