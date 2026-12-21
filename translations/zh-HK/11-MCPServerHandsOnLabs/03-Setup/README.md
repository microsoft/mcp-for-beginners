# 環境設定

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 及可選的 Inspector **2.18.0**.
這份 [解決方案設定](../solution/README.md) 是權威的執行手冊。
實驗所需時間為 45–90 分鐘，不包括下載及雲端資源佈建。
先閱讀 [安全性](../02-Security/README.md) 內容，並備妥 Python、Git 及一個
編輯器。離線練習可選擇使用資料庫及 Azure。

## 學習目標

- 安裝及設定開發工具。
- 佈建可選供應者練習所需的 Azure 資源。
- 設定 PostgreSQL 及可選的容器。
- 使用 MCP 前先驗證連線。
- 排解設定及相依性故障。
- 了解檔案結構及開發工作流程。

## 離線開始

安裝受支援的 CPython 版本，請前往
[Python 下載](https://www.python.org/downloads/release/python-31317/).
使用 Git 及編輯器。在 PowerShell 中，於儲存庫根目錄執行：

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

確認直譯器顯示 `3.13.17`。離線測試套件會使用僅供測試的
資料庫/雲端
憑證。若沒有
`TEST_DATABASE_URL`，預期會略過明確標示為略過的即時 RLS 測試；這不代表 RLS 通過測試。

在 macOS/及 Linux 上，使用相同指令，並以 `.venv/bin/python` 取代
Windows 可執行檔路徑，並使用你所用 shell 的目錄/環境語法。
修復套件下載問題時，請勿停用憑證驗證。

## 設定正式資料庫

使用一個 <strong>專用且可隨時棄用的</strong> 已安裝 pgvector 的 PostgreSQL 資料庫。
PostgreSQL 及 pgvector 的版本供應情況會因供應者及
安裝方式而異。使用
[資料庫實驗](../04-Database/README.md) 建立結構描述、填入初始資料，並
建立權限受限的登入帳戶。傳輸層安全性 (TLS) 可保護應用程式與資料庫服務之間的網絡
流量。

複製 `.env.example` 至 `.env` 作為你自己的設定參考。Python
不會自動載入此檔案。請透過 shell 或主機的
環境變數/秘密管理機制提供值。 `.env` 會被 Git 忽略，亦不會納入
容器建置內容。環境變數是提供給程序的具名值；資料來源名稱
是一個 (DSN) 連線字串，用來識別
資料庫及登入帳戶。

將 `DATABASE_URL` 設為權限受限的執行階段登入帳戶的 DSN，並在
`ALLOWED_STORES=seattle` 受信任的程序設定中設定。請勿將密碼
放入命令記錄或受版本控制的檔案。在 VS Code 中，使用
中的提示式設定 [實驗 09](../09-VS-Code/README.md).

## 只在有需要時加入 Microsoft Foundry

銷售/結構描述/健康狀況工具不需要嵌入模型部署，但搜尋及
資料擷取則需要。請使用機構核准的佈建流程：

1. 選擇預定使用的 Azure 訂用帳戶、區域、資源組及預算。
1. 在 Microsoft Foundry 中佈建 Azure OpenAI 資源，並部署一個
   支援範例所要求的 1536 維度的嵌入模型。
1. 授予執行階段/資料擷取身分所需的最低權限，例如
   `Cognitive Services OpenAI User`，並將範圍限定在該資源。
1. 將 `AZURE_OPENAI_ENDPOINT` 設為資源端點，並將
   `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` 設為 <strong>你的部署名稱</strong>.
1. 使用核准的 Azure CLI 身分在本機登入，或在核准的 Azure 環境中使用受控
   身分。

資源端點並非 Foundry 專案 URL。請勿根據範例猜測模型
部署的名稱、供應情況、權杖限制或費用。
請參閱 [最新的嵌入模型指南](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).
雲端資源佈建及計費呼叫均屬可選練習，並非
預設測試指令的一部分。

## 可選的容器工作流程

使用 [提供的 Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) 作為本機 stdio
封裝練習。執行前請先閱讀 [部署限制](../10-Deployment/README.md)
。離線流程無須安裝 Docker、啟用虛擬化或部署
雲端基礎設施。

## 逐層排解問題

| 徵狀 | 檢查項目 |
| --- | --- |
| SDK 匯入錯誤 | 確認已選取正確的直譯器，以及該環境中的 `mcp==2.3.0` 設定。 |
| 缺少環境變數 | 提供受信任的 `DATABASE_URL` 及 `ALLOWED_STORES`；請勿加入寬鬆的預設值。 |
| 無法存取資料庫 | 分別確認密碼、TLS、網絡路由、角色成員資格、結構描述及 pgvector 安裝。 |
| 報告內容為空 | 確認合成初始資料、日期及獲授權的商店。請勿停用 RLS。 |
| 供應者回應 401/403 | 檢查供應者專用的權杖對象，以及身分是否具有範圍限定於資源的角色。 |
| 供應者回應 404 | 檢查資源端點及實際部署名稱。 |
| 向量維度錯誤 | 確保結構描述、資料擷取、查詢向量及部署設定的維度一致。更換模型後請重新擷取資料。 |
| 主機使用舊版協定 | 更新主機或使用官方用戶端；請勿將此範例改回使用交握程序。 |

## 練習

在全新的虛擬環境中執行離線流程。記錄直譯器、
SDK 版本、指令執行結果及明確略過的項目。然後決定是否要
佈建外部服務；請將相關結果與離線測試證據分開記錄。

檢查結果：pytest 應在沒有失敗項目的情況下完成。若沒有
`TEST_DATABASE_URL`，即時資料庫測試會被略過；這項略過並不能證明
PostgreSQL 隔離功能正常運作。

## 你學到的內容

實用的設定流程應從可重現的本機檢查開始，而非部署雲端服務。
[上一頁：安全性](../02-Security/README.md) |
[下一頁：資料庫設計](../04-Database/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->