# 驗證 Module 03 Python 範例

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 CPython **3.13.17** 及 MCP Python SDK **2.3.0**.

## 你將學到的內容

將這份可選的中級參考指南，與
[測試及除錯](../../08-testing/README.md).
一課配合使用。這部分計入該課程預計的 45–90 分鐘，不包括設定時間。
你會執行 Python 範例檢查，並分辨真正的 MCP 流量與
模擬的提供者回應。

## 先決條件

先完成 [Python 第一個伺服器](../../01-first-server/solution/python/README.md)
並閱讀 [Module 02](../../../02-Security/README.md) ，然後再閱讀授權
範例。如要複習用戶端、工具及傳輸方式，請參閱
[核心概念](../../../01-CoreConcepts/README.md)。請在儲存庫
根目錄中啟用第一個伺服器課程的虛擬環境，然後執行
`python --version` 以確認直譯器。

## 檢查的運作方式

一個 <em>測試夾具</em> 會準備測試，並在測試後清理。這些測試夾具會在本機電腦啟動
伺服器，並產生臨時簽署金鑰。模型
提供者是模擬的；對 MCP 伺服器的請求則是真實的。你不需要
雲端帳戶或存取權杖。

## 執行測試套件

### 步驟 1：安裝測試套件

在已啟用的環境中執行：

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
```

### 步驟 2：執行兩組測試

將兩個目錄都傳給 pytest，以檢查範例及計算器：

```powershell
python -m pytest -q `
  -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning `
  03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

成功執行後，pytest 會顯示 `passed` 個測試通過且沒有失敗。如果
pytest 無法匯入套件，請使用 `python -m pip --version` 檢查
環境，然後重做步驟 1。如有測試失敗，請在步驟 2 加上
`-x` ，讓測試在首次失敗時停止並顯示其名稱。

## 各範例根目錄的涵蓋範圍

以下所有路徑均相對於 `03-GettingStarted`。如需了解權杖相關用語，
(JWT 及用來驗證 JWT 的公開金鑰，)請參閱
[簡易驗證](../../11-simple-auth/README.md).
MRTR 是指 [多次往返請求][mrtr]：
伺服器可以要求其用戶端提供更多輸入。

[mrtr]: ../../../05-AdvancedTopics/mcp-protocol-features/README.md

| 範例根目錄 | 涵蓋範圍 |
| --- | --- |
| `01-first-server/solution/python` | 探索功能、兩個工具及一個範本 |
| `02-client/solution/python` | 從自身目錄以外的位置啟動用戶端；透過 stdio 選擇性查詢程式碼 |
| `03-llm-client/solution/python` | 將工具結果傳回模擬模型 |
| `05-stdio-server/solution/python` | 四個工具及無效引數 |
| `06-http-streaming/solution/python` | 進度、路由及 HTTP 標頭 |
| `10-advanced/code/python` | 工具定義、驗證及用戶端 |
| `11-simple-auth/code/basic/python` | 權杖驗證及 `mcp:read` |
| `11-simple-auth/code/jwt-lab/python` | 權杖簽署；沒有 MCP 伺服器 |
| `11-simple-auth/solution/python` | 權杖驗證及 `Admin.Write` |
| `16-foundry-toolbox/python` | 在本機替代服務上檢查 Bearer 標頭、工具清單及核准中繼資料；沒有 Azure |
| `samples/python` | 計算器工具、除以零及用戶端 |

部分範例會共用輔助程式：兩個驗證範例使用相同的
權杖檢查。
請在步驟 2 執行這兩個路徑，以便測試共用程式碼以及
計算器。測試套件亦會編譯指定課程的 Python 程式碼片段，
並離線執行測試範例及 Toolkit 計算器。

## 協定及安全性檢查

探索功能會詢問伺服器支援哪些功能。用戶端會固定 `mode="2026-07-28"`,
傳送實際的 `server/discover` 及
`client.session.send_discover("2026-07-28")`，驗證 `DiscoverResult`，然後
採用它。在此 SDK 中， `session.discover()` 單獨使用時會傳回固定模式所安裝的合成
快取結果。自動採用舊版後備方式及合成結果，均不能證明支援新版協定。
。
其他測試會直接檢查訊息，包括結果類型、
結果能否重複使用、重複取得工具清單時是否維持相同
順序，以及不支援的版本是否會傳回 `-32022`.
測試會執行工具、資源及資源範本。這些
伺服器不提供提示。

HTTP 檢查要求 POST 請求帶有相符的版本/方法/名稱中繼資料，而且不帶有
舊版初始化、工作階段標頭或獨立 GET 串流。
授權測試會區分缺少或無效的憑證 (401)
與沒有權限執行該操作的憑證 (403)。測試亦會
檢查簽章、到期時間，以及權杖的簽發者和預期接收者。
MRTR 測試使用 [`mrtr_fixture.py`](../../../../../03-GettingStarted/tests/python/mrtr_fixture.py)一個僅供測試使用的
引導伺服器，取代已移除的 Sampling 範例。測試會執行
真實的 stdio 及 HTTP 呼叫、核准/拒絕/取消、竄改、到期、
變更引數、拒絕跨工具及跨呼叫者延續，以及
相同內容的重播。已驗證主體測試仍會使用驗證方案中的真實 JWT
驗證器。

## 限制

測試套件不會檢查真實模型提供者、登入或部署。
測試夾具會將記錄保存在記憶體中；重新啟動後資料便會遺失。
密封狀態不能防止相同內容的重播建立另一筆
記錄。正式環境中的變更操作需要持久化、綁定呼叫者的冪等性，以及
按操作進行授權。此測試夾具並非部署範例。

延伸閱讀： [官方 SDK 測試](https://py.sdk.modelcontextprotocol.io/get-started/testing/),
[MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/),
及 [授權](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## 檢查你是否理解

如果模型用戶端測試通過，它檢查的是哪條路徑？模擬模型
可以要求使用某項工具，並透過真實的 MCP 用戶端及
伺服器取得結果。測試並未使用你的實際提供者帳戶。

## 摘要及下一步

你可以使用本機檢查來測試工具、傳輸方式及授權，
而無需向提供者傳送資料。返回
[測試及除錯](../../08-testing/README.md) 一課，設計你自己的檢查。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->