# 環境設定

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 以及選用的 Inspector **2.18.0**.
此 [解決方案設定](../solution/README.md) 是具權威性的操作手冊。
實驗約需 45–90 分鐘，不含下載和雲端資源佈建時間。
先閱讀 [安全性](../02-Security/README.md) ，並準備好 Python、Git 和
編輯器。離線練習不需要資料庫和 Azure，兩者皆為選用。

## 學習目標

- 安裝並設定開發工具。
- 佈建選用提供者練習所需的 Azure 資源。
- 設定 PostgreSQL 和選用的容器。
- 使用 MCP 前先驗證連線。
- 疑難排解設定和相依性失敗。
- 了解檔案結構和開發工作流程。

## 從離線模式開始

從以下位置安裝支援的 CPython 版本：
[Python 下載頁面](https://www.python.org/downloads/release/python-31317/).
使用 Git 和編輯器。在 PowerShell 中，從存放庫根目錄執行：

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

確認直譯器顯示 `3.13.17`。離線測試套件會使用僅供測試的
外部相依套件搭配實際的 MCP SDK。不需要資料庫/或雲端
憑證。如果沒有
`TEST_DATABASE_URL`，明確略過即時 RLS 測試是預期情況；這不代表 RLS 通過測試。

在 macOS/Linux 上，使用相同的命令，並以 `.venv/bin/python` 取代
Windows 可執行檔路徑，並使用您 shell 的目錄/環境語法。
請勿停用憑證驗證來修復套件下載問題。

## 設定實際的資料庫

請使用 <strong>專用且可丟棄的</strong> PostgreSQL 資料庫，並安裝 pgvector。
不同提供者和安裝方式可用的 PostgreSQL 與 pgvector 版本各不相同。請使用
資料庫實驗
[來建立結構描述、植入資料，並](../04-Database/README.md) 建立受限制的登入帳戶。傳輸層安全性
（ (TLS) ）可保護應用程式與資料庫服務之間的網路
流量。

複製 `.env.example` 到 `.env` 作為您自己的設定參考。Python
不會自動載入此檔案。請透過 shell 或主機的
環境變數/祕密管理機制提供值。 `.env` 會被 Git 忽略，並排除於
容器建置內容之外。環境變數是提供給處理程序的具名值；資料來源名稱
（ (DSN) ）是識別
資料庫和登入帳戶的連線字串。

將 `DATABASE_URL` 設為受限制執行階段登入帳戶的 DSN，並將
`ALLOWED_STORES=seattle` 設在受信任的處理程序設定中。請勿將密碼
放在命令歷程記錄或已追蹤的檔案中。在 VS Code 中，使用提示式
設定，位置在 [實驗 09](../09-VS-Code/README.md).

## 僅在需要時加入 Microsoft Foundry

銷售/結構描述/的健康狀態工具不需要嵌入部署。搜尋和資料擷取則需要。請使用組織核准的佈建流程：
執行以下步驟：

1. 選擇預定使用的 Azure 訂用帳戶、區域、資源群組和預算。
1. 在 Microsoft Foundry 中佈建 Azure OpenAI 資源，並部署
   支援範例所要求的 1536 維度的嵌入模型。
1. 授予執行階段/資料擷取身分識別所需的最低權限，例如
   `Cognitive Services OpenAI User`，並將範圍限於該資源。
1. 將 `AZURE_OPENAI_ENDPOINT` 設為資源端點，並將
   `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` 設為 <strong>您的部署名稱</strong>.
1. 使用核准的 Azure CLI 身分識別在本機登入，或在核准的 Azure 環境中使用受控
   身分識別。

資源端點不是 Foundry 專案 URL。請勿根據範例臆測模型
部署的名稱、可用性、權杖限制或費用。
請參閱 [最新的嵌入指南](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).
雲端資源佈建和計費呼叫是選用練習，不屬於
預設測試命令的一部分。

## 選用的容器工作流程

使用 [提供的 Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) 作為本機 stdio 封裝練習。執行前請閱讀
部署限制 [。離線流程不需要安裝 Docker、啟用虛擬化或部署](../10-Deployment/README.md)
雲端基礎架構。
不需要這些操作。

## 逐層進行疑難排解

| 症狀 | 檢查項目 |
| --- | --- |
| SDK 匯入錯誤 | 確認所選的直譯器，以及該環境中的 `mcp==2.3.0` 設定。 |
| 缺少環境變數 | 提供受信任的 `DATABASE_URL` 和 `ALLOWED_STORES`；請勿加入過於寬鬆的預設值。 |
| 資料庫存取失敗 | 分別驗證密碼、TLS、網路路由、角色成員資格、結構描述和 pgvector 安裝狀況。 |
| 報告內容為空 | 驗證合成種子資料、日期和授權的商店。請勿停用 RLS。 |
| 提供者回應 401/403 | 檢查個別的提供者權杖對象，以及身分識別在資源範圍內的角色。 |
| 提供者回應 404 | 檢查資源端點和實際的部署名稱。 |
| 向量維度錯誤 | 確保結構描述、資料擷取、查詢向量和部署設定一致。變更模型後請重新擷取資料。 |
| 主機使用舊版通訊協定 | 更新主機或使用官方用戶端；請勿將此範例改回握手方式。 |

## 練習

在全新的虛擬環境中執行離線流程。記錄直譯器、
SDK 版本、命令結果和明確略過的項目。接著決定是否要
佈建外部服務；請將這些結果與離線證據分開記錄。

檢查結果：pytest 應在沒有失敗的情況下完成。若沒有
`TEST_DATABASE_URL`，即時資料庫測試會略過；略過不代表
PostgreSQL 隔離功能正常運作。

## 你學到的內容

實用的設定應從可重現的本機檢查開始，而不是從部署雲端開始。
[上一頁：安全性](../02-Security/README.md) |
[下一頁：資料庫設計](../04-Database/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->