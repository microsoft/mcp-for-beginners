# 使用 Microsoft Foundry Toolkit 建立 MCP 工作流程

前一課： [模組 07：早期採用的經驗](../07-LessonsfromEarlyAdoption/README.md).
將 MCP 概念應用於瀏覽器代理程式、天氣伺服器，以及
已授權的 Git/編輯器工作流程。
本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這是 <strong>中階程度的</strong> 初學者學習路徑延伸課程。請先完成
先前有關 MCP 用戶端、伺服器和工具的課程。每個實驗室約需
**45–90 分鐘**, 不含軟體安裝、下載及任何雲端
佈建。各實驗室依序建立；Inspector 頁面是
Labs 2–4 使用的選用參考資料。

「 <strong>代理程式</strong> 」是使用模型和工具來執行
任務的應用程式。 <strong>主機</strong> 會執行代理程式，MCP <strong>用戶端</strong> 會將代理程式連線至
**伺服器，**, 而伺服器會公開工具等功能。工具會執行
操作；資源會提供資料；提示則會提供可重複使用的訊息
範本。 <strong>部署</strong> 是服務提供者為模型指定的具名執行個體。
例如，瀏覽器實驗室中的 Python 代理程式是主機， `mcp.Client` 則是
用戶端，而瀏覽器介面卡是伺服器。
**stdio** 會透過標準輸入和輸出連線本機用戶端與伺服器。
Streamable HTTP 則改用 HTTP 要求； `127.0.0.1` 是目前
電腦的迴送位址，而非公用網路位址。

## 學習路徑

| 實驗室 | 學習內容 | 可執行範例 |
| --- | --- | --- |
| [1：探索模型與代理程式](lab1/README.md) | 比較部署、設計提示，並辨識主機/用戶端/伺服器之間的界線 | 此僅限 UI 的練習不會使用 MCP 伺服器 |
| [2：連線瀏覽器代理程式](lab2/README.md) | 探索工具、自動化 Chromium，並將工具呼叫轉換為模型提供者要求 | [瀏覽器介面卡與代理程式](lab2/code/README.md) |
| [3：建立天氣伺服器](lab3/README.md) | 發布具型別的工具、資源和提示；對 stdio 與 HTTP 進行偵錯 | [天氣範例](lab3/code/weather_mcp/README.md) |
| [4：自動化開發工作流程](lab4/README.md) | 授權 GitHub 複製和編輯器啟動；在不進行外部寫入的情況下測試 | [Git/編輯器範例](lab4/code/github_mcp_server/README.md) |

原始 [工作坊影片](https://youtu.be/r34Csn3rkeQ) 和螢幕擷取畫面
早於這次遷移。請以已簽入的程式碼和命令為準，而不要
重建舊版 Toolkit 範本檔案。

## 版本與先決條件

可重現的基準版本為 CPython **3.13.17**, MCP Python SDK **2.3.0**,
OpenAI Python SDK **3.65.0**, Playwright **1.65.2**, debugpy **1.8.22**,
pytest **9.2.0**, 以及選用的 Inspector **2.18.0** 搭配 Node.js **26.14.0 LTS**.
模型提供者和瀏覽器程式庫的固定版本，是經測試可用的版本，
並不表示它們是最新發布的套件。

請先安裝 Python 和 Git。若要進行視覺化練習，請安裝 VS Code、
Python 和 Python Debugger 擴充功能，以及
[Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools).
GitHub Copilot 為選用項目。預設的瀏覽器和
天氣流程/或自動化測試都不需要 Azure 資源或認證。

**Microsoft Foundry** 是目前的產品名稱。Toolkit UI 標籤和
提供者的可用性取決於擴充功能版本和帳戶。模型
部署名稱屬於您的資源；請勿以舊螢幕擷取畫面中的模型名稱代替。
選用的代理程式會使用
[Microsoft Foundry Models 中的 Azure OpenAI v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
透過 `/openai/v1/`，而非已淘汰的 GitHub Models 端點或過時的預覽 API。

## 安裝並測試完整模組

請在此目錄中執行這些 PowerShell 命令。較短的虛擬環境
路徑可避免 Windows 舊版的最大路徑長度限制，適用於 `pywin32` 相依性。
請使用新的環境，而不要重用其他專案的直譯器。

```powershell
python --version
python -m venv "$env:TEMP\mcp10-env"
$python = "$env:TEMP\mcp10-env\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python -m pytest -q tests
& $python .\lab2\code\agent.py
```

預期測試數量大於零，且沒有失敗。代理程式預設執行時會啟動
Chromium、瀏覽內附頁面，並輸出 `resultType: "complete"` 其值為
`structuredContent.title` 等於 `MCP browser lesson`。它不會呼叫模型。
在 macOS/Linux 上，請使用 `python3`、例如 `/tmp/mcp10-env`這樣的短路徑，以及該
環境的 `bin/python`；Playwright 在 Linux 上可能需要安裝系統先決條件
`python -m playwright install --with-deps chromium`.

已提交的鎖定檔會記錄確切的相依性版本和雜湊值。您也可以選擇
使用 pip 以外的方式安裝 uv **0.13.10** 並執行：

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

這些是直接執行原始碼的課程，不是已安裝的 Python 發行套件。如果
套件主機無法使用，請使用核准的鏡像站，或解決 TLS
問題；請勿停用憑證驗證。請參閱
[Inspector 設定](inspector/README.md) 了解選用的原始碼建置方式。

### 變更相依性

請保持 `pyproject.toml`, `uv.lock`、以及 `requirements.lock` 同步。若要
有意變更相依性，請使用文件所述的 uv 版本，從此目錄重新產生
兩個鎖定檔：

```powershell
uv lock
uv export --frozen --extra dev --no-emit-project -o requirements.lock
```

必要時請更新上方的版本基準。Sample 驗證工作流程
會檢查資訊清單是否與 `uv.lock` 一致，並確認經雜湊驗證的
requirements 是否符合凍結匯出檔。接著會在個別的全新環境中測試文件所述的兩種安裝
方式，包括本機 HTTP 用戶端/伺服器
測試，以及瀏覽器代理程式預設的本機頁面流程。這些檢查不會
驗證選用的即時模型存取、Azure 登入或對外部 GitHub 的寫入。

## 了解連線

在這些範例中，探索功能可讓用戶端了解伺服器的識別資訊、
支援的版本和功能。用戶端會使用
`Client(..., mode="2026-07-28")` 接著使用
`client.session.send_discover("2026-07-28")`，驗證具型別的回應，
並採用該回應。這會略過由明確版本模式填入的合成探索快取。
此流程會檢查伺服器公布的版本，且絕不會
回退至 `initialize`。SDK 2.3.0 會處理每個要求的版本、用戶端功能
和識別中繼資料、HTTP `Mcp-Method`/`Mcp-Name` 標頭、伺服器識別資訊、
快取提示，以及 `resultType`。每個 HTTP 要求都是獨立的；這些
範例不會使用 `Mcp-Session-Id`、可恢復的 SSE 或隱含的連線狀態。

測試會涵蓋 SDK 中工具、資源和提示的路由。測試使用
合成天氣資料、暫存的本機 Git 存放庫、擷取的編輯器
呼叫，以及模擬的提供者回應。測試不會建立 GitHub
存放庫、開啟編輯器、部署至 Azure，或產生模型費用。

## 安全地連線與部署

桌面工具建議使用 stdio。HTTP 僅會繫結至 `127.0.0.1`；其 Host/Origin
允許清單已啟用。雲端代管的代理程式無法連線至您的本機迴送
位址。實驗室的 HTTP 伺服器沒有驗證機制，也不是正式環境
服務。請勿透過公開通道公開這些伺服器，也不要為了省事而將繫結位址
改為 `0.0.0.0` 。

正式環境中，請實作 TLS、採用具受眾限制權杖的 MCP 授權、
每位使用者的工具權限、明確的來源允許清單、配額、逾時，
以及隔離的工作程序。請勿將提供者認證轉送給 MCP 伺服器，也不要
將伺服器/頁面文字視為可執行變更操作的依據。部署前請參閱
[MCP 安全性最佳做法](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
。

## 疑難排解

- 如果 `python --version` 不是 3.13.17，請安裝該版本，並在安裝鎖定檔之前重新建立
  環境。
- 如果尚未安裝 Chromium，請使用執行代理程式時所用的相同 `playwright install chromium` 命令
  和 `$python` 直譯器重新執行該命令。
- 如果連接埠 3001 已在使用中，請先停止其他伺服器，再啟動
  下一個伺服器，或設定 `PORT` 並更新用戶端 URL。
- 如果 `server/discover` 逾時，請檢查 Python 版本、環境和
  伺服器錯誤。探索完成前，執行都不算成功。
- 使用測試替身的測試，無法證明即時提供者、GitHub 複製或
  桌面主機可正常運作。請分別依照各實驗室的選用即時操作步驟進行。

## 後續步驟

從 [實驗室 1](lab1/README.md)開始。完成實驗室 4 後，請接著進行
[模組 11：MCP 伺服器實作實驗室](../11-MCPServerHandsOnLabs/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->