# 測試與偵錯

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **預計時間:** 45–90 分鐘，不含環境設定。
**先修課程:** [Inspector](../13-mcp-inspector/README.md) 與安全性
階段中所述 [學習路徑](../README.md#your-learning-path).

**學習歷程:**
[上一課：Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[下一課：部署](../09-deployment/README.md).

在開始測試 MCP 伺服器之前，請先了解可用的工具以及偵錯的最佳做法。有效的測試可確保伺服器如預期運作，並協助您快速找出及解決問題。以下章節將說明驗證 MCP 實作的建議做法。

## 概觀

本課程將介紹如何選擇合適的測試方法，以及最有效的測試工具。

固定版本的上游關卡 [固定版本的上游關卡](../../.github/conformance/README.md) 現在會測試
兩種角色：37 個必要的伺服器情境，以及 32 個必要的 Python SDK 用戶端
情境，並包含負向控制項和保留的線路證據。通過基準感知伺服器工作
仍會回報已知失敗；這不代表通過乾淨的
相容性測試。用戶端關卡沒有失敗基準，其文件所述的
舊版 mock 例外也不屬於 7 月的線路證據。

## 學習目標

完成本課程後，您將能夠：

- 說明各種測試方法。
- 使用不同工具有效地測試程式碼。


## 測試 MCP 伺服器

MCP 提供工具，協助您測試及偵錯伺服器：

- **MCP Inspector**: 可同時以 CLI 工具和視覺化工具執行的命令列工具。
- <strong>手動測試</strong>: 您可以使用 curl 等工具傳送網路要求，但任何能夠執行 HTTP 的工具都可以。
- <strong>單元測試</strong>: 您可以使用偏好的測試架構，測試伺服器和用戶端的功能。

### 使用 MCP Inspector

Inspector 是以 Node.js 建置。 `npx` 命令可下載套件
如果該套件尚未在本機提供；npm 可能會快取下載的套件。

此工具 [MCP Inspector](https://github.com/modelcontextprotocol/inspector) 可協助您：

- <strong>探索伺服器功能</strong>: 自動偵測可用的資源、工具和提示
- <strong>測試工具執行</strong>: 嘗試不同參數，並即時查看回應
- <strong>檢視伺服器中繼資料</strong>: 檢查伺服器資訊、結構描述和設定

建置 [TypeScript first server](../01-first-server/solution/typescript/README.md)
並在其目錄中執行以下命令：

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

此命令會啟動 Inspector 和所選的本機伺服器。請依照
顯示的連結前往網頁介面，選取現代通訊協定時代，然後
連線以檢查伺服器的工具、資源和提示。

下圖顯示 Inspector 0.10.2 在連線至本機伺服器之前的畫面；
目前的介面可能有所不同。

![較早版本的 Inspector，顯示已中斷連線的 Node stdio 伺服器。](../../../../translated_images/zh-TW/connect.141db0b2bd05f096.webp)

您也可以在 CLI 模式中執行此工具，此時要加上 `--cli` 屬性。以下是以「CLI」模式執行工具並列出伺服器所有工具的範例：

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

如果您的 npm 登錄找不到 Inspector 2.18.0，請參閱
[從原始碼建置的指示](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
以使用僅限 CLI 的替代方案。

### 手動測試

除了執行 Inspector 工具來測試伺服器功能之外，另一種類似的方法是執行可使用 HTTP 的用戶端，例如 curl。

現代 HTTP 要求彼此獨立。沒有初始化交握，也沒有
通訊協定工作階段 ID。啟動 [基本驗證 TypeScript 伺服器](../11-simple-auth/code/basic/typescript/README.md)
時， `http://127.0.0.1:8000/mcp`請設定 `MCP_TOKEN` 為在本機產生的
密鑰，並在兩個殼層中都設定。以下 Bash 範例使用 curl；在 PowerShell 中，
請使用 `curl.exe` 以及相應的環境變數語法。

```bash
# Discovery, including the mandatory per-request metadata.
curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: server/discover" \
  -d '{"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/list" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/call" \
  -H "Mcp-Name: get-current-time" \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get-current-time","arguments":{},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'
```

成功的線路結果會包含 `resultType: "complete"`。探索和清單
也會帶有快取中繼資料，例如 `ttlMs` 和 `cacheScope`。Inspector 和 SDK
的便利方法可能會正規化並移除這些欄位：驗證線路合約時，
請檢查原始回應。不支援的修訂版會傳回錯誤
`-32022`。缺少憑證時會傳回 HTTP 401；遭拒的 Hosts 和 Origins
則會傳回 403。此範例不會公開獨立的 GET 串流。

使用 [自動化 JS/TS 通訊協定測試套件](../tests/javascript/README.md) 即可
在沒有雲端憑證的情況下，可重複地檢查這些合約。

### 單元測試

為工具和資源建立單元測試，確保其如預期運作。以下是一些測試程式碼範例。
安裝 [共用的 Python 測試需求套件](../tests/python/README.md),
將此範例儲存為 `test_example.py`，並在相同環境中執行：

```sh
python -m pytest -q test_example.py
```

成功執行後會回報一項測試。

```python
from mcp.types import DiscoverResult
import pytest
from mcp import Client
from mcp.server import MCPServer

@pytest.fixture
def anyio_backend():
    return "asyncio"

@pytest.mark.anyio
async def test_modern_tools():
    server = MCPServer("test")

    @server.tool()
    def add(a: int, b: int) -> int:
        return a + b

    async with Client(server, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        assert "2026-07-28" in discovery.supported_versions
        first = await client.list_tools()
        second = await client.list_tools()
        assert [tool.name for tool in first.tools] == ["add"]
        assert first.model_dump() == second.model_dump()
        result = await client.call_tool("add", {"a": 2, "b": 3})
        assert not result.is_error
        assert result.structured_content == {"result": 5}
        assert (await client.call_tool("add", {"a": "invalid", "b": 3})).is_error
```

上述程式碼執行以下工作：

- 運用 pytest 架構，讓您能以函式建立測試並使用 assert 陳述式。
- 建立一個含有 `add` 工具的 MCP 伺服器。
- 使用 `assert` 陳述式檢查特定條件是否成立。

如需更多範例，請參閱 [Python SDK 清單方法測試](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

有了上述檔案，您便可測試自己的伺服器，確認其功能是否如預期建立。

所有主要 SDK 都有類似的測試章節，因此您可以依所選的執行環境調整。

### 三種工具，三個問題

某個工具回報成功，並不代表回答了其他工具要回答的問題：

| 證據 | 能回答的問題 | 無法證明的事項 |
| --- | --- | --- |
| 在 Inspector 2.18.0 中成功呼叫 | 這個用戶端能否連線至此伺服器並成功取得一次結果？ | 執行的是哪個通訊協定修訂版，或伺服器如何處理無效輸入 |
| 套件還原 | 是否已安裝固定版本的 SDK？ | 程式碼使用現代 API，或進行協商 `2026-07-28` |
| 通過的上游相容性測試情境 | 伺服器是否符合某項指定的規格要求？ | 您的工具是否正確，或未執行的情境是否通過 |

此存放庫會在 CI 中執行固定版本的上游相容性測試關卡。
[相容性測試關卡指南](../../.github/conformance/README.md) 列出確切的
套件版本、提交和情境，並包含一個刻意設計有錯誤的
伺服器，該伺服器必須讓工作失敗。請以此為範本建置自己的 CI：固定
測試套件版本、記錄執行了哪些情境，並保留一個負向測試樣本。

## 確認您的理解

為什麼要測試無效的工具引數？這能確認無效輸入會產生
錯誤，而不會被誤認為成功的結果。

## 摘要

使用 Inspector 進行互動式探索、使用原始 HTTP 檢視線路細節，並使用
自動化測試進行可重複的檢查。

## 範例 

- [Java 計算機](../samples/java/calculator/README.md)
- [.NET 計算機](../samples/csharp/README.md)
- [JavaScript 計算機](../samples/javascript/README.md)
- [TypeScript 計算機](../samples/typescript/README.md)
- [Python 計算機](../samples/python/README.md)

## 其他資源

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## 接下來

- 下一課： [部署](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->