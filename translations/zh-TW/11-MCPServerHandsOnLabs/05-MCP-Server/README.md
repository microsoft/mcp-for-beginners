# MCP 伺服器實作

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 以及選用的 Inspector **2.18.0**.
此 [共用原始碼](../../../../11-MCPServerHandsOnLabs/solution/server.py) 使用官方 SDK 的
高階 `MCPServer` 類別。
預留 45–90 分鐘，不含設定時間。請完成 [實驗 04](../04-Database/README.md)
並設定受限的資料庫登入帳戶，以執行實際用戶端。
離線通訊協定測試只需要 [本機設定](../solution/README.md#run-without-external-services).

## 學習目標

- 使用目前的官方 SDK 建置架構清晰的 MCP 伺服器。
- 整合連線集區並明確處理錯誤。
- 建立結構描述檢視與查詢執行工具。
- 將 RLS 上下文限制在單一操作中。
- 加入健康檢查與可觀測性。
- 在本機測試，並連線至相容的 VS Code 主機。

## 閱讀組合根

此 [伺服器工廠](../../../../11-MCPServerHandsOnLabs/solution/server.py) 接受 `Repository`、
`Embedder`以及受信任的 `Principal`。它會依固定順序註冊五個工具。
正式環境中的 `main` 會在 SDK 的生命週期內建構這些相依項目；
測試會注入外部邊界，但仍使用實際的 SDK 路由器。

從通過測試的原始碼複製而來的兩個關鍵匯入如下：

```python
from mcp import types
from mcp.server.mcpserver import Context, MCPServer
```

`Context` 是以請求為範圍。它提供目前的通訊協定中繼資料與 MRTR 輸入回應。它不是用來保留使用者
商店選擇以供未來/呼叫使用的地方；其通訊協定記錄通知輔助函式也已於
2026-07-28 棄用；請改用 Python 的
模組記錄訊息 `logging` 至 stderr。

`dependencies` 在 [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) 中會開啟並關閉 asyncpg
連線集區、Entra 憑證與 HTTP 用戶端。啟動時會拒絕超級使用者和
`BYPASSRLS` 執行階段 [實驗 04](../04-Database/README.md) 以確保
該角色也不是擁有者，且只具備預期的授權。

## 呼叫工具前先探索

執行 [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py)，不要使用舊式的初始化序列。
它會使用 `Client(..., mode="2026-07-28")` ，並明確在
`client.session.send_discover("2026-07-28")` 之前傳送 `client.call_tool`.
。它會使用 `types.DiscoverResult.model_validate`該結果，並確認
為 `client.session.protocol_version` 。 `2026-07-28`.
在 SDK 2.3.0 中，固定模式會預先載入合成探索結果：單獨呼叫
`client.session.discover()` 可能會直接傳回快取，而不會連線至
伺服器。明確傳送請求才能確認伺服器確實支援該功能。

SDK 會建構每個請求專用的保留中繼資料，並將 Python
snake_case 欄位序列化為通訊協定名稱。成功的線上回應會包含
`resultType: "complete"`；MRTR 回應則會包含 `resultType: "input_required"`.
。如線上測試所示，不支援的版本會以 `-32022`失敗。

不要加入連線/工作階段初始化選項。商店與日期引數
應隨每個請求傳入。此應用程式為本機練習刻意使用 stdio；
遠端 Streamable HTTP 則需要另外設定
[授權邊界](../02-Security/README.md#design-a-remote-http-authorization-boundary).

## 執行應用程式

請先完成 [設定](../solution/README.md) 並佈建資料庫。
從 `solution`開始執行，並提供可信任的環境值：

```powershell
.\.venv\Scripts\python.exe client.py
```

這會將伺服器作為子程序啟動、探索伺服器，並請求
Seattle 報表，期間為 `[2026-01-01, 2027-01-01)`。使用合成種子資料時，
報表會顯示 Rain jacket、兩件、營收為 `"160.00"`。發生錯誤時，
用戶端會失敗，而不是印出空白的「成功」結果。

若要讓其他主機啟動此程序，請設定其使用 `server.py`
相同的虛擬環境執行。不要手動將橫幅或診斷
資料印至 stdout；stdio 傳輸會負責 stdout。記錄訊息會使用 stderr。

## 檢查健康狀態與失敗情形

`health(store_id)` 會授權商店，並使用與資料工具相同的
交易範圍路徑檢查資料庫。它不是公開且未經驗證的
管理端點。 `schema(store_id)` 會傳回受限角色可見的資料表/欄位中繼資料
，而不是客戶記錄的內容。

連線至外部服務前，請先執行離線通訊協定測試：

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py
```

測試會透過官方 SDK 路由執行每個工具，並獨立檢查原始
stdio 通訊協定。這些測試不會驗證即時資料庫是否就緒。

## 練習

追蹤 `sales_summary` 裝飾器、結構描述、引數驗證、主體
檢查、儲存庫呼叫與序列化結果。從 `solution`開始，執行
現有的無效請求測試：

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py -k invalid_or_unauthorized
```

檢查其日期範圍案例，並確認測試會斷言未呼叫任何相依項目。
比較工具錯誤與不支援修訂版本所產生的通訊協定錯誤。

檢查你是否理解：無效的日期範圍屬於工具錯誤；不支援的
通訊協定版本會在通訊協定邊界遭拒，並傳回 `-32022`.

## 你學到的內容

SDK 提供通訊協定機制；應用程式程式碼則提供範圍明確的
操作與授權。 [上一頁：資料庫設計](../04-Database/README.md) |
[下一頁：工具開發](../06-Tools/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->