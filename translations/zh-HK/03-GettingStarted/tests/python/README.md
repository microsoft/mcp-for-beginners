# 驗證模組 03 Python 範例

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 CPython **3.13.17** 及 MCP Python SDK **2.3.0**.

## 你將學到的內容

將這份可選的中級參考指南配合
[測試與除錯](../../08-testing/README.md).
使用；這部分包括在該課程估計的 45–90 分鐘內，不包括設定時間。
你會執行 Python 範例檢查，並分辨真正的 MCP 流量與
模擬的供應商回應。

## 先決條件

完成 [Python 第一個伺服器](../../01-first-server/solution/python/README.md)
並閱讀 [模組 02](../../../02-Security/README.md) ，然後再看授權
範例。如需重溫用戶端、工具及傳輸方式，請參閱
[核心概念](../../../01-CoreConcepts/README.md)。請在存放庫
根目錄中開始，並啟用「第一個伺服器」課程的虛擬環境。執行
`python --version` 以確認解譯器。

## 檢查的運作方式

一個 *fixture* 會準備測試，並在之後清理。這些 fixture 會在本機電腦啟動
伺服器，並產生臨時簽署金鑰。模型
供應商是模擬的；對 MCP 伺服器的請求則是真實的。你不需要
雲端帳戶或存取權杖。

## 執行測試套件

### 步驟 1：安裝測試套件

在已啟用的環境中，執行：

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
```

### 步驟 2：執行兩組測試

將兩個目錄傳給 pytest，以檢查範例及計算器：

```powershell
python -m pytest -q `
  -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning `
  03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

成功執行時，最後會顯示 pytest 的 `passed` 數量，而且沒有失敗項目。如
pytest 無法匯入套件，請使用 `python -m pip --version` 檢查
環境，然後重複步驟 1。如測試失敗，請在步驟 2 加上
`-x` 以便在首次失敗時停止並查看其名稱。

## 各範例根目錄的測試範圍

以下所有路徑均相對於 `03-GettingStarted`。如需了解權杖術語
(JWT 及用來驗證權杖的公開金鑰)，請參閱
[簡易驗證](../../11-simple-auth/README.md).
。MRTR 是指 [多輪往返請求][mrtr]：
伺服器可以向用戶端要求更多輸入。

[mrtr]: ../../../05-AdvancedTopics/mcp-protocol-features/README.md

| 範例根目錄 | 測試範圍 |
| --- | --- |
| `01-first-server/solution/python` | 探索、兩個工具及一個範本 |
| `02-client/solution/python` | 在其自身目錄以外啟動用戶端；透過 stdio 進行可選的程式碼查詢 |
| `03-llm-client/solution/python` | 傳回工具結果予模擬模型 |
| `05-stdio-server/solution/python` | 四個工具及無效引數 |
| `06-http-streaming/solution/python` | 進度、路由及 HTTP 標頭 |
| `10-advanced/code/python` | 工具定義、驗證及用戶端 |
| `11-simple-auth/code/basic/python` | 權杖驗證及 `mcp:read` |
| `11-simple-auth/code/jwt-lab/python` | 權杖簽署；沒有 MCP 伺服器 |
| `11-simple-auth/solution/python` | 權杖驗證及 `Admin.Write` |
| `16-foundry-toolbox/python` | 針對本機替身的 Bearer 標頭、工具清單及核准中繼資料；沒有 Azure |
| `samples/python` | 計算器工具、除以零及用戶端 |

部分範例會共用輔助程式：兩個驗證範例使用相同的
權杖檢查。
在步驟 2 執行兩個路徑，確保除
計算器外，也會測試共用程式碼。測試套件亦會編譯部分課程的 Python 程式碼片段，
並離線執行測試範例及 Toolkit 計算器。

## 協定及安全性檢查

探索會詢問伺服器支援甚麼。用戶端會固定 `mode="2026-07-28"`,
傳送真正的 `server/discover` 並使用
`client.session.send_discover("2026-07-28")`進行驗證 `DiscoverResult`，然後
採用它。在此 SDK 中， `session.discover()` 本身只會傳回固定模式安裝的合成
快取結果。自動舊版後備機制及合成結果都不能證明支援現代協定。
其他測試會直接檢查訊息。它們會檢查結果類型、
結果能否重用、重複的工具清單是否保持相同
次序，以及不支援的版本是否會傳回
。測試會執行工具、資源及資源範本。這些 `-32022`.
伺服器不提供提示。
HTTP 檢查要求 POST 請求附有相符的版本、

方法/名稱中繼資料，而且不得有/舊版初始化、工作階段標頭或獨立 GET 串流。
授權測試會區分缺少或無效的憑證
與沒有該操作權限的憑證 (401)
。它們亦會 (403)檢查簽署、到期時間，以及權杖的簽發者和預期接收者。
MRTR 測試使用
，這是僅供測試的 [`mrtr_fixture.py`](../../../../../03-GettingStarted/tests/python/mrtr_fixture.py)引導伺服器，取代已移除的 Sampling 範例。測試會執行
真正的 stdio 及 HTTP 呼叫、核准、
拒絕、/取消、竄改、到期、/參數變更、拒絕跨工具及跨呼叫者的延續，以及
相同內容的重播。已驗證主體測試仍會使用驗證解決方案中的真實 JWT
驗證器。
限制

## 測試套件不會檢查真實模型供應商、登入或部署。

測試 fixture 會將記錄保存在記憶體中；重新啟動會遺失資料。
密封狀態無法阻止相同內容的重播建立另一筆
記錄。正式環境的變更操作需要持久化、綁定呼叫者的冪等性，以及
每項操作的授權。此 fixture 並非部署範例。
延伸閱讀：

官方 SDK 測試 [MRTR](https://py.sdk.modelcontextprotocol.io/get-started/testing/),
[及](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/),
授權 [理解程度檢查](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## 如果模型用戶端測試通過，它檢查的是哪條路徑？模擬模型

可以要求使用工具，並透過真正的 MCP 用戶端及
伺服器接收結果。測試並未涵蓋你的正式供應商帳戶。
摘要及下一步

## 你可以使用本機檢查來測試工具、傳輸方式及授權

而無需向供應商傳送資料。返回
測試與除錯
[以設計你自己的檢查。](../../08-testing/README.md) 以設計你自己的檢查。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->