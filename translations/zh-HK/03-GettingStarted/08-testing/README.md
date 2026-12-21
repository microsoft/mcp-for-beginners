# 測試與除錯

本課程針對 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **預計時間:** 45–90 分鐘（不包括設定）。
**先決條件:** [Inspector](../13-mcp-inspector/README.md) 及安全性
學習路徑中 [所述的階段](../README.md#your-learning-path).

**學習歷程:**
[上一課：Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[下一課：部署](../09-deployment/README.md).

在開始測試 MCP 伺服器之前，請先了解可用的工具和除錯最佳做法。有效的測試可確保伺服器按預期運作，並助你迅速找出和解決問題。以下部分會介紹驗證 MCP 實作的建議方法。

## 概覽

本課程會介紹如何選擇合適的測試方法，以及最有效的測試工具。

已固定版本的 [上游閘道測試](../../.github/conformance/README.md) 現時會測試
兩種角色：37 個必要的伺服器情境，以及 32 個必要的 Python SDK 用戶端
情境，並包括負面控制和保留的線路證據。通過測試的
具基準感知能力的伺服器工作仍會回報已知失敗；這並不代表通過了乾淨的
一致性測試。用戶端閘道沒有失敗基準，而文件所述的
舊版模擬例外並非 7 月的線路證據。

## 學習目標

完成本課程後，你將能夠：

- 描述不同的測試方法。
- 使用不同工具有效地測試程式碼。


## 測試 MCP 伺服器

MCP 提供工具，助你測試和除錯伺服器：

- **MCP Inspector**: 一款命令列工具，可作為 CLI 工具或視覺化工具執行。
- <strong>手動測試</strong>: 你可以使用 curl 等工具發出網絡要求，但任何能夠執行 HTTP 的工具都可以。
- <strong>單元測試</strong>: 你可以使用偏好的測試框架，測試伺服器和用戶端的功能。

### 使用 MCP Inspector

Inspector 使用 Node.js 建置。 `npx` 命令可在套件尚未於本機提供時下載套件
；npm 可能會快取已下載的套件。

MCP [Inspector](https://github.com/modelcontextprotocol/inspector) 可助你：

- <strong>探索伺服器功能</strong>: 自動偵測可用的資源、工具和提示
- <strong>測試工具執行</strong>: 試用不同參數並即時查看回應
- <strong>查看伺服器中繼資料</strong>: 檢查伺服器資訊、結構描述和設定

建置 [TypeScript 第一個伺服器](../01-first-server/solution/typescript/README.md)
然後在其目錄中執行以下命令：

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

此命令會啟動 Inspector 和所選的本機伺服器。按照
顯示的連結前往網頁介面，選取現代通訊協定時代，然後
連線以檢查伺服器的工具、資源和提示。

以下圖片顯示 Inspector 0.10.2 在連線至本機伺服器之前的畫面；
目前的介面可能有所不同。

![較早期的 Inspector 畫面，顯示已中斷連線的 Node stdio 伺服器。](../../../../translated_images/zh-HK/connect.141db0b2bd05f096.webp)

你亦可以在 CLI 模式中執行此工具，這時需要加入 `--cli` 屬性。以下是以「CLI」模式執行工具並列出伺服器所有工具的範例：

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

如果你的 npm registry 找不到 Inspector 2.18.0，請參閱
[原始碼建置指示](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
以使用僅限 CLI 的替代方案。

### 手動測試

除了執行 inspector 工具測試伺服器功能外，另一個類似方法是執行可使用 HTTP 的用戶端，例如 curl。

現代 HTTP 要求彼此獨立，沒有初始化交握，也沒有
通訊協定工作階段 ID。啟動 [基本驗證 TypeScript 伺服器](../11-simple-auth/code/basic/typescript/README.md)
並在 `http://127.0.0.1:8000/mcp`設定 `MCP_TOKEN` 為在本機產生的
密碼，並在兩個 Shell 中都設定。以下 Bash 範例使用 curl；在 PowerShell 中，
請使用 `curl.exe` 及相應的環境變數語法。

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
亦會帶有快取中繼資料，例如 `ttlMs` 和 `cacheScope`。Inspector 和 SDK
的便利方法可能會正規化並移除這些欄位：驗證線路合約時，
請檢查原始回應。不支援的修訂版本會傳回錯誤
`-32022`。缺少認證資料會傳回 HTTP 401；遭拒的 Hosts 和 Origins
會傳回 403。此範例不會提供獨立的 GET 串流。

使用 [自動化 JS/TS 通訊協定測試套件](../tests/javascript/README.md) 以
在無需雲端認證資料的情況下，可重複地檢查這些合約。

### 單元測試

為工具和資源建立單元測試，確保它們按預期運作。以下是一些測試程式碼範例。
安裝 [共用的 Python 測試需求](../tests/python/README.md),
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

上述程式碼會執行以下操作：

- 使用 pytest 框架，讓你可以建立函式形式的測試，並使用 assert 陳述式。
- 建立一個帶有 `add` 工具的 MCP 伺服器。
- 使用 `assert` 陳述式檢查特定條件是否成立。

如需更多範例，請參閱 [Python SDK 清單方法測試](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

有了上述檔案，你就可以測試自己的伺服器，確保功能按預期建立。

所有主要 SDK 都有類似的測試部分，你可以按所選的執行環境作出調整。

### 三種工具，三個問題

某個工具顯示綠色結果，並不代表回答了另一個工具提出的問題：

| 證據 | 可回答的問題 | 無法證明的事項 |
| --- | --- | --- |
| 在 Inspector 2.18.0 中成功呼叫 | 此用戶端能否連線至此伺服器，並成功取得一次結果？ | 執行的是哪個通訊協定修訂版本，或伺服器如何處理無效輸入 |
| 還原套件 | 固定版本的 SDK 是否已安裝？ | 程式碼使用現代 API 或進行版本協商 `2026-07-28` |
| 通過上游一致性測試情境 | 伺服器是否符合某項指定的規格要求？ | 你的工具是否正確，或你未執行的情境是否通過 |

此存放庫會在 CI 中執行已固定版本的上游一致性閘道測試。
[一致性閘道指南](../../.github/conformance/README.md) 列明確切的
套件版本、提交版本和情境，並包含一個必須令工作失敗的刻意損壞
伺服器。你可以此作為自己 CI 的範例：固定測試套件的版本、記錄執行了哪些情境，並保留一個負面測試裝置。
套件，記錄執行了哪些情境，並保留一個負面測試裝置。

## 檢查你是否理解

為甚麼要測試無效的工具引數？這可以檢查無效輸入會否產生
錯誤，而不是被誤認為成功結果。

## 摘要

使用 Inspector 進行互動式探索，以原始 HTTP 查看線路詳細資料，並
以自動化測試重複執行檢查。

## 範例 

- [Java 計算機](../samples/java/calculator/README.md)
- [.NET 計算機](../samples/csharp/README.md)
- [JavaScript 計算機](../samples/javascript/README.md)
- [TypeScript 計算機](../samples/typescript/README.md)
- [Python 計算機](../samples/python/README.md)

## 其他資源

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## 下一步

- 下一課： [部署](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->