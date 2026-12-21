# 使用 Microsoft Foundry Toolkit 建立 MCP 工作流程

上一課： [模組 07：早期採用的經驗](../07-LessonsfromEarlyAdoption/README.md).
將其 MCP 概念應用於瀏覽器代理程式、天氣伺服器，以及一個
已授權的 Git/編輯器工作流程。
本課以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這是 <strong>中級</strong> 初階學習路徑的延伸內容。請先完成
有關 MCP 用戶端、伺服器和工具的前置課程。每個實驗需時
**45–90 分鐘**, 不包括軟件設定、下載，以及任何雲端
資源佈建。各實驗會逐步建基於之前的內容；Inspector 頁面是
實驗 2–4 使用的可選參考資料。

一個 <strong>代理程式</strong> 是會使用模型和工具來執行
任務的應用程式。 <strong>主機</strong> 會執行代理程式，而 MCP <strong>用戶端</strong> 會將它連接至
<strong>伺服器</strong>, ，伺服器會公開工具等功能。工具會執行
操作；資源會提供資料；提示則會提供可重用的訊息
範本。 <strong>部署</strong> 是供應商為模型命名的執行個體。
例如，瀏覽器實驗中的 Python 代理程式是主機， `mcp.Client` 是
用戶端，而瀏覽器介接器是伺服器。
**stdio** 會透過標準輸入和輸出連接本機用戶端和伺服器。
Streamable HTTP 則改用 HTTP 要求； `127.0.0.1` 是目前
電腦的迴圈位址，而非公用網絡位址。

## 學習路徑

| 實驗 | 你將學到的內容 | 可執行範例 |
| --- | --- | --- |
| [1：探索模型和代理程式](lab1/README.md) | 比較部署、設計提示，並識別主機/用戶端/伺服器之間的界線 | 這個只使用 UI 的練習不涉及 MCP 伺服器 |
| [2：連接瀏覽器代理程式](lab2/README.md) | 探索工具、自動化 Chromium，並將工具呼叫轉換為模型供應商所需的格式 | [瀏覽器介接器和代理程式](lab2/code/README.md) |
| [3：建立天氣伺服器](lab3/README.md) | 發佈具型別的工具、資源和提示；偵錯 stdio 和 HTTP | [天氣範例](lab3/code/weather_mcp/README.md) |
| [4：自動化開發工作流程](lab4/README.md) | 授權 GitHub 複製儲存庫和啟動編輯器；測試時不對外部服務寫入資料 | [Git/編輯器範例](lab4/code/github_mcp_server/README.md) |

原有的 [工作坊影片](https://youtu.be/r34Csn3rkeQ) 和螢幕截圖
早於這次遷移。請使用已簽入的程式碼和指令，而不要
重建舊版 Toolkit 範本檔案。

## 版本和先決條件

可重現的基準版本為 CPython **3.13.17**, MCP Python SDK **2.3.0**,
OpenAI Python SDK **3.65.0**, Playwright **1.65.2**, debugpy **1.8.22**,
pytest **9.2.0**, 以及可選的 Inspector **2.18.0** 搭配 Node.js **26.14.0 LTS**.
模型供應商和瀏覽器程式庫所固定的版本，是經測試可用的版本，
並非聲稱它們是最新發佈的套件版本。

先安裝 Python 和 Git。如要進行視覺化練習，請安裝 VS Code、
Python 和 Python Debugger 擴充功能，以及
[Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools).
GitHub Copilot 為可選項。預設的瀏覽器和
天氣/流程或自動化測試均不需要 Azure 資源或憑證。

**Microsoft Foundry** 是目前的產品名稱。Toolkit UI 標籤和
供應商是否可用，視乎擴充功能版本和帳戶而定。模型
部署名稱屬於你的資源；請勿以舊螢幕截圖中的模型名稱代替。可選的代理程式會使用
其
[Azure OpenAI in Microsoft Foundry Models v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
，而非已淘汰的 GitHub Models 端點或過時的預覽 API。 `/openai/v1/`（不適用）

## 安裝並測試完整模組

在此目錄中執行以下 PowerShell 指令。較短的虛擬環境
路徑可避免 Windows 舊有的最大路徑長度限制，該限制會影響 `pywin32` 相依性。
請建立新的環境，而不要重用其他專案的直譯器。

```powershell
python --version
python -m venv "$env:TEMP\mcp10-env"
$python = "$env:TEMP\mcp10-env\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python -m pytest -q tests
& $python .\lab2\code\agent.py
```

預期會有若干測試，且全部通過。代理程式的預設執行會啟動
Chromium、瀏覽內置頁面，並輸出 `resultType: "complete"` ，其中
`structuredContent.title` 等於 `MCP browser lesson`。它不會呼叫模型。
在 macOS/和 Linux 上，請使用 `python3`，例如使用較短的路徑 `/tmp/mcp10-env`，並使用該
環境的 `bin/python`；Playwright 的 Linux 系統先決條件可能需要
`python -m playwright install --with-deps chromium`.

已簽入的鎖定檔記錄確切的相依性版本和雜湊值。除了 pip 之外，
你也可以安裝 uv **0.13.10** 並執行：

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

這些課程是直接從原始碼執行，並非已安裝的 Python 發行套件。如果
套件主機無法使用，請使用獲批准的鏡像，或解決 TLS
問題；不要停用憑證驗證。請參閱
[Inspector 設定](inspector/README.md) 了解可選的從原始碼建置方式。

### 變更相依性

請確保 `pyproject.toml`, `uv.lock`、以及 `requirements.lock` 保持同步。若要
有意變更相依性，請使用文件所述的 uv 版本，從此目錄重新產生
兩個鎖定檔：

```powershell
uv lock
uv export --frozen --extra dev --no-emit-project -o requirements.lock
```

需要時請更新上方的版本基準。Sample 驗證工作流程會
檢查資訊清單是否與 `uv.lock` 一致，以及經雜湊驗證的
requirements 是否與凍結匯出檔相符。然後會在兩個各自乾淨的環境中，測試文件列出的兩種安裝
方式，包括本機 HTTP 用戶端和/伺服器
測試，以及瀏覽器代理程式預設的本機頁面流程。這些檢查不會
驗證可選的即時模型存取、Azure 登入或對外部 GitHub 的寫入操作。

## 了解連線方式

在這些範例中，探索功能可讓用戶端了解伺服器的識別資料、
支援的版本和功能。用戶端會使用
`Client(..., mode="2026-07-28")` ，然後使用
`client.session.send_discover("2026-07-28")`，驗證具型別的回應，
並採用該回應。這會略過由明確版本模式填入的合成探索快取。
它會檢查所宣告的版本，而且絕不會
退回使用 `initialize`。SDK 2.3.0 會處理每個要求的版本、用戶端功能，
和識別資料中繼資料、HTTP `Mcp-Method`/`Mcp-Name` 標頭、伺服器識別資料、
快取提示，以及 `resultType`。每個 HTTP 要求都是獨立完整的；
範例不會使用 `Mcp-Session-Id`、可恢復的 SSE，或隱含的連線狀態。

測試會涵蓋 SDK 中用於工具、資源和提示的路由。測試使用
合成天氣資料、暫存的本機 Git 儲存庫、擷取的編輯器
呼叫，以及模擬的供應商回應。測試不會建立 GitHub
儲存庫、開啟編輯器、部署至 Azure，或產生模型費用。

## 安全地連接和部署

桌面工具最好使用 stdio。HTTP 只會繫結至 `127.0.0.1`；其 Host/Origin 允許清單
已啟用。雲端代管的代理程式無法連接你的本機迴圈
位址。實驗中的 HTTP 伺服器沒有驗證機制，並非供正式環境使用的
服務。請勿透過公開通道公開它們，也不要將繫結位址改為
， `0.0.0.0` 以求方便。

在正式環境中，請實作 TLS、使用受眾限制權杖的 MCP 授權、
每位使用者的工具權限、明確的來源允許清單、配額、逾時設定，
以及隔離的工作程序。不要將供應商憑證轉發至 MCP 伺服器，也不要
接受伺服器/頁面文字作為執行變更操作的授權。部署前請參閱
[MCP 安全最佳做法](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
。

## 疑難排解

- 如果 `python --version` 不是 3.13.17，請安裝該版本，並在安裝鎖定檔
  之前重新建立環境。
- 如果尚未安裝 Chromium，請使用相同的 `playwright install chromium` 指令
  ，並指定執行代理程式時使用的 `$python` 直譯器重新執行。
- 如果連接埠 3001 已在使用中，請在啟動下一個伺服器前停止另一個伺服器，
  或設定 `PORT` 並更新用戶端 URL。
- 如果 `server/discover` 逾時，請檢查 Python 版本、環境和
  伺服器錯誤。只有探索程序完成，才代表執行成功。
- 使用測試裝置的測試，並不能證明即時供應商、GitHub 複製儲存庫，
  或桌面主機可以正常運作。請分別按照各實驗的可選即時操作步驟進行。

## 下一步

請從 [實驗 1](lab1/README.md)開始。完成實驗 4 後，請繼續學習
[模組 11：MCP 伺服器實作實驗](../11-MCPServerHandsOnLabs/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->