# Python 實作伺服器與用戶端

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython `3.13.17`、官方 `mcp` SDK `2.3.0`和 pytest `9.2.0`.
這是 [實作課程](../../README.md):
本課程約需 60–120 分鐘，不包括環境設定與下載時間。你
應熟悉如何執行 Python，並了解工具和資源。
你將執行用戶端、追蹤工具呼叫，並區分提示與
模型回應。
SDK 是用來建置 MCP 應用程式的程式庫。資源範本
描述一組資源位址，例如 `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) 提供以下功能：

| 類型 | 名稱或 URI | 用途 |
| --- | --- | --- |
| 工具 | `completion` | 傳回模擬的回應，內容來自 `demo-model` |
| 工具 | `add` | 將兩個整數相加 |
| 資源 | `models://` | 描述本機示範模型 |
| 資源範本 | `greeting://{name}` | 傳回個人化問候語 |
| 提示 | `review_code` | 建立程式碼審查提示 |

不會聯絡任何模型供應商。溫度和 Token 參數是
示意輸入，不能作為實際模型生成或使用情況的證據。
Token 是模型使用的文字片段；溫度通常會影響
模型回應的多樣性。這兩項設定都不會改變此模擬。

## 安裝並執行

在此目錄中，使用目標 Python 解譯器：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
$env:PYTHONUNBUFFERED = "1"
python client.py
```

[client.py](../../../../../04-PracticalImplementation/samples/python/client.py) 會使用
相同的 Python 解譯器啟動並關閉自己的伺服器子程序。請勿在另一個終端機中啟動其他伺服器。
它會輸出 JSON，其中包含偵測到的版本、工具名稱、總和、 `12`,
模擬完成結果、模型描述、問候語和審查提示。
例如，找出 `"sum": "12"` 和 `"greeting": "Hello, MCP Explorer!"`.

如果啟用遭到封鎖，請執行
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
然後 `.\.venv\Scripts\python.exe client.py` 而不啟用環境。請在以下測試中使用
相同的解譯器。如果匯入失敗，請確認已為執行用戶端的解譯器
成功安裝套件。

**Windows 限制:** 使用 Python 進行測試時，探索逾時；Python 版本為
`3.13.14` 以及 `mcp` `2.3.0`。上述設定會取消用戶端的緩衝，但
SDK 不會將 `PYTHONUNBUFFERED` 轉送給伺服器子程序。若要取消該程序的緩衝，
請明確設定 `env={"PYTHONUNBUFFERED": "1"}` 於
`StdioServerParameters` 或在伺服器指令碼前 `-u` 加入其 Python 引數中。這兩項變更都不是已驗證可解決分頁逾時問題的方法。
這兩項變更都不是已驗證可解決分頁逾時問題的方法。

若要讓其他 stdio 用戶端啟動伺服器，請設定 `python server.py`.
直接啟動該指令會等待透過標準
輸入/輸出 (stdio)。伺服器記錄會寫入標準錯誤 (stderr)，絕不會寫入
標準輸出 (stdout)，因為標準輸出承載通訊協定訊息。此範例沒有遠端監聽
器或 OAuth。OAuth 是一種授權框架，用於授予對
服務的存取權。

## 了解目前通訊協定的探索機制

探索機制可讓用戶端了解伺服器支援哪些功能。用戶端會選取
`mode="2026-07-28"` 因此不會悄悄使用較舊的
版本。在 SDK `2.3.0`中，選取版本也會預先填入本機探索
結果。單獨呼叫 `session.discover()` 可能會傳回已儲存的結果，
而不會向伺服器提出要求。若要檢查實際的伺服器，用戶端會傳送
`session.send_discover`、驗證回應、檢查提供的版本，
然後使用該回應。

後續要求會帶有其通訊協定版本和用戶端中繼資料，
也就是識別用戶端的資訊。這種新式流程中沒有 `initialize` /
`notifications/initialized` 交換。

## 執行測試

```powershell
python -m pytest -q tests
```

這五項檢查會啟動實際的 SDK 伺服器、測試所有功能、拒絕
不支援的模型和格式錯誤的引數、執行兩個有文件說明的用戶端，
並驗證原始 stdio 結果中繼資料及不支援版本錯誤。
測試套件也涵蓋
[分頁伺服器與用戶端](../../pagination/README.md)，包括所有
頁面、過期與無效的游標，以及缺少的資源。

## 檢查伺服器

依照 [Inspector CLI 設定說明](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

操作時請保持虛擬環境啟用，確保 Inspector 使用相同的解譯器
和已安裝的 SDK 啟動。

## 檢查並繼續

找出 `add` 位於 [server.py](../../../../../04-PracticalImplementation/samples/python/server.py) 以及它在 [client.py](../../../../../04-PracticalImplementation/samples/python/client.py).
為什麼 `review_code` 本身不是程式碼審查？它會傳回提示，但不會
呼叫模型。

用戶端會探索伺服器，並使用其工具、資源和提示。
完成回應是模擬結果，並非由模型生成。返回
至 [課程練習](../../README.md#exercise) 或試試
[分頁](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->