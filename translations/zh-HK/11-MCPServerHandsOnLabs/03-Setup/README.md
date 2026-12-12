# 環境設定

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 及選用的 Inspector **2.18.0**.
這份 [解決方案設定](../solution/README.md) 是權威的操作手冊。
實驗需時 45–90 分鐘，不包括下載及雲端佈建。
請先閱讀 [安全性](../02-Security/README.md) ，並準備好 Python、Git 及一個
編輯器。離線練習可選擇使用資料庫和 Azure。

## 學習目標

- 安裝並設定開發工具。
- 為選用的 provider 練習佈建所需的 Azure 資源。
- 設定 PostgreSQL 及選用的容器。
- 使用 MCP 前先驗證連線。
- 排解設定及相依項目故障。
- 了解檔案結構及開發工作流程。

## 離線開始

從
[Python 下載頁面](https://www.python.org/downloads/release/python-31317/).
安裝受支援的 CPython 版本。使用 Git 及編輯器。在 PowerShell 中，從儲存庫根目錄執行：

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

確認直譯器顯示 `3.13.17`。離線測試套件會使用僅供測試的
外部相依項目，並使用實際的 MCP SDK。它不需要資料庫/雲端
憑證。若沒有
`TEST_DATABASE_URL`，明確略過即時 RLS 測試是預期之內；這不代表 RLS 測試通過。

在 macOS 或/Linux 上，使用相同指令，並以 `.venv/bin/python` 取代
Windows 執行檔路徑，以及你 shell 的目錄/環境語法。
不要停用憑證驗證來修復套件下載問題。

## 設定實際資料庫

使用一個 **專用、可棄用的** PostgreSQL 資料庫，並安裝 pgvector。
PostgreSQL 和 pgvector 的版本供應情況因 provider 及
安裝方式而異。使用
[資料庫實驗](../04-Database/README.md) 來建立結構描述、植入資料，並
建立受限登入帳戶。傳輸層安全性 (TLS) 可保護應用程式與資料庫服務之間的網絡
流量。

複製 `.env.example` 至 `.env` 作為你自己的設定參考。Python
不會自動載入此檔案。請透過 shell 或主機的
環境變數/密鑰機制提供值。 `.env` 會被 Git 忽略，亦會從
容器建置內容中排除。環境變數是提供給程序的具名值；資料來源名稱
則是 (DSN) ，即用來識別
資料庫和登入帳戶的連線字串。

將 `DATABASE_URL` 設定為受限執行階段登入帳戶的 DSN，並將
`ALLOWED_STORES=seattle` 設定在受信任的程序設定中。不要把密碼
放在命令歷史記錄或已追蹤的檔案中。在 VS Code 中，請使用提示式
設定 [第 09 個實驗](../09-VS-Code/README.md).

## 只在需要時加入 Microsoft Foundry

銷售/結構描述/健康狀態工具不需要嵌入模型部署。搜尋和
資料匯入則需要。請使用組織批准的佈建流程：

1. 選擇預定使用的 Azure 訂用帳戶、區域、資源群組及預算。
1. 在 Microsoft Foundry 中佈建 Azure OpenAI 資源，並部署一個
   支援範例所要求的 1536 維度的嵌入模型。
1. 授予執行階段/資料匯入身分識別所需的最低權限，例如
   `Cognitive Services OpenAI User`，並將範圍限定在該資源。
1. 將 `AZURE_OPENAI_ENDPOINT` 設定為資源端點，並將
   `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` 設定為 <strong>你的部署名稱</strong>.
1. 使用已批准的 Azure CLI 身分識別在本機登入，或在已批准的 Azure 環境中使用受管理
   身分識別。

資源端點並非 Foundry 專案 URL。不要根據範例猜測模型
部署名稱、供應情況、令牌限制或費用。
請參閱 [最新的嵌入模型指南](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).
雲端佈建和收費呼叫是選用練習，並非
預設測試指令的一部分。

## 選用的容器工作流程

使用 [提供的 Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) 作為本機 stdio
封裝練習。執行前請閱讀 [部署限制](../10-Deployment/README.md)
。離線流程不需要安裝 Docker、啟用虛擬化或部署
雲端基礎架構。

## 逐層排解問題

| 症狀 | 檢查項目 |
| --- | --- |
| SDK 匯入錯誤 | 確認所選的直譯器，以及該環境中的 `mcp==2.3.0` 。 |
| 缺少環境變數 | 提供受信任的 `DATABASE_URL` 及 `ALLOWED_STORES`；不要加入過於寬鬆的預設值。 |
| 資料庫存取失敗 | 分別驗證密碼、TLS、網絡路由、角色成員資格、結構描述及 pgvector 安裝情況。 |
| 報告內容為空 | 確認合成種子資料、日期及已授權的商店。不要停用 RLS。 |
| Provider 401/403 | 檢查獨立的 provider 令牌對象，以及身分識別是否具有資源範圍的角色。 |
| Provider 404 | 檢查資源端點及實際部署名稱。 |
| 向量維度錯誤 | 確保結構描述、資料匯入、查詢向量及部署設定一致。更改模型後請重新匯入資料。 |
| 主機使用舊版協定 | 更新主機或使用官方用戶端；不要將此範例改回握手方式。 |

## 練習

在全新的虛擬環境中執行離線流程。記錄直譯器、
SDK 版本、指令結果及明確略過的項目。然後決定是否要
佈建外部服務；請將這些結果與離線證據分開記錄。

檢查結果：pytest 應在沒有失敗的情況下完成。若沒有
`TEST_DATABASE_URL`，即時資料庫測試會被略過；略過並不代表
PostgreSQL 隔離功能正常運作。

## 你學到的內容

實用的設定應從可重現的本機檢查開始，而非雲端部署。
[上一頁：安全性](../02-Security/README.md) |
[下一頁：資料庫設計](../04-Database/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->