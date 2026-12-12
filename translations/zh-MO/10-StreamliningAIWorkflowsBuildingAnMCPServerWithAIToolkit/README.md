# 使用 Microsoft Foundry Toolkit 建立 MCP 工作流程

上一課程： [模組 07：早期採用的經驗](../07-LessonsfromEarlyAdoption/README.md).
將其 MCP 概念應用於瀏覽器代理程式、天氣伺服器，以及
已授權的 Git/編輯器工作流程。
本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

本課程是 <strong>中級</strong> 進階課程。請先完成
有關 MCP 用戶端、伺服器和工具的前置課程。每個實驗需時
**45–90 分鐘**, 不包括軟件設定、下載及任何雲端
資源佈建。各實驗會逐步建基於之前的內容；Inspector 頁面是
實驗 2–4 使用的選讀參考資料。

代理程式 <strong>代理程式</strong> 是使用模型和工具執行
任務的應用程式。 <strong>主機</strong> 會執行代理程式；MCP <strong>用戶端</strong> 會將其連接至
<strong>伺服器</strong>, 而伺服器會提供工具等功能。工具會執行
操作；資源會提供資料；提示詞則會提供可重複使用的訊息
範本。 <strong>部署</strong> 是服務提供者所命名的模型執行個體。
例如，瀏覽器實驗中的 Python 代理程式是主機， `mcp.Client` 則是
用戶端，而瀏覽器介接器是伺服器。
**stdio** 會透過標準輸入和輸出連接本機用戶端與伺服器。
Streamable HTTP 則改用 HTTP 要求； `127.0.0.1` 是目前
電腦的迴送位址，而非公開網絡位址。

## 學習路徑

| 實驗 | 學習內容 | 可執行範例 |
| --- | --- | --- |
| [1：探索模型和代理程式](lab1/README.md) | 比較部署、設計提示詞，以及識別主機/用戶端/伺服器的界線 | 此純介面操作練習不會使用 MCP 伺服器 |
| [2：連接瀏覽器代理程式](lab2/README.md) | 探索工具、自動操作 Chromium，並將工具呼叫轉換為模型服務提供者所需的格式 | [瀏覽器介接器和代理程式](lab2/code/README.md) |
| [3：建立天氣伺服器](lab3/README.md) | 發佈具型別的工具、資源和提示詞；除錯 stdio 和 HTTP | [天氣範例](lab3/code/weather_mcp/README.md) |
| [4：自動化開發工作流程](lab4/README.md) | 授權 GitHub 複製及啟動編輯器；在不向外部寫入資料的情況下進行測試 | [Git/編輯器範例](lab4/code/github_mcp_server/README.md) |

原有的 [工作坊影片](https://youtu.be/r34Csn3rkeQ) 和螢幕截圖
早於本次遷移。請使用已簽入的程式碼和命令，而不要
嘗試還原舊版 Toolkit 範本檔案。

## 版本和先決條件

可重現的基準版本為 CPython **3.13.17**, MCP Python SDK **2.3.0**,
OpenAI Python SDK **3.65.0**, Playwright **1.65.2**, debugpy **1.8.22**,
pytest **9.2.0**, 以及選用的 Inspector **2.18.0** 搭配 Node.js **26.14.0 LTS**.
模型服務提供者和瀏覽器程式庫所釘選的版本，都是經測試可用的版本，
並非聲稱它們是最新發佈的套件。

請先安裝 Python 和 Git。進行視覺化練習時，請安裝 VS Code、
Python 和 Python Debugger 擴充功能，以及
[Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools).
GitHub Copilot 為選用項目。預設的瀏覽器及
天氣流程/和自動化測試均不需要 Azure 資源或認證。

**Microsoft Foundry** 是目前的產品名稱。Toolkit 介面標籤和
服務提供者的可用性視擴充功能版本及帳戶而定。模型
部署名稱屬於你的資源；不要以舊螢幕截圖中的模型名稱取代它。選用的代理程式會使用
Microsoft Foundry Models 中 Azure OpenAI 的
[v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
，位於 `/openai/v1/`，而非已淘汰的 GitHub Models 端點或過時的預覽 API。

## 安裝並測試完整模組

請在此目錄中執行以下 PowerShell 命令。較短的虛擬環境
路徑可避開 Windows 的舊式最大路徑長度限制，影響 `pywin32` 相依性。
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

預期會有非零的測試數目，而且不會有失敗項目。代理程式預設會啟動
Chromium、瀏覽隨附頁面，並輸出 `resultType: "complete"` 並使用
`structuredContent.title` 等於 `MCP browser lesson`。它不會呼叫模型。
在 macOS/和 Linux 上，請使用 `python3`，例如較短的路徑 `/tmp/mcp10-env`，並使用該
環境的 `bin/python`；Playwright 在 Linux 上可能需要系統先決條件
`python -m playwright install --with-deps chromium`.

已提交的鎖定檔會記錄確切的相依性版本和雜湊值。你亦可選擇使用 pip 以外的方式，
安裝 uv **0.13.10** 並執行：

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

這些是直接執行原始碼的課程，並非已安裝的 Python 發佈套件。如果
套件主機無法使用，請使用獲批准的鏡像站，或解決 TLS
問題；不要停用憑證驗證。請參閱
[Inspector 設定](inspector/README.md) 了解選用的原始碼建置方式。

### 變更相依性

請保持 `pyproject.toml`, `uv.lock`、和 `requirements.lock` 同步。若要
有意變更相依性，請使用文件所述版本的 uv，從此目錄重新產生
兩個鎖定檔：

```powershell
uv lock
uv export --frozen --extra dev --no-emit-project -o requirements.lock
```

有需要時請更新上述版本基準。範例驗證工作流程會
檢查資訊清單是否與 `uv.lock` 一致，以及經雜湊檢查的
requirements 是否符合已凍結的匯出檔。接着，它會在不同的全新環境中測試兩種文件所述的安裝
路徑，包括本機 HTTP 用戶端/伺服器
測試，以及瀏覽器代理程式預設的本機頁面流程。這些檢查不會
驗證選用的即時模型存取、Azure 登入或對外部 GitHub 的寫入操作。

## 了解連線方式

在這些範例中，用戶端可透過探索功能了解伺服器的身分、
支援的版本和功能。用戶端會使用
`Client(..., mode="2026-07-28")` 接着使用
`client.session.send_discover("2026-07-28")`，驗證具型別的回應，
並採用該回應。這會略過由明確版本模式填入的模擬探索快取，
檢查所公告的版本，而且絕不會回退至
。SDK 2.3.0 會處理每項要求的版本、用戶端功能、 `initialize`身分中繼資料、HTTP
標頭、伺服器身分、 `Mcp-Method`/`Mcp-Name` 快取提示，以及
。每項 HTTP 要求都是獨立的；這些 `resultType`範例不會使用
、可恢復的 SSE，或隱含的連線狀態。 `Mcp-Session-Id`測試會涵蓋 SDK 中工具、資源和提示詞的路由。測試使用

模擬天氣、臨時本機 Git 儲存庫、擷取到的編輯器
呼叫，以及模擬的服務提供者回應。它們不會建立 GitHub
儲存庫、開啟編輯器、部署至 Azure，或產生模型費用。
安全地連接和部署

## 桌面工具宜優先使用 stdio。HTTP 只會繫結至

；其 Host `127.0.0.1`和 Origin/允許清單已啟用。託管於雲端的代理程式無法連接你的本機迴送
位址。實驗中的 HTTP 伺服器沒有驗證機制，亦非正式環境
服務。請勿透過公開通道將它們公開，或更改繫結位址
作為捷徑
。 `0.0.0.0` 正式環境應實作 TLS、使用受眾限制權杖的 MCP 授權、

每位使用者的工具權限、明確的來源允許清單、配額、逾時設定，
以及隔離的工作者。請勿將服務提供者認證轉發給 MCP 伺服器，亦不要
將伺服器
頁面文字視為執行變更操作的授權。部署前請參閱/MCP 安全最佳做法
[。](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
疑難排解

## 如果

- 不是 3.13.17，請安裝該版本，並在安裝鎖定檔之前重新建立 `python --version` 環境。
  如果尚未安裝 Chromium，請使用相同的
- 命令 `playwright install chromium` 重新執行
  ，並使用執行代理程式時所用的同一個 `$python` 直譯器。
- 如果連接埠 3001 已在使用中，請先停止其他伺服器，再啟動
  下一個伺服器；或設定 `PORT` 並更新用戶端 URL。
- 如果 `server/discover` 逾時，請檢查 Python 版本、環境和
  伺服器錯誤。探索程序完成之前，執行尚未成功。
- 使用測試裝置的測試，並不能證明即時服務提供者、GitHub 複製操作
  或桌面主機可正常運作。請另外按照各實驗的選用即時操作步驟進行。

## 後續步驟

請從 [實驗 1](lab1/README.md)開始。完成實驗 4 後，請繼續
[模組 11：MCP 伺服器實作實驗](../11-MCPServerHandsOnLabs/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->