# Python 實用伺服器與用戶端

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython `3.13.17`，即官方 `mcp` SDK `2.3.0`，以及 pytest `9.2.0`.
這是「 [實用實作課程](../../README.md):
本課程需時 60–120 分鐘（不包括設定及下載）。你
應熟悉如何執行 Python，並了解工具和資源。
你會執行用戶端、追蹤工具呼叫，並分辨提示詞與
模型回應。
SDK 是用於建立 MCP 應用程式的程式庫。資源範本
會描述一組資源位址，例如 `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) 公開以下功能：

| 類型 | 名稱或 URI | 用途 |
| --- | --- | --- |
| 工具 | `completion` | 返回來自以下項目的模擬回應： `demo-model` |
| 工具 | `add` | 將兩個整數相加 |
| 資源 | `models://` | 描述本機示範模型 |
| 資源範本 | `greeting://{name}` | 返回個人化問候語 |
| 提示詞 | `review_code` | 建立程式碼審查提示詞 |

不會連接任何模型供應商。溫度和 Token 參數只是
示例輸入，並不能證明實際生成或使用了模型。
Token 是模型使用的文字片段；溫度通常會影響
模型回應的多樣程度。這兩項設定都不會改變此模擬。

## 安裝及執行

在此目錄中，使用目標 Python 解譯器：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
$env:PYTHONUNBUFFERED = "1"
python client.py
```

[client.py](../../../../../04-PracticalImplementation/samples/python/client.py) 會使用
相同的 Python 解譯器啟動並關閉自己的伺服器子程序。不要在另一個終端機中啟動其他伺服器。
它會列印 JSON，內容包括已探索到的版本、工具名稱、總和、 `12`,
模擬完成結果、模型描述、問候語及審查提示詞。
例如，找出 `"sum": "12"` 和 `"greeting": "Hello, MCP Explorer!"`.

如果啟用環境受到阻止，請執行
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
然後 `.\.venv\Scripts\python.exe client.py` 不啟用環境即可。以下測試也請使用該
相同的解譯器。如果匯入失敗，請確認已為執行用戶端的解譯器
成功安裝套件。

**Windows 限制:** 使用 Python 測試期間，探索發生逾時，當時使用的版本為
`3.13.14` 和 `mcp` `2.3.0`。上述設定會取消用戶端的輸出緩衝，但
SDK 不會將此設定轉發 `PYTHONUNBUFFERED` 至伺服器子程序。若要取消
該程序的輸出緩衝，請明確設定 `env={"PYTHONUNBUFFERED": "1"}` 於
`StdioServerParameters` 或在伺服器指令碼的 Python `-u` 參數中、伺服器指令碼之前加入
。這兩項變更都不是已驗證可解決分頁逾時的方法。

若要讓另一個 stdio 用戶端啟動伺服器，請設定 `python server.py`.
直接啟動該指令會等待透過標準
輸入/輸出 (（stdio）)。伺服器記錄會寫入標準錯誤 (（stderr）)，而不會寫入
標準輸出 (（stdout）)；標準輸出會承載通訊協定訊息。此範例沒有遠端
監聽器或 OAuth。OAuth 是一種用於授權存取
服務的框架。

## 了解現行通訊協定的探索

探索讓用戶端了解伺服器支援的功能。用戶端會選擇
`mode="2026-07-28"` 因此不會在未提示的情況下使用較舊的
版本。在 SDK `2.3.0`中，選擇版本亦會預先填入本機的探索
結果。單獨呼叫 `session.discover()` 可能會傳回該已儲存的結果
而不向伺服器查詢。若要檢查實際伺服器，用戶端會傳送
`session.send_discover`，驗證回應、檢查所提供的版本，
然後使用該回應。

後續要求會附帶其通訊協定版本及用戶端中繼資料，
即用於識別用戶端的資訊。在這種現代流程中，不會進行 `initialize` /
`notifications/initialized` 交換。

## 執行測試

```powershell
python -m pytest -q tests
```

這五項檢查會啟動真實的 SDK 伺服器、測試所有功能、拒絕
不受支援的模型及格式錯誤的引數、執行兩個有文件記載的用戶端，
並驗證原始 stdio 結果中繼資料及不受支援版本的錯誤。
測試套件亦涵蓋
[分頁伺服器及用戶端](../../pagination/README.md)，包括所有
頁面、過期及無效游標，以及不存在的資源。

## 檢查伺服器

按照 [Inspector CLI 設定](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

保持虛擬環境啟用，讓 Inspector 使用相同的解譯器
及已安裝的 SDK。

## 檢查並繼續

找出 `add` 中的 [server.py](../../../../../04-PracticalImplementation/samples/python/server.py) 及其在 [client.py](../../../../../04-PracticalImplementation/samples/python/client.py).
為何 `review_code` 本身不是程式碼審查？它會傳回提示詞，但不會
呼叫模型。

用戶端會探索伺服器，並使用其工具、資源及提示詞。
完成回應是模擬的，並非由模型生成。返回
該 [課程練習](../../README.md#exercise) 或試試
[分頁功能](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->