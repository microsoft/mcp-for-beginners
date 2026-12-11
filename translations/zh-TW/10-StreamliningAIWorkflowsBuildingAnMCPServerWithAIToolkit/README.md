# 使用 Microsoft Foundry Toolkit 建立 MCP 工作流程

前一課： [模組 07：早期採用的經驗](../07-LessonsfromEarlyAdoption/README.md).
將 MCP 概念應用於瀏覽器代理、天氣伺服器，以及
已授權的 Git/編輯器工作流程。
本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這是一門 <strong>中階</strong> 進階課程。請先完成
先前關於 MCP 用戶端、伺服器和工具的課程。每個實驗約需
**45–90 分鐘**, 不含軟體設定、下載及任何雲端
資源佈建時間。各實驗彼此相依；Inspector 頁面是
實驗 2–4 可選用的參考資料。

「 <strong>代理</strong> 」是使用模型和工具來執行
工作的應用程式。「 <strong>主機</strong> 」會執行代理，MCP「 <strong>用戶端</strong> 」會將代理連接至
<strong>伺服器</strong>, 」，而伺服器會提供工具等功能。工具會執行
操作；資源會提供資料；提示則提供可重複使用的訊息範本。
「 <strong>部署</strong> 」是您所用提供者中具名的模型執行個體。
例如，瀏覽器實驗中的 Python 代理就是主機， `mcp.Client` 則是
用戶端，而瀏覽器介接器則是伺服器。
**stdio** 會透過標準輸入和輸出連接本機用戶端與伺服器。
Streamable HTTP 則改用 HTTP 要求； `127.0.0.1` 是目前
電腦的迴路位址，不是公開網路位址。

## 學習路徑

| 實驗 | 您將學到的內容 | 可執行範例 |
| --- | --- | --- |
| [1：探索模型和代理](lab1/README.md) | 比較部署、設計提示，並辨識主機/用戶端/伺服器的界線 | 這項僅使用 UI 的練習不會用到 MCP 伺服器 |
| [2：連接瀏覽器代理](lab2/README.md) | 探索工具、自動化 Chromium，並將工具呼叫轉譯給模型提供者 | [瀏覽器介接器和代理](lab2/code/README.md) |
| [3：建置天氣伺服器](lab3/README.md) | 發布具型別的工具、資源和提示；對 stdio 和 HTTP 進行偵錯 | [天氣範例](lab3/code/weather_mcp/README.md) |
| [4：自動化開發工作流程](lab4/README.md) | 授權 GitHub 複製和編輯器啟動；在不對外部系統寫入的情況下測試 | [Git/編輯器範例](lab4/code/github_mcp_server/README.md) |

原始 [工作坊影片](https://youtu.be/r34Csn3rkeQ) 和螢幕擷取畫面
早於這次遷移。請使用已簽入的程式碼和命令，而不要
重建舊版 Toolkit 範本檔案。

## 版本和先決條件

可重現的基準版本為 CPython **3.13.17**, MCP Python SDK **2.3.0**,
OpenAI Python SDK **3.65.0**, Playwright **1.65.2**, debugpy **1.8.22**,
pytest **9.2.0**, 以及選用的 Inspector **2.18.0** 搭配 Node.js **26.14.0 LTS**.
模型提供者和瀏覽器程式庫的固定版本，是經測試可用的版本，
並非宣稱它們是最新發布的套件。

請先安裝 Python 和 Git。若要進行視覺化練習，請安裝 VS Code、
Python 和 Python Debugger 擴充功能，以及
[Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools).
GitHub Copilot 為選用項目。預設的瀏覽器
和/天氣流程或自動化測試不需要 Azure 資源或認證。

**Microsoft Foundry** 是目前的產品名稱。Toolkit UI 標籤和
提供者是否可用，取決於擴充功能版本和帳戶。模型
部署名稱屬於您的資源；請勿以舊螢幕擷取畫面中的模型名稱取代。選用的代理會使用
Azure OpenAI in Microsoft Foundry Models 的 v1 API
[Azure OpenAI in Microsoft Foundry Models 的 v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
位於 `/openai/v1/`，而非已淘汰的 GitHub Models 端點或過時的預覽 API。

## 安裝並測試完整模組

請在此目錄中執行這些 PowerShell 命令。較短的虛擬環境
路徑可避免 Windows 舊版的最大路徑長度限制，以及 `pywin32` 相依性問題。
請建立新的環境，不要重複使用其他專案的直譯器。

```powershell
python --version
python -m venv "$env:TEMP\mcp10-env"
$python = "$env:TEMP\mcp10-env\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python -m pytest -q tests
& $python .\lab2\code\agent.py
```

預期測試數量大於零，且不會有失敗項目。代理的預設執行會啟動
Chromium、瀏覽套件內附的頁面，並輸出 `resultType: "complete"` 的值
`structuredContent.title` 等於 `MCP browser lesson`。它不會呼叫模型。
在 macOS/和 Linux 上，請使用 `python3`、較短的路徑，例如 `/tmp/mcp10-env`，並使用該
環境的 `bin/python`；Playwright 的 Linux 系統先決條件可能需要
`python -m playwright install --with-deps chromium`.

已提交的鎖定檔會記錄確切的相依性版本和雜湊值。您也可以選擇不使用 pip，改為安裝 uv
作為替代方案 **0.13.10** 並執行：

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

這些是直接執行原始碼的課程，不是已安裝的 Python 發行套件。如果
套件主機無法使用，請使用核准的鏡像站或排除 TLS
問題；請勿停用憑證驗證。請參閱
[Inspector 設定](inspector/README.md) 以了解其選用的原始碼建置方式。

### 變更相依性

請讓 `pyproject.toml`, `uv.lock`、和 `requirements.lock` 保持同步。有意
變更相依性後，請使用文件所述的 uv 版本，從此目錄重新產生
兩個鎖定檔：

```powershell
uv lock
uv export --frozen --extra dev --no-emit-project -o requirements.lock
```

必要時請更新上方的版本基準。Sample 驗證工作流程
會檢查資訊清單是否與 `uv.lock` 一致，以及經雜湊驗證的
需求是否符合凍結匯出內容。接著會在兩個獨立的全新環境中測試文件所述的兩種安裝
方式，包括本機 HTTP 用戶端和/伺服器
測試，以及瀏覽器代理的預設本機頁面流程。這些檢查不會
驗證選用的即時模型存取、Azure 登入或對外部 GitHub 的寫入操作。

## 了解連線方式

在這些範例中，探索功能可讓用戶端得知伺服器的識別資訊、
支援的版本和功能。用戶端會使用
`Client(..., mode="2026-07-28")` 後接
`client.session.send_discover("2026-07-28")`，驗證具型別的回應，
並採用該回應。這會略過由明確版本模式填入的合成探索快取。
此流程會檢查所公告的版本，且絕不會
回退至 `initialize`。SDK 2.3.0 會處理每個要求的版本、用戶端功能、
和識別中繼資料、HTTP `Mcp-Method`/`Mcp-Name` 標頭、伺服器識別資訊、
快取提示，以及 `resultType`。每個 HTTP 要求都是獨立的；這些
範例不使用 `Mcp-Session-Id`、可恢復的 SSE，或隱含的連線狀態。

測試會涵蓋 SDK 的工具、資源和提示路由。測試使用
合成天氣資料、暫存的本機 Git 存放庫、擷取的編輯器
呼叫，以及模擬的提供者回應。測試不會建立 GitHub
存放庫、開啟編輯器、部署至 Azure，或產生模型費用。

## 安全地連線和部署

桌面工具優先使用 stdio。HTTP 僅會繫結至 `127.0.0.1`；其 Host/和 Origin
允許清單已啟用。雲端託管的代理無法連線到您的本機迴路
位址。實驗中的 HTTP 伺服器沒有驗證機制，並非正式環境
服務。請勿透過公開通道公開這些服務，也不要將繫結位址
改成 `0.0.0.0` 來圖方便。

在正式環境中，請實作 TLS、使用受眾限制權杖的 MCP 授權、
每位使用者的工具權限、明確的來源允許清單、配額、逾時，
以及隔離的工作者。請勿將提供者認證轉送給 MCP 伺服器，也不要
接受伺服器/頁面文字作為執行變更操作的依據。部署前請參閱
[MCP 安全性最佳做法](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
。

## 疑難排解

- 如果 `python --version` 不是 3.13.17，請安裝該版本，並在安裝鎖定檔
  之前重新建立環境。
- 如果尚未安裝 Chromium，請使用相同的 `playwright install chromium` 命令
  搭配 `$python` 執行代理時所用的直譯器重新執行。
- 如果連接埠 3001 已在使用中，請先停止另一個伺服器，再啟動
  下一個伺服器，或設定 `PORT` 並更新用戶端 URL。
- 如果 `server/discover` 逾時，請檢查 Python 版本、環境和
  伺服器錯誤。探索完成前，執行尚未成功。
- 使用測試替身的測試，不能證明即時提供者、GitHub 複製或
  桌面主機可正常運作。請分別依照各實驗的選用即時操作步驟進行。

## 後續步驟

請從 [實驗 1](lab1/README.md)開始。完成實驗 4 後，請繼續進行
[模組 11：MCP 伺服器實作實驗](../11-MCPServerHandsOnLabs/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->