# MCP 伺服器實作

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 及可選的 Inspector **2.18.0**.
這份 [共用原始碼](../../../../11-MCPServerHandsOnLabs/solution/server.py) 使用官方 SDK 的
高階 `MCPServer` 類別。
預留 45 至 90 分鐘，不包括設定時間。請先完成 [lab 04](../04-Database/README.md)
並設定受限制的資料庫登入資料，以便執行真正的用戶端。
離線協定測試只需要 [本機設定](../solution/README.md#run-without-external-services).

## 學習目標

- 使用目前的官方 SDK 建立架構清晰的 MCP 伺服器。
- 整合連線池及明確的錯誤處理。
- 建立結構描述檢查及查詢執行工具。
- 將 RLS 上下文限制於單一操作。
- 加入健康檢查及可觀測性。
- 在本機測試，並連接相容的 VS Code 主機。

## 閱讀組合根

此 [伺服器工廠](../../../../11-MCPServerHandsOnLabs/solution/server.py) 接受 `Repository`、一個
`Embedder`，以及一個受信任的 `Principal`。它會按固定次序註冊五個工具。
正式環境中的 `main` 會在 SDK 生命週期內建構這些相依項；
測試會注入外部邊界，但仍使用真正的 SDK 路由器。

從經測試的原始碼複製而來的兩個重要匯入如下：

```python
from mcp import types
from mcp.server.mcpserver import Context, MCPServer
```

`Context` 屬於請求範圍。它提供目前的協定中繼資料及 MRTR
輸入回應。它並非用來保留使用者/商店選擇，以供日後
呼叫使用，而且其協定記錄通知輔助函式已於
棄用；請改用 Python 的 `logging` 模組將記錄寫入 stderr。

`dependencies` 位於 [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) 會開啟及關閉 asyncpg
連線池、Entra 憑證及 HTTP 用戶端。啟動時會拒絕超級使用者及
`BYPASSRLS` 執行階段角色。請依照 [lab 04](../04-Database/README.md) 操作，確保
該角色亦非擁有者，而且只獲授予預期的權限。

## 呼叫工具前先進行探索

執行 [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py)，而非使用舊式初始化流程。
它會使用 `Client(..., mode="2026-07-28")` 並明確發送
`client.session.send_discover("2026-07-28")` 之前 `client.call_tool`.
它會使用 `types.DiscoverResult.model_validate`驗證回應，採用
該結果，並檢查 `client.session.protocol_version` 是否 `2026-07-28`.
在 SDK 2.3.0 中，固定模式會預先載入合成探索資料：單獨呼叫
`client.session.discover()` 可能會直接傳回該快取，而不會聯絡
明確發送請求，才能確認伺服器實際支援該功能。

SDK 會建構每個請求的保留中繼資料，並將 Python
snake_case 欄位序列化為協定名稱。成功的線上回應會包含
`resultType: "complete"`；MRTR 回應則會包含 `resultType: "input_required"`.
不支援的版本會因 `-32022`而失敗，線上測試亦證實了這一點。

不要加入連線/工作階段初始化選項。商店及日期參數
應由每個請求提供。本練習刻意使用 stdio 作為本機傳輸方式；
遠端 Streamable HTTP 則需要另外設定
[授權邊界](../02-Security/README.md#design-a-remote-http-authorization-boundary).

## 執行應用程式

先完成 [設定](../solution/README.md) 並佈建資料庫。
在 `solution`中，提供受信任的環境值：

```powershell
.\.venv\Scripts\python.exe client.py
```

這會以子程序方式啟動伺服器、進行探索，並要求
日期的西雅圖報告。 `[2026-01-01, 2027-01-01)`使用合成種子資料時，
報告會列出 Rain jacket、兩件、收入 `"160.00"`。如有錯誤，
用戶端會失敗，而不會輸出空白的「成功」結果。

若要讓其他主機啟動此程序，請設定它使用相同的虛擬環境執行 `server.py`
。請勿手動將橫幅或診斷
資料輸出至 stdout；stdio 傳輸會管理 stdout。記錄會寫入 stderr。

## 檢查健康狀態及故障

`health(store_id)` 會授權商店存取，並使用與資料工具相同的
交易範圍路徑檢查資料庫。這不是公開且無需驗證的
管理端點。 `schema(store_id)` 會傳回資料表/欄位中繼資料
這些資料對受限制的角色可見，而不包括客戶記錄的內容。

連接外部服務前，請先執行離線協定測試：

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py
```

測試會透過官方 SDK 路由執行每個工具，並獨立檢查原始
stdio 協定。這些測試不能證明即時資料庫已準備就緒。

## 實作練習

追蹤該 `sales_summary` 裝飾器、結構描述、參數驗證、主體
檢查、儲存庫呼叫及序列化結果。在 `solution`中，執行
現有的無效請求測試：

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py -k invalid_or_unauthorized
```

檢查其中的日期範圍案例，並確認測試有斷言不會呼叫任何相依項。
比較工具錯誤與不支援修訂版本所引發的協定錯誤。

檢查你是否理解：無效日期範圍屬於工具錯誤；不支援的
協定版本會在協定邊界被拒絕，並傳回 `-32022`.

## 學習內容

SDK 提供協定機制；應用程式程式碼則提供受限制的
操作及授權。 [上一課：資料庫設計](../04-Database/README.md) |
[下一課：工具開發](../06-Tools/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->