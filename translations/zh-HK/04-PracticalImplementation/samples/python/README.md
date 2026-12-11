# Python 實用伺服器與用戶端

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython `3.13.17`，官方 `mcp` SDK `2.3.0`，以及 pytest `9.2.0`.
這是其中一個 [實作課程選項](../../README.md):
課程需時 60–120 分鐘，不包括設定及下載時間。你
應熟悉如何執行 Python，並了解工具和資源。
你會執行用戶端、追蹤工具呼叫，並分辨提示與
模型回應。
SDK 是用來建立 MCP 應用程式的程式庫。資源範本
描述一組資源位址，例如 `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) 提供以下功能：

| 種類 | 名稱或 URI | 用途 |
| --- | --- | --- |
| 工具 | `completion` | 傳回模擬回應 `demo-model` |
| 工具 | `add` | 將兩個整數相加 |
| 資源 | `models://` | 描述本機示範模型 |
| 資源範本 | `greeting://{name}` | 傳回個人化問候語 |
| 提示 | `review_code` | 建構程式碼審查提示 |

不會連接任何模型供應商。溫度和 token 參數只是
示例輸入，並非模型實際生成內容或使用情況的證明。
Token 是模型使用的文字片段；溫度通常會影響
模型回應的多樣性。這兩項設定都不會改變這個模擬。

## 安裝及執行

在此目錄中使用目標 Python 解譯器：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
$env:PYTHONUNBUFFERED = "1"
python client.py
```

[client.py](../../../../../04-PracticalImplementation/samples/python/client.py) 會使用
相同的 Python 解譯器啟動並關閉自己的伺服器子程序。請勿在另一個終端機中啟動其他伺服器。
它會輸出 JSON，內容包括已探索到的版本、工具名稱、總和、 `12`,
模擬完成內容、模型描述、問候語和審查提示。
例如，尋找 `"sum": "12"` 和 `"greeting": "Hello, MCP Explorer!"`.

如果啟用功能受阻，請執行
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
然後 `.\.venv\Scripts\python.exe client.py` 而不啟用。以下測試請使用
相同的解譯器。如果匯入失敗，請確認已為執行用戶端的解譯器
成功安裝套件。

**Windows 限制:** 使用 Python 測試時，探索程序逾時
`3.13.14` 以及 `mcp` `2.3.0`。上述設定會取消用戶端的緩衝，但
SDK 不會將 `PYTHONUNBUFFERED` 轉發至伺服器子程序。若要取消
該程序的緩衝，請明確在 `env={"PYTHONUNBUFFERED": "1"}` 中設定
`StdioServerParameters` ，或在 Python 的伺服器指令碼 `-u` 引數中，於指令碼前加入
。這兩項修改均未經驗證可解決分頁逾時問題。

若要讓另一個 stdio 用戶端啟動伺服器，請設定 `python server.py`.
直接啟動該指令會等待透過標準
輸入/輸出 (stdio)傳送 MCP 訊息。伺服器記錄會輸出至標準錯誤 (stderr)，絕不會輸出至
標準輸出 (stdout)，因為該串流承載協定訊息。此範例沒有遠端
接聽程式或 OAuth。OAuth 是一種用來授予服務存取權的
架構。

## 了解現行協定的探索機制

探索機制讓用戶端了解伺服器支援哪些功能。用戶端會選擇
`mode="2026-07-28"` 因此不會在未提示的情況下使用較舊的
版本。在 SDK `2.3.0`中，選取版本亦會預先填入本機探索
結果。單獨呼叫 `session.discover()` 可能只會傳回該已儲存的結果
而不會向伺服器查詢。若要檢查實際伺服器，用戶端會傳送
`session.send_discover`、驗證回應、檢查伺服器提供的版本，
然後使用該回應。

其後的請求會帶有協定版本和用戶端中繼資料，
即用來識別用戶端的資訊。這種現代流程不會進行 `initialize` /
`notifications/initialized` 交換。

## 執行測試

```powershell
python -m pytest -q tests
```

這五項檢查會啟動真正的 SDK 伺服器、測試每項功能、拒絕
不支援的模型和格式錯誤的引數、執行兩個有文件記錄的用戶端，
並驗證原始 stdio 結果中繼資料和不支援版本錯誤。
測試套件亦涵蓋
[分頁伺服器和用戶端](../../pagination/README.md)，包括所有
頁面、過時及無效的游標，以及不存在的資源。

## 檢查伺服器

按照 [Inspector CLI 設定指引](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

保持虛擬環境啟用，確保 Inspector 使用相同的解譯器
和已安裝的 SDK。

## 檢查並繼續

在 `add` 中尋找 [server.py](../../../../../04-PracticalImplementation/samples/python/server.py) 及其在 [client.py](../../../../../04-PracticalImplementation/samples/python/client.py).
中的呼叫。為甚麼 `review_code` 本身不算程式碼審查？它會傳回提示，而不會
呼叫模型。

用戶端會探索伺服器，並使用其工具、資源和提示。
完成回應是模擬內容，並非由模型生成。返回
該 [課程練習](../../README.md#exercise) 或試試
[分頁](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->