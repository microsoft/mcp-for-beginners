# Python 實作伺服器與用戶端

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython `3.13.17`、官方 `mcp` SDK `2.3.0`及 pytest `9.2.0`.
這是其中一個 [實作課程選項](../../README.md):
課程需時 60–120 分鐘，不包括設定及下載時間。你
應該熟悉執行 Python，並了解工具和資源。
你會執行用戶端、追蹤工具呼叫，並分辨提示與
模型回應。
SDK 是用來建構 MCP 應用程式的程式庫。資源範本
描述一系列資源位址，例如 `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) 提供以下功能：

| 類型 | 名稱或 URI | 用途 |
| --- | --- | --- |
| 工具 | `completion` | 傳回模擬回應，內容來自 `demo-model` |
| 工具 | `add` | 將兩個整數相加 |
| 資源 | `models://` | 描述本機示範模型 |
| 資源範本 | `greeting://{name}` | 傳回個人化問候語 |
| 提示 | `review_code` | 構建程式碼審查提示 |

不會連接任何模型供應商。溫度和 token 參數只是
示意輸入，並非實際模型生成或使用的證據。
Token 是模型使用的文字片段；溫度通常會影響
模型回應的多樣程度。這兩項設定都不會改變此模擬。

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
同一個 Python 解譯器啟動並關閉自己的伺服器子程序。請勿在另一個終端機中啟動另一個伺服器。
它會輸出 JSON，內容包括所發現的版本、工具名稱、總和、 `12`,
模擬完成結果、模型描述、問候語及審查提示。
例如，尋找 `"sum": "12"` 和 `"greeting": "Hello, MCP Explorer!"`.

如果系統封鎖啟用環境，請執行
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
然後 `.\.venv\Scripts\python.exe client.py` 而不啟用環境。以下測試請使用該
相同的解譯器。如果匯入失敗，請確認安裝是否已在執行用戶端的解譯器中成功完成。
安裝成功，且適用於執行用戶端的解譯器。

**Windows 限制:** 測試時使用 Python
`3.13.14` 和 `mcp` `2.3.0`發現程序逾時。上述設定會取消用戶端的輸出緩衝，但
SDK 不會將 `PYTHONUNBUFFERED` 轉交給伺服器子程序。若要取消該
程序的輸出緩衝，請在 `env={"PYTHONUNBUFFERED": "1"}` 中明確設定
`StdioServerParameters` 或在 Python `-u` 引數中的伺服器指令碼之前加入
。這兩項變更都未經驗證，不能確定能修正分頁逾時問題。

若要讓另一個 stdio 用戶端啟動伺服器，請設定 `python server.py`.
直接啟動該指令會等待透過標準
輸入/輸出 (stdio)。伺服器記錄會輸出至標準錯誤 (stderr)，絕不會輸出至
標準輸出 (stdout)，因為標準輸出會承載協定訊息。此範例沒有遠端
接聽程式或 OAuth。OAuth 是一種授權存取
服務的架構。

## 了解目前協定的探索機制

探索機制讓用戶端了解伺服器支援哪些功能。用戶端會選取
`mode="2026-07-28"` 因此不會在沒有提示的情況下使用較舊的
版本。在 SDK `2.3.0`中，選取版本亦會預先填入本機探索
結果。單獨呼叫 `session.discover()` 可能只會傳回該已儲存的結果，
而不會向伺服器發出查詢。若要檢查實際的伺服器，用戶端會傳送
`session.send_discover`，驗證回應，檢查所提供的版本，
然後使用該回應。

後續請求會附帶其協定版本和用戶端中繼資料，
即識別用戶端的資訊。這種新式流程中沒有 `initialize` /
`notifications/initialized` 交換。

## 執行測試

```powershell
python -m pytest -q tests
```

這五項檢查會啟動真正的 SDK 伺服器、測試每項功能、拒絕
不支援的模型和格式錯誤的引數、執行兩個有文件說明的用戶端，
並驗證原始 stdio 結果中繼資料和不支援版本錯誤。
測試套件亦涵蓋
[分頁伺服器和用戶端](../../pagination/README.md)，包括所有
頁面、過期及無效游標，以及遺失的資源。

## 檢查伺服器

按照 [Inspector CLI 設定說明](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

保持虛擬環境啟用，讓 Inspector 使用相同的解譯器
和已安裝的 SDK。

## 檢查並繼續

找出 `add` 位於 [server.py](../../../../../04-PracticalImplementation/samples/python/server.py) 中的內容，以及它在 [client.py](../../../../../04-PracticalImplementation/samples/python/client.py).
中的呼叫。為甚麼 `review_code` 本身不算程式碼審查？它只會傳回提示，不會
呼叫模型。

用戶端會探索伺服器，並使用其工具、資源和提示。
完成回應是模擬結果，並非由模型生成。返回
至 [課程練習](../../README.md#exercise) 或試試
[分頁](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->