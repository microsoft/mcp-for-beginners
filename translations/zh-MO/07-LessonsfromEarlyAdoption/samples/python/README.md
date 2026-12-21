# 執行示例情境

此本地應用程式透過官方 MCP Python SDK，測試客戶支援參考資料檢索、
醫療培訓個案檢索，以及財務算術。
所有測試資料均為虛構。它不會呼叫模型、
傳送工單、存取電子健康紀錄 (EHR)，或作出財務
決策，亦不會使用外部服務。

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這是以下課程的本地練習： [早期採用的經驗](../../README.md).
執行及檢視需時 10–15 分鐘，不包括 Python 安裝及
依賴項下載。

上一課解釋 stdio、JSON-RPC、結構描述，以及其他 MCP 術語。
在 Python 中，裝飾器會向伺服器註冊函式，而 Pydantic
模型則用於描述及驗證結構化資料。

## 學習目標

- 執行用戶端，並識別其三個合成工具的結果。
- 解釋為何檢索到的提示本身不會強制執行人工審核。

## 要求

- Python 3.10 或更新版本；示例基準版本為 CPython `3.13.17`.
- `mcp==2.3.0`，釘選於 `requirements.txt`.
- `pytest==9.2.0` 供測試使用，並釘選於 `requirements-test.txt`.

SDK 與協定版本各自獨立。

## 安裝及執行

在存放庫根目錄開啟終端機，然後移至範例目錄：

```powershell
cd 07-LessonsfromEarlyAdoption\samples\python
```

在 Windows PowerShell 中：

```powershell
python -m venv .venv
$env:PYTHONUNBUFFERED = "1"
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe client.py
.\.venv\Scripts\python.exe -m pytest tests -q
```

在 macOS 或 Linux 上，切換至 `07-LessonsfromEarlyAdoption/samples/python`,
使用 `python3` 以建立環境，執行 `export PYTHONUNBUFFERED=1`，並
將 `.\.venv\Scripts\python.exe` 替換為 `./.venv/bin/python`.
不需要憑證。用戶端會啟動並關閉一個 stdio
子程序；不會留下正在監聽的網絡服務。

成功執行時，用戶端會輸出包含以下值的 JSON，以及
其他欄位：

| 欄位 | 預期值 |
| --- | --- |
| `protocol_version` | `"2026-07-28"` |
| `support.article_id` | `"KB-DEMO-001"` |
| `healthcare.case_id` | `"DEMO-001"` |
| `healthcare.synthetic` | `true` |
| `finance.expected_loss_usd` | `"12.00"` |
| `catalog.external_systems` | `[]` |

測試指令應以通過的非零數目測試結束，且沒有
失敗。用戶端會在一次執行中呼叫三個工具、讀取資源並檢索
審核提示；不會呼叫模型。

僅在連接 stdio MCP 用戶端時直接執行 `server.py` 。它會等待 stdin 上的
JSON-RPC；它不是互動式終端應用程式。切勿將診斷資訊輸出至 stdout，因為該串流承載協定訊息。
故障排除

## 找不到 Python

- **安裝 Python 並重新開啟終端機；使用:** 或
  `python --version` (（在 macOS 上） `python3 --version` Linux/檢查。) 無法安裝依賴項
- **檢查網絡連線及套件:** 可用性，然後在範例目錄中重新執行安裝指令。requirements 檔案會釘選直接依賴項，但不會釘選所有傳遞依賴套件。
  找不到模組
  使用虛擬環境的 Python 執行安裝及用戶端指令，而非系統解譯器。
- **伺服器似乎在等待:** 停止直接啟動的
  並使用
- **Ctrl+C，然後改為執行:** 。伺服器預期 stdin 上有協定訊息， `server.py` 而非鍵入的指令。
  發生逾時 `client.py` 確認
  已在
- **`server/discover` 終端機中設定，然後重試用戶端。這是否有幫助尚未確定：SDK 不會:** 將該變數傳遞給伺服器子程序，而且即使設定了該變數，仍曾發生逾時。 `PYTHONUNBUFFERED=1` 如果問題持續，請記錄完整錯誤、Python 版本，
  及已安裝的套件版本。未釘選的傳遞依賴項可能會因
  安裝方式而異。
  測試失敗或輸出不同
  檢查 Python 及已安裝的 SDK
  版本，並閱讀所回報的錯誤。
- **閱讀實作:** server.py
  會透過

## 裝飾器註冊工具、資源及提示。Pydantic 模型會產生結構化工具輸出結構描述。

[Python](../../../../../07-LessonsfromEarlyAdoption/samples/python/server.py) 類型會將支援及醫療輸入限制為特定
`MCPServer` 值；十進位字串結構描述會限制財務輸入範圍。伺服器會對無效輸入回傳
明確的工具錯誤。工具註解會描述行為， `Literal` 但不會授予或強制執行權限。
client.py
使用環境本身的
作為

[子程序。此 SDK 只有在釘選的用戶端模式下才會提供合成探索結果，](../../../../../07-LessonsfromEarlyAdoption/samples/python/client.py) 因此會明確傳送 `sys.executable` ，驗證回傳的版本，
並採用實際結果。不接受任何快取的探索結果作為證據。
tests `server/discover`.py
涵蓋兩個支援主題、

[醫療個案、所有已公布的原語、精確的損失及捨入/test_scenarios邊界、無效引數、缺少資源](../../../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) 、有文件記錄的
用戶端、原始現代結果中繼資料，以及不支援的版本
來源及限制 `-32602`註冊方式遵循以下官方原始碼：
工具及資源範例 `-32022`.

## 提示範例

用戶端實作
`modelcontextprotocol/python-sdk@2118f14f8a19bc158d8a1cf90af58d85d187f849`:

- [探索及採用實作](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py).
- [領域測試資料及算術是原創的教學範例，並非抄錄自](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/prompts/tutorial001.py).
- [客戶端實作或臨床／](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/client.py).
- [財務模型。僅測試本地 stdio。HTTP、身份驗證、部署、模型路由、合規、外部](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/session.py).

伺服器及非 Windows 執行環境均未經測試。SDK 的舊版
相容性沒有停用，亦未納入這些測試。/摘要及下一步
返回
三個情境
並將其描述與輸出作比較。此範例會檢索合成資料

## 及審核提示；不會強制執行核准流程或呼叫模型。然後

嘗試上一課的知識測驗。 [上](../../README.md#three-illustrative-scenarios)
下
文
完成

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->