# MCP 伺服器實作

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 以及選用的 Inspector **2.18.0**.
這份 [共用原始碼](../../../../11-MCPServerHandsOnLabs/solution/server.py) 使用官方 SDK 的
高階 `MCPServer` 類別。
不含環境設定，請預留 45–90 分鐘。完成 [lab 04](../04-Database/README.md)
並設定受限的資料庫登入，以執行實際的用戶端。
離線通訊協定測試只需要 [本機設定](../solution/README.md#run-without-external-services).

## 學習目標

- 使用目前的官方 SDK 建置組織完善的 MCP 伺服器。
- 整合連線集區並明確處理錯誤。
- 建立結構描述檢查與查詢執行工具。
- 將 RLS 內容限定於單一操作。
- 加入健康檢查與可觀測性。
- 在本機測試，並連線至相容的 VS Code 主機。

## 閱讀組合根

此 [伺服器工廠](../../../../11-MCPServerHandsOnLabs/solution/server.py) 接受 `Repository`、
`Embedder`以及受信任的 `Principal`。它會依照固定順序註冊五個工具。
正式環境的 `main` 會在 SDK 生命週期中建構這些相依項目；
測試會注入外部邊界，但仍使用實際的 SDK 路由器。

從經過測試的原始碼複製而來的兩個重要匯入如下：

```python
from mcp import types
from mcp.server.mcpserver import Context, MCPServer
```

`Context` 是以請求為範圍。它提供目前的通訊協定中繼資料與 MRTR
輸入回應。它不適合用來保留使用者/之商店選取結果以供後續
呼叫使用，而且它的通訊協定記錄通知輔助函式已於
2026-07-28 棄用；請改用 Python 的 `logging` 模組將記錄寫入 stderr。

`dependencies` 在 [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) 中開啟並關閉 asyncpg
集區、Entra 憑證與 HTTP 用戶端。啟動時會拒絕超級使用者與
`BYPASSRLS` 執行階段角色。請依照 [lab 04](../04-Database/README.md) 確保
該角色也不是擁有者，且僅具有預期的授權。

## 呼叫工具前先探索

執行 [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py)，而不是使用舊版的初始化程序。
它會使用 `Client(..., mode="2026-07-28")` 並明確送出
`client.session.send_discover("2026-07-28")` 再進行下一步。 `client.call_tool`.
它會使用 `types.DiscoverResult.model_validate`驗證回應、採用
該結果，並檢查 `client.session.protocol_version` 是否為 `2026-07-28`.
在 SDK 2.3.0 中，固定模式會預先載入合成探索資料：單獨呼叫
`client.session.discover()` 可能會直接傳回該快取，而不會連線至
伺服器。明確送出請求才能確認伺服器確實支援該功能。

SDK 會建構每個請求的保留中繼資料，並將 Python
snake_case 欄位序列化為通訊協定名稱。成功的線上回應包含
`resultType: "complete"`；MRTR 回應則包含 `resultType: "input_required"`.
不支援的版本會產生 `-32022`，線上測試也觀察到此情況。

不要加入連線/工作階段初始化選項。商店與日期引數
屬於各個請求。本應用程式為本機練習刻意使用 stdio；
遠端 Streamable HTTP 則需要獨立的
[授權邊界](../02-Security/README.md#design-a-remote-http-authorization-boundary).

## 執行應用程式

先完成 [設定](../solution/README.md) 並佈建資料庫。
在 `solution`提供受信任的環境值後，執行：

```powershell
.\.venv\Scripts\python.exe client.py
```

這會以子處理程序啟動伺服器、探索伺服器，並要求
Seattle 報表，使用 `[2026-01-01, 2027-01-01)`。使用合成種子資料時，
報表會包含 Rain jacket、兩個單位，營收為 `"160.00"`。發生錯誤時，
用戶端會失敗，而不會輸出空白的「成功」結果。

若要讓其他主機啟動此程序，請將其設定為使用相同的虛擬環境執行 `server.py`
。請勿手動將橫幅或診斷
資料輸出至 stdout；stdio 傳輸會掌控 stdout。記錄會使用 stderr。

## 檢查健康狀態與失敗情形

`health(store_id)` 會授權商店，並使用與資料工具相同的
交易範圍路徑檢查資料庫。它不是公開且未經驗證的
管理端點。 `schema(store_id)` 會傳回受限角色可見的資料表/欄位中繼資料
而非客戶記錄的內容。

連線至外部服務前，請先執行離線通訊協定測試：

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py
```

測試會透過官方 SDK 路由執行每個工具，並獨立檢查原始
stdio 通訊協定。這些測試不會驗證即時資料庫是否已就緒。

## 練習

追蹤 `sales_summary` 裝飾器、結構描述、引數驗證、主體
檢查、儲存庫呼叫與序列化結果。在 `solution`中執行
現有的無效請求測試：

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py -k invalid_or_unauthorized
```

檢查其中的日期範圍案例，並確認測試有斷言不會呼叫任何相依項目。
比較工具錯誤與不支援修訂版本的通訊協定錯誤。

確認你是否理解：無效的日期範圍屬於工具錯誤；不支援的
通訊協定版本則會在通訊協定邊界遭到拒絕，並回傳 `-32022`.

## 本課所學

SDK 提供通訊協定機制；應用程式程式碼則提供範圍受限的
操作與授權。 [上一個主題：資料庫設計](../04-Database/README.md) |
[下一個主題：工具開發](../06-Tools/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->