# 驗證 Module 03 Python 範例

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 CPython **3.13.17** 和 MCP Python SDK **2.3.0**.

## 學習內容

將這份選讀的中階參考資料搭配
[測試與偵錯](../../08-testing/README.md).
使用時間包含在該課程估計的 45–90 分鐘內，不含環境設定。
執行 Python 範例檢查，並區分真正的 MCP 流量與
模擬的提供者回應。

## 先備條件

完成 [Python 第一個伺服器](../../01-first-server/solution/python/README.md)
並閱讀 [Module 02](../../../02-Security/README.md) 再查看授權
範例。若要複習用戶端、工具和傳輸方式，請參閱
[核心概念](../../../01-CoreConcepts/README.md)。請從存放庫
根目錄開始，並啟用第一個伺服器課程所用的虛擬環境。執行
`python --version` 確認直譯器。

## 檢查的運作方式

一個 *測試 fixture* 會準備測試並在結束後清理。這些 fixture 會啟動
本機伺服器並產生暫時的簽章金鑰。模型
提供者是模擬的；對 MCP 伺服器的請求則是真實的。你不需要
雲端帳戶或存取權杖。

## 執行測試套件

### 步驟 1：安裝測試套件

在目前啟用的環境中，執行：

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
```

### 步驟 2：執行兩組測試

將兩個目錄都傳給 pytest，以檢查範例和計算機：

```powershell
python -m pytest -q `
  -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning `
  03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

成功執行時，pytest 最後會顯示 `passed` 數量且沒有失敗項目。如果
pytest 無法匯入套件，請使用 `python -m pip --version` 檢查
環境，再重做步驟 1。如果測試失敗，請在步驟 2 加上
`-x` 以便在首次失敗時停止並查看其名稱。

## 各範例根目錄的涵蓋範圍

以下所有路徑皆相對於 `03-GettingStarted`。如需權杖術語說明
(JWT 以及用來驗證 JWT 的公開金鑰)，請參閱
[簡易驗證](../../11-simple-auth/README.md).
MRTR 是指 [多回合往返請求][mrtr]：
伺服器可以向其用戶端要求更多輸入。

[mrtr]: ../../../05-AdvancedTopics/mcp-protocol-features/README.md

| 範例根目錄 | 涵蓋範圍 |
| --- | --- |
| `01-first-server/solution/python` | 探索、兩個工具和一個範本 |
| `02-client/solution/python` | 從自身目錄以外的位置啟動用戶端；透過 stdio 進行選擇性的程式碼查詢 |
| `03-llm-client/solution/python` | 傳回給模擬模型的工具結果 |
| `05-stdio-server/solution/python` | 四個工具和無效引數 |
| `06-http-streaming/solution/python` | 進度、路由和 HTTP 標頭 |
| `10-advanced/code/python` | 工具定義、驗證和用戶端 |
| `11-simple-auth/code/basic/python` | 權杖驗證與 `mcp:read` |
| `11-simple-auth/code/jwt-lab/python` | 權杖簽署；沒有 MCP 伺服器 |
| `11-simple-auth/solution/python` | 權杖驗證與 `Admin.Write` |
| `16-foundry-toolbox/python` | 針對本機替代服務的 Bearer 標頭、工具清單和核准中繼資料；沒有 Azure |
| `samples/python` | 計算機工具、除以零和用戶端 |

部分範例會共用輔助程式：兩個驗證範例使用相同的
權杖檢查。
在步驟 2 執行這兩個路徑，以便同時測試共用程式碼以及
計算機。測試套件也會編譯特定課程的 Python 程式碼片段
並離線執行測試範例和 Toolkit 計算機。

## 協定與安全性檢查

探索會詢問伺服器支援哪些功能。用戶端會固定 `mode="2026-07-28"`,
傳送實際的 `server/discover` ，並使用
`client.session.send_discover("2026-07-28")`驗證 `DiscoverResult`，以及
採用該版本。在此 SDK 中， `session.discover()` 單獨執行只會傳回固定模式安裝的合成
快取結果。自動退回舊版機制和合成結果都不能證明支援新版協定。
新版協定。
其他測試會直接檢查訊息。它們會檢查結果類型、
結果是否可重複使用、重複的工具清單是否維持
相同順序，以及不支援的版本是否會傳回 `-32022`.
。測試會執行工具、資源和資源範本。這些
伺服器不提供提示。

HTTP 檢查要求 POST 請求具有相符的版本/方法/名稱中繼資料，且沒有
舊版初始化、工作階段標頭或獨立 GET 串流。
授權測試會區分缺少或無效的憑證 (401)
與沒有該操作權限的憑證 (403)。它們也會
檢查簽章、到期時間，以及權杖的簽發者和預定接收者。
MRTR 測試使用 [`mrtr_fixture.py`](../../../../../03-GettingStarted/tests/python/mrtr_fixture.py)，這是僅供測試的
引導伺服器，而非已移除的 Sampling 範例。測試會執行
真實的 stdio 和 HTTP 呼叫、核准/拒絕/取消、竄改、到期、
變更的引數、跨工具和跨呼叫者的續接拒絕，以及
相同內容的重播。已驗證主體測試仍使用驗證解決方案中的真實 JWT
驗證器。

## 限制

測試套件不會檢查真實的模型提供者、登入或部署。
測試 fixture 會將記錄保存在記憶體中；重新啟動後資料就會消失。
密封狀態無法避免相同內容的重播建立另一筆
記錄。正式環境中的變更操作需要持久化、綁定呼叫者的冪等性，以及
每項操作的授權。此 fixture 並非部署範例。

延伸閱讀： [官方 SDK 測試](https://py.sdk.modelcontextprotocol.io/get-started/testing/),
[MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/),
和 [授權](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## 檢查理解程度

如果模型用戶端測試通過，它檢查的是哪條路徑？模擬模型
可以透過真實的 MCP 用戶端和伺服器要求工具並取得其結果。
它並未測試你實際使用的提供者帳戶。

## 摘要與下一步

你可以使用本機檢查來測試工具、傳輸方式和授權
而不必將資料傳送給提供者。返回
[測試與偵錯](../../08-testing/README.md) 以設計自己的檢查。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->