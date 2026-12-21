# 環境設定

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 以及選用的 Inspector **2.18.0**.
請將 [解決方案設定](../solution/README.md) 作為正式的操作手冊。
實驗室課程預留 45–90 分鐘，不含下載與雲端資源佈建時間。
請先閱讀 [安全性](../02-Security/README.md) ，並備妥 Python、Git 和
文字編輯器。離線練習不一定需要資料庫和 Azure。

## 學習目標

- 安裝並設定開發工具。
- 佈建選用提供者練習所需的 Azure 資源。
- 設定 PostgreSQL 和選用的容器。
- 使用 MCP 前先驗證連線能力。
- 疑難排解設定與相依性問題。
- 了解檔案結構與開發工作流程。

## 從離線模式開始

安裝受支援的 CPython 版本，請前往
[Python 下載](https://www.python.org/downloads/release/python-31317/).
使用 Git 和文字編輯器。在 PowerShell 中，從儲存庫根目錄執行：

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

確認直譯器回報 `3.13.17`。離線測試套件會使用僅供測試的
外部相依套件搭配實際的 MCP SDK。它不需要資料庫/或雲端
認證。若未設定
`TEST_DATABASE_URL`，明確略過即時 RLS 測試是預期行為；這不代表 RLS 通過測試。

在 macOS/和 Linux 上，使用相同的命令，並以 `.venv/bin/python` 取代
Windows 可執行檔路徑，並使用 Shell 的目錄/環境語法。
請勿停用憑證驗證來修復套件下載問題。

## 設定實際的資料庫

使用已安裝 pgvector 的 **專用、可拋棄式** PostgreSQL 資料庫。
不同提供者和安裝方式所支援的 PostgreSQL 與 pgvector 版本可能不同。請使用
資料庫實驗室
[來建立結構描述、加入初始資料，並](../04-Database/README.md) 建立受限的登入帳號。傳輸層安全性
（Transport Layer Security， (TLS）) 可保護應用程式與資料庫服務之間的網路
流量。

複製 `.env.example` 到 `.env` 作為您自己的設定參考。Python
不會自動載入此檔案。請透過 Shell 或
主機的環境/秘密管理機制提供值。 `.env` 會被 Git 忽略，也會從
容器建置內容中排除。環境變數是提供給處理程序的具名值；資料來源名稱
（data source name， (DSN）) 是用來識別
資料庫和登入帳號的連線字串。

將 `DATABASE_URL` 設為受限執行階段登入帳號的 DSN，並將
`ALLOWED_STORES=seattle` 設於可信任的處理程序設定中。請勿將密碼
放在命令記錄或已納入版本控制的檔案中。在 VS Code 中，請使用
中的提示式 [實驗室 09](../09-VS-Code/README.md).

## 僅在需要時新增 Microsoft Foundry

銷售/結構描述/健康狀態工具不需要嵌入部署；搜尋和
資料擷取則需要。請使用貴組織核准的佈建流程：

1. 選取預定使用的 Azure 訂用帳戶、區域、資源群組和預算。
1. 在 Microsoft Foundry 中佈建 Azure OpenAI 資源，並部署一個
   支援範例所要求的 1536 維度的嵌入模型。
1. 授予執行階段/資料擷取身分識別所需的最低權限，例如
   `Cognitive Services OpenAI User`，並將範圍限定於該資源。
1. 將 `AZURE_OPENAI_ENDPOINT` 設為資源端點，並將
   `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` 設為 <strong>您的部署名稱</strong>.
1. 使用核准的 Azure CLI 身分識別在本機登入，或在核准的 Azure 環境中使用受控
   身分識別。

資源端點不是 Foundry 專案 URL。請勿根據範例臆測模型
部署的名稱、可用性、權杖限制或費用。
請參閱 [最新的嵌入指南](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).
雲端資源佈建和計費呼叫屬於選用練習，不包含在
預設測試命令中。

## 選用的容器工作流程

將 [提供的 Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) 作為本機 stdio
封裝練習。執行前請先閱讀 [部署限制](../10-Deployment/README.md)
。離線流程不需要安裝 Docker、啟用虛擬化或部署
雲端基礎架構。

## 一次排查一個層面

| 症狀 | 檢查項目 |
| --- | --- |
| SDK 匯入錯誤 | 確認所選的直譯器，以及該環境中的 `mcp==2.3.0` 設定。 |
| 缺少環境變數 | 提供可信任的 `DATABASE_URL` 和 `ALLOWED_STORES`；請勿加入寬鬆的預設值。 |
| 資料庫存取失敗 | 分別確認密碼、TLS、網路路由、角色成員資格、結構描述和 pgvector 安裝狀況。 |
| 報表為空 | 確認合成的初始資料、日期和授權的商店。請勿停用 RLS。 |
| 提供者回應 401/403 | 確認提供者專用的權杖受眾，以及身分識別所具備的資源範圍角色。 |
| 提供者回應 404 | 確認資源端點和實際的部署名稱。 |
| 向量維度錯誤 | 確保結構描述、資料擷取、查詢向量和部署設定一致。變更模型後請重新擷取資料。 |
| 主機使用舊版通訊協定 | 更新主機或使用官方用戶端；請勿將此範例改回使用交握。 |

## 練習

在全新的虛擬環境中執行離線流程。記錄直譯器、
SDK 版本、命令結果和明確略過的項目。接著決定是否要
佈建外部服務；請將這些結果與離線執行的證據分開。

檢查結果：pytest 應在沒有失敗的情況下完成。若未設定
`TEST_DATABASE_URL`，即時資料庫測試會略過；略過並不能證明
PostgreSQL 隔離機制正常運作。

## 學習成果

實用的設定應從可重現的本機檢查開始，而不是從雲端部署著手。
[上一頁：安全性](../02-Security/README.md) |
[下一頁：資料庫設計](../04-Database/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->