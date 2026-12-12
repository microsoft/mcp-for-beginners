# 環境設定

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 及可選的 Inspector **2.18.0**.
該 [解決方案設定](../solution/README.md) 是權威的執行手冊。
實驗需時 45–90 分鐘，不包括下載及雲端資源佈建所需的時間。
請先閱讀 [安全性](../02-Security/README.md) ，並準備好 Python、Git 及一個
編輯器。離線練習可選擇使用資料庫和 Azure。

## 學習目標

- 安裝及設定開發工具。
- 佈建可選供應商練習所需的 Azure 資源。
- 設定 PostgreSQL 及可選的容器。
- 使用 MCP 前先驗證連線。
- 排解設定及相依項目故障。
- 了解檔案結構及開發工作流程。

## 開始離線操作

安裝受支援的 CPython 版本，請前往
[Python 下載頁面](https://www.python.org/downloads/release/python-31317/).
使用 Git 及編輯器。在 PowerShell 中，於儲存庫根目錄執行：

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

確認直譯器顯示 `3.13.17`。離線測試套件會使用僅供測試的
外部相依項目，並搭配實際的 MCP SDK。它不需要資料庫/雲端
憑證。若未設定
`TEST_DATABASE_URL`，預期會明確略過即時 RLS 測試；這不代表 RLS 測試已通過。

在 macOS/Linux 上，使用相同指令，並以 `.venv/bin/python` 取代
Windows 可執行檔路徑，以及你所用 shell 的目錄/環境變數語法。
不要透過停用憑證驗證來修復套件下載問題。

## 設定實際資料庫

使用一個 <strong>專用且可棄置的</strong> 已安裝 pgvector 的 PostgreSQL 資料庫。
不同供應商及安裝方式所提供的 PostgreSQL 和 pgvector 版本各有不同。請使用
資料庫實驗
[建立結構描述、載入種子資料，並](../04-Database/README.md) 建立受限制的登入帳戶。傳輸層安全性
保護應用程式與資料庫服務之間的網絡 (TLS) 流量。
複製

至 `.env.example` 作為你自己的設定參考。Python `.env` 不會自動載入此檔案。請透過 shell 或你所用主機的
環境
機密管理機制/提供值。此檔案會被 Git 忽略，亦不會包含在 `.env` 容器建置上下文中。環境變數是提供給程序的具名值；資料來源名稱
DSN
DSN (是一條識別該) 資料庫及登入帳戶的連接字串。
將

設為受限制執行時登入帳戶的 DSN，並將 `DATABASE_URL` 設定於受信任的程序設定中。不要把密碼
`ALLOWED_STORES=seattle` 放入命令歷程記錄或已追蹤的檔案。在 VS Code 中，使用以提示為本的
設定，位置在
實驗 09 [。](../09-VS-Code/README.md).

## 只在需要時才加入 Microsoft Foundry

銷售/結構描述/健康檢查工具不需要嵌入模型部署。搜尋和
資料匯入則需要。請使用所屬機構核准的佈建流程：

1. 選擇預定使用的 Azure 訂用帳戶、區域、資源群組及預算。
1. 在 Microsoft Foundry 中佈建 Azure OpenAI 資源，並部署一個
   支援範例要求的 1536 維度的嵌入模型。
1. 向執行階段的/資料匯入身分授予所需的最低權限，例如
   `Cognitive Services OpenAI User`，並將範圍限定於該資源。
1. 將 `AZURE_OPENAI_ENDPOINT` 設為資源端點，並將
   `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` 設為 <strong>你的部署名稱</strong>.
1. 使用經核准的 Azure CLI 身分在本機登入，或在經核准的 Azure 環境中使用受控身分。
   資源端點並非 Foundry 專案 URL。不要根據範例猜測模型部署的名稱、可用性、權杖限制或成本。

請參閱
最新的嵌入模型指南
。 [雲端資源佈建及計費呼叫屬於可選練習，並非預設測試指令的一部分。](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).
可選的容器工作流程
使用

## 提供的 Dockerfile

作為本機 stdio 封裝練習。執行前請閱讀 [部署限制](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) 。安裝 Docker、啟用虛擬化或部署雲端基礎設施，並非離線操作所必需。
逐層排解問題 [症狀](../10-Deployment/README.md)
檢查項目
SDK 匯入錯誤

## 確認所選的直譯器，以及該環境中的

| 。 | 缺少環境變數 |
| --- | --- |
| 提供受信任的 | 及 `mcp==2.3.0` ；不要加入寬鬆的預設值。 |
| 資料庫存取失敗 | 分別驗證密碼、TLS、網絡路由、角色成員資格、結構描述及 pgvector 安裝。 `DATABASE_URL` 報告內容為空 `ALLOWED_STORES`確認合成種子資料、日期及獲授權的商店。不要停用 RLS。 |
| 供應商 401 | 檢查獨立的供應商權杖對象，以及身分是否具有資源範圍的角色。 |
| 供應商 404 | 檢查資源端點及實際部署名稱。 |
| 向量維度錯誤/403 | 確保結構描述、資料匯入、查詢向量及部署設定一致。變更模型後，請重新匯入資料。 |
| 主機使用舊版協定 | 更新主機或使用官方用戶端；不要將此範例改回握手方式。 |
| 練習 | 在全新的虛擬環境中執行離線流程。記錄直譯器、 |
| SDK 版本、指令執行結果及明確略過的項目。然後決定是否要 | 佈建外部服務；請將這些結果與離線證據分開記錄。 |

## 檢查結果：pytest 應在沒有失敗的情況下完成。若沒有

，即時資料庫測試會被略過；這項略過並不能證明
PostgreSQL 隔離功能正常。
所學內容

實用的設定應從可重現的本機檢查開始，而不是從雲端部署開始。
`TEST_DATABASE_URL`上一頁：安全性
下一頁：資料庫設計

## 環境設定

本課程以
[MCP 規格 2026-07-28](../02-Security/README.md) |
[使用 CPython](../04-Database/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->