# 環境設定

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 及可選用的 Inspector **2.18.0**.
此 [解決方案設定](../solution/README.md) 是權威的操作指南。
實驗需時 45–90 分鐘，不包括下載及雲端資源配置。
請先閱讀 [安全性](../02-Security/README.md) ，並準備好 Python、Git 及一個
編輯器。離線練習可選擇使用資料庫及 Azure。

## 學習目標

- 安裝及設定開發工具。
- 配置可選提供者練習所需的 Azure 資源。
- 設定 PostgreSQL 及可選用的容器。
- 使用 MCP 前先驗證連線。
- 排除設定及相依套件故障。
- 了解檔案結構及開發工作流程。

## 離線開始

從
[Python 下載](https://www.python.org/downloads/release/python-31317/).
安裝受支援的 CPython 版本。使用 PowerShell 在儲存庫根目錄執行：

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

確認直譯器顯示 `3.13.17`。離線測試套件會使用僅供測試的
外部相依套件及實際的 MCP SDK。它不需要資料庫/或雲端
憑證。若未提供
`TEST_DATABASE_URL`，明確略過即時 RLS 測試屬預期情況；這不代表 RLS 測試通過。

在 macOS/及 Linux 上，使用相同指令，並以 `.venv/bin/python` 取代
Windows 可執行檔路徑，以及使用 shell 的目錄/環境語法。
切勿停用憑證驗證來修復套件下載問題。

## 設定實際資料庫

使用已安裝 pgvector 的 **專用、可棄置的** PostgreSQL 資料庫。
不同供應商及
安裝方式所提供的 PostgreSQL 和 pgvector 版本各有不同。使用
[資料庫實驗](../04-Database/README.md) 建立結構描述、填入資料，並
建立受限制的登入帳戶。傳輸層安全性 (TLS) 可保護應用程式與資料庫服務之間的網絡
流量。

複製 `.env.example` 至 `.env` ，以供參考並建立自己的設定。Python
不會自動載入此檔案。請透過 shell 或主機的
環境變數/密鑰機制提供值。 `.env` 會被 Git 忽略，亦不會納入
容器建置內容。環境變數是提供給程序的命名值；資料來源名稱
是一個用來識別資料庫及登入帳戶的連線字串 (DSN) 用來識別
資料庫及登入帳戶。

將 `DATABASE_URL` 設為受限制執行時登入帳戶的 DSN，並在受信任的程序設定中設定
`ALLOWED_STORES=seattle` 。切勿將密碼放入命令記錄或受版本控制的檔案。在 VS Code 中，請使用以提示為本的
設定，位置在
中。 [實驗 09](../09-VS-Code/README.md).

## 只在需要時才加入 Microsoft Foundry

銷售/結構描述/健康狀態工具不需要嵌入部署。搜尋及
資料擷取則需要。請使用所屬機構核准的配置流程：

1. 選擇預定使用的 Azure 訂用帳戶、區域、資源群組及預算。
1. 在 Microsoft Foundry 中配置 Azure OpenAI 資源，並部署一個
   支援範例所需 1536 維度的嵌入模型。
1. 授予執行時/資料擷取身份所需的最低權限，例如
   `Cognitive Services OpenAI User`，並將範圍限定為該資源。
1. 將 `AZURE_OPENAI_ENDPOINT` 設為資源端點，並將
   `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` 設為 <strong>你的部署名稱</strong>.
1. 使用已核准的 Azure CLI 身份在本機登入，或在已核准的 Azure 環境中使用受控
   身份。

資源端點不是 Foundry 專案 URL。切勿根據範例猜測模型
部署名稱、可用性、權杖限制或費用。
請參閱 [最新的嵌入指南](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).
雲端資源配置及計費呼叫屬可選練習，並非
預設測試指令的一部分。

## 可選的容器工作流程

使用 [提供的 Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) 作為本機 stdio
封裝練習。執行前請閱讀 [部署限制](../10-Deployment/README.md)
。離線流程不需要安裝 Docker、啟用虛擬化或部署
雲端基礎架構。

## 逐層排除問題

| 症狀 | 檢查項目 |
| --- | --- |
| SDK 匯入錯誤 | 確認所選的直譯器，以及該環境中的 `mcp==2.3.0` 設定。 |
| 缺少環境變數 | 提供受信任的 `DATABASE_URL` 及 `ALLOWED_STORES`；不要加入寬鬆的預設值。 |
| 無法存取資料庫 | 分別確認密碼、TLS、網絡路由、角色成員資格、結構描述及 pgvector 安裝情況。 |
| 報告沒有資料 | 確認合成種子資料、日期及獲授權的商店。切勿停用 RLS。 |
| 提供者回應 401/403 | 檢查個別提供者權杖的受眾，以及身份具備的資源範圍角色。 |
| 提供者回應 404 | 檢查資源端點及實際部署名稱。 |
| 向量維度錯誤 | 確保結構描述、資料擷取、查詢向量及部署設定相符。變更模型後請重新擷取資料。 |
| 主機使用舊版協定 | 更新主機或使用官方用戶端；切勿將此範例改回交握方式。 |

## 練習

在全新的虛擬環境中執行離線流程。記錄直譯器、
SDK 版本、指令執行結果及明確略過的項目。然後決定是否要
配置外部服務；請將相關結果與離線測試證據分開記錄。

檢查結果：pytest 應在沒有失敗的情況下完成。若沒有
`TEST_DATABASE_URL`，即時資料庫測試會被略過；略過並不能證明
PostgreSQL 隔離功能正常運作。

## 你學到的內容

實用的設定流程應從可重現的本機檢查開始，而不是從部署雲端開始。
[上一節：安全性](../02-Security/README.md) |
[下一節：資料庫設計](../04-Database/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->