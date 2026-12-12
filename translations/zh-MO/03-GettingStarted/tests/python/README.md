# 驗證 Module 03 Python 範例

本課程針對 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 CPython **3.13.17** 及 MCP Python SDK。 **2.3.0**.

## 你將學到的內容

將這份可選的進階參考資料與
[測試及偵錯](../../08-testing/README.md).
一課配合使用；此課程估計需時 45–90 分鐘，不包括設定時間。
你將執行 Python 範例檢查，並分辨真正的 MCP 流量與
模擬的提供者回應。

## 先備條件

完成 [Python 第一個伺服器](../../01-first-server/solution/python/README.md)
並閱讀 [Module 02](../../../02-Security/README.md) ，然後再閱讀授權
範例。如要重溫用戶端、工具及傳輸方式，請參閱
[核心概念](../../../01-CoreConcepts/README.md)。請在存放庫
根目錄開始，並啟用第一個伺服器課程所用的虛擬環境。執行
`python --version` 以確認直譯器。

## 檢查的運作方式

一個 *fixture* 會準備測試，並在測試後清理。這些 fixture 會在本機
啟動伺服器，並產生臨時簽署金鑰。模型
提供者是模擬的；對 MCP 伺服器的請求則是真實的。你不需要
雲端帳戶或存取權杖。

## 執行測試套件

### 步驟 1：安裝測試套件

在已啟用的環境中執行：

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
```

### 步驟 2：執行兩組測試

將兩個目錄都傳給 pytest，以檢查範例及計算機：

```powershell
python -m pytest -q `
  -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning `
  03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

成功執行時，pytest 最後會顯示 `passed` 計數，且沒有失敗項目。如果
pytest 無法匯入套件，請使用 `python -m pip --version` 檢查
環境，然後重複步驟 1。如果測試失敗，請在步驟 2 中加入
`-x` ，讓測試在首次失敗時停止，並顯示失敗項目的名稱。

## 各範例根目錄涵蓋的內容

以下所有路徑均相對於 `03-GettingStarted`。如要了解權杖術語，請參閱
(JWT 及用於驗證它的公開金鑰)，請參閱
[簡單驗證](../../11-simple-auth/README.md).
MRTR 是指 [多輪往返請求][mrtr]：
伺服器可以向用戶端要求更多輸入。

[mrtr]: ../../../05-AdvancedTopics/mcp-protocol-features/README.md

| 範例根目錄 | 涵蓋內容 |
| --- | --- |
| `01-first-server/solution/python` | 服務探索、兩個工具及一個範本 |
| `02-client/solution/python` | 在其目錄以外啟動的用戶端；可選用 stdio 進行程式碼查找 |
| `03-llm-client/solution/python` | 將工具結果傳回模擬模型 |
| `05-stdio-server/solution/python` | 四個工具及無效引數 |
| `06-http-streaming/solution/python` | 進度、路由及 HTTP 標頭 |
| `10-advanced/code/python` | 工具定義、驗證及用戶端 |
| `11-simple-auth/code/basic/python` | 權杖驗證及 `mcp:read` |
| `11-simple-auth/code/jwt-lab/python` | 權杖簽署；沒有 MCP 伺服器 |
| `11-simple-auth/solution/python` | 權杖驗證及 `Admin.Write` |
| `16-foundry-toolbox/python` | 針對本機替身的 Bearer 標頭、工具清單及核准中繼資料；沒有 Azure |
| `samples/python` | 計算機工具、除以零及用戶端 |

部分範例會共用輔助程式：兩個驗證範例使用相同的
權杖檢查。
請在步驟 2 中執行兩個路徑，以便測試共用程式碼及
計算機。測試套件亦會編譯所選課程的 Python 程式碼片段，
並離線執行測試範例及 Toolkit 計算機。

## 通訊協定及安全檢查

服務探索會向伺服器查詢其支援的功能。用戶端會固定 `mode="2026-07-28"`,
並傳送實際的 `server/discover` ，使用
`client.session.send_discover("2026-07-28")`進行驗證，並 `DiscoverResult`，然後
採用它。在此 SDK 中， `session.discover()` 單獨使用時，會傳回固定模式所安裝的合成
快取結果。自動舊版後備機制及
合成結果均不能證明支援新版通訊協定。
其他測試會直接檢查訊息。它們會檢查結果類型、
結果能否重用、重複列出的工具清單是否保持相同
順序，以及不支援的版本是否會傳回 `-32022`.
測試會測試工具、資源及資源範本。這些
伺服器不提供提示。

HTTP 檢查要求 POST 請求附有相符的版本、/方法、/名稱中繼資料，且不包含
舊版初始化、工作階段標頭或獨立 GET 串流。
授權測試會區分缺少或無效的認證資料， (401)
與沒有執行該操作權限的認證資料 (403)。它們亦會
檢查簽章、到期時間，以及權杖的簽發者和預期接收者。
MRTR 測試使用 [`mrtr_fixture.py`](../../../../../03-GettingStarted/tests/python/mrtr_fixture.py)一個僅供測試使用的
徵詢伺服器，以取代已移除的 Sampling 範例。測試會涵蓋
真實的 stdio 及 HTTP 呼叫、核准/拒絕/取消、竄改、到期、
引數變更、拒絕跨工具及跨呼叫者繼續操作，並
拒絕相同內容的重播。已驗證主體測試仍會使用驗證解決方案中的真實 JWT
驗證器。

## 限制

此測試套件不會檢查真實的模型提供者、登入或部署。
測試 fixture 會將記錄保存在記憶體中；重新啟動後資料便會遺失。
封存狀態無法阻止相同內容的重播建立另一筆
記錄。正式環境中的變更需要持久化、與呼叫者綁定的冪等性，以及
按操作進行授權。此 fixture 並非部署範例。

延伸閱讀： [官方 SDK 測試](https://py.sdk.modelcontextprotocol.io/get-started/testing/),
[MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/),
及 [授權](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## 檢查你的理解

如果模型用戶端測試通過，它檢查的是哪條路徑？模擬模型
可以要求使用某個工具，並透過真實的 MCP 用戶端及
伺服器接收結果。它並未測試你的正式提供者帳戶。

## 總結及下一步

你可以使用本機檢查來測試工具、傳輸方式及授權，
而無須向提供者傳送資料。請返回
[測試及偵錯](../../08-testing/README.md) ，設計你自己的檢查。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->