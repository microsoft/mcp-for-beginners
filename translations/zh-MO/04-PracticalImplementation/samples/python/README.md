# Python 實用伺服器與用戶端

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython `3.13.17`，官方的 `mcp` SDK `2.3.0`，以及 pytest `9.2.0`.
這是以下 [實作課程中的其中一個選項](../../README.md):
本課程需時 60–120 分鐘，不包括設定及下載時間。你
應熟悉如何執行 Python，並了解工具和資源。
你會執行用戶端、追蹤工具呼叫，並分辨提示與
模型回應。
SDK 是用來建立 MCP 應用程式的程式庫。資源範本
描述一系列資源位址，例如 `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) 會公開以下功能：

| 種類 | 名稱或 URI | 用途 |
| --- | --- | --- |
| 工具 | `completion` | 傳回模擬回應，內容來自 `demo-model` |
| 工具 | `add` | 將兩個整數相加 |
| 資源 | `models://` | 描述本機示範模型 |
| 資源範本 | `greeting://{name}` | 傳回個人化問候語 |
| 提示 | `review_code` | 建立程式碼審查提示 |

不會聯絡任何模型供應商。Temperature 和 token 參數是
示意輸入，並不代表實際模型生成或使用情況。
Token 是模型使用的文字片段；temperature 通常會影響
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
相同的 Python 解譯器啟動並關閉自己的伺服器子程序。請勿在另一個終端機中啟動其他伺服器。
它會輸出 JSON，內含探索到的版本、工具名稱、總和、 `12`,
模擬完成內容、模型描述、問候語及審查提示。
例如，找出 `"sum": "12"` 以及 `"greeting": "Hello, MCP Explorer!"`.

如果啟用環境受到限制，請執行
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
然後 `.\.venv\Scripts\python.exe client.py` 而不啟用。以下測試請使用該
相同的解譯器。如果匯入失敗，請確認安裝已成功套用至
執行用戶端的解譯器。

**Windows 限制:** 使用 Python 測試時，探索程序逾時；使用的版本為
`3.13.14` 及 `mcp` `2.3.0`。上述設定會取消用戶端的輸出緩衝，但
SDK 不會將 `PYTHONUNBUFFERED` 轉送至伺服器子程序。若要取消該程序的輸出緩衝，請明確設定
該程序的 `env={"PYTHONUNBUFFERED": "1"}` 於
`StdioServerParameters` 或加入 `-u` ，並將其置於伺服器指令碼之前的 Python
引數中。以上兩項改動都不是已驗證可解決分頁逾時的方法。

若要讓其他 stdio 用戶端啟動伺服器，請設定 `python server.py`.
直接啟動此命令後，會等待透過標準
輸入/輸出 (標準輸入／輸出（stdio）)。伺服器記錄會寫入標準錯誤 (stderr)，絕不會寫入
標準輸出 (stdout)，用來承載協定訊息。此範例沒有遠端
監聽器或 OAuth。OAuth 是用來授予存取權限予
服務的架構。

## 了解目前協定的探索機制

探索功能讓用戶端得知伺服器支援哪些內容。用戶端會選取
`mode="2026-07-28"` 因此不會在不知情下使用較舊的
在 SDK 中 `2.3.0`，選取版本亦會預先填入本機探索
結果。單獨呼叫 `session.discover()` 可以傳回該已儲存的結果
而不會向伺服器查詢。若要檢查實際伺服器，用戶端會傳送
`session.send_discover`，驗證回應、檢查提供的版本，
然後使用該回應。

後續請求會附帶其協定版本及用戶端中繼資料，
用來識別用戶端的資訊。此現代流程中沒有 `initialize` /
`notifications/initialized` 交換。

## 執行測試

```powershell
python -m pytest -q tests
```

五項檢查會啟動實際 SDK 伺服器、測試所有功能、拒絕
不支援的模型及格式錯誤的引數、執行兩個有文件說明的用戶端，
並驗證原始 stdio 結果中繼資料及不支援版本錯誤。
測試套件亦涵蓋
[分頁伺服器及用戶端](../../pagination/README.md)，包括所有
頁面、過期及無效游標，以及缺少的資源。

## 檢查伺服器

按照 [Inspector CLI 設定](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

保持虛擬環境處於啟用狀態，讓 Inspector 使用相同的解譯器啟動
及已安裝的 SDK。

## 檢查及繼續

找出 `add` 在 [server.py](../../../../../04-PracticalImplementation/samples/python/server.py) 及其在 [client.py](../../../../../04-PracticalImplementation/samples/python/client.py).
為甚麼 `review_code` 本身不算是程式碼審查？它只會傳回提示，不會
呼叫模型。

用戶端會探索伺服器，並使用其工具、資源及提示。
完成回應是模擬內容，並非由模型生成。返回
該 [課程練習](../../README.md#exercise) 或試試
[分頁](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->