# 測試與偵錯

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **預估時間:** 45–90 分鐘，不含設定時間。
**先修課程:** [Inspector](../13-mcp-inspector/README.md) 以及安全性
階段中所述，該階段位於 [學習路徑](../README.md#your-learning-path).

**學習歷程:**
[上一課：Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[下一課：部署](../09-deployment/README.md).

在開始測試 MCP 伺服器之前，請先了解可用的工具與偵錯最佳做法。有效的測試可確保伺服器如預期運作，並協助您快速找出和解決問題。以下章節將說明驗證 MCP 實作的建議方法。

## 概觀

本課程將介紹如何選擇合適的測試方法，以及最有效的測試工具。

已釘選的上游閘道 [上游閘道](../../.github/conformance/README.md) 目前會測試
兩種角色：37 個必要的伺服器情境，以及 32 個必要的 Python SDK 用戶端
情境，並包含負向控制和保留的線路證據。通過
具備基準感知能力的伺服器工作仍會回報已知的失敗；這不代表通過
一致性測試。用戶端閘道沒有失敗基準，其文件所述的
舊版 mock 例外也不屬於七月的線路證據。

## 學習目標

完成本課程後，您將能夠：

- 說明各種測試方法。
- 使用不同工具有效測試程式碼。


## 測試 MCP 伺服器

MCP 提供可用來測試及偵錯伺服器的工具：

- **MCP Inspector**: 可作為命令列工具或視覺化工具執行的命令列工具。
- <strong>手動測試</strong>: 您可以使用 curl 等工具執行 Web 請求，但任何能夠執行 HTTP 的工具都可以。
- <strong>單元測試</strong>: 您可以使用偏好的測試架構，測試伺服器和用戶端的功能。

### 使用 MCP Inspector

Inspector 是以 Node.js 建置。 `npx` 指令可以下載套件
若套件尚未在本機提供；npm 可能會快取下載的套件。

MCP Inspector [MCP Inspector](https://github.com/modelcontextprotocol/inspector) 可協助您：

- <strong>探索伺服器功能</strong>: 自動偵測可用的資源、工具和提示
- <strong>測試工具執行</strong>: 嘗試不同參數並即時查看回應
- <strong>檢視伺服器中繼資料</strong>: 檢查伺服器資訊、結構描述和設定

建置 [TypeScript 第一個伺服器](../01-first-server/solution/typescript/README.md)
並在其目錄中執行下列指令：

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

此指令會啟動 Inspector 和選取的本機伺服器。請依照
顯示的連結前往 Web 介面，選取現代通訊協定時代，然後
連線以檢查伺服器的工具、資源和提示。

下圖顯示 Inspector 0.10.2 在連線至本機伺服器之前的畫面；
目前的介面可能有所不同。

![較早版本的 Inspector，顯示已中斷連線的 Node stdio 伺服器。](../../../../translated_images/zh-TW/connect.141db0b2bd05f096.webp)

您也可以在 CLI 模式中執行此工具，此時需加入 `--cli` 屬性。以下是以「CLI」模式執行工具並列出伺服器上所有工具的範例：

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

如果 npm 登錄檔找不到 Inspector 2.18.0，請使用
[從原始碼建置的指示](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
作為僅限 CLI 的替代方案。

### 手動測試

除了執行 Inspector 工具來測試伺服器功能外，另一種相似的方法是執行可使用 HTTP 的用戶端，例如 curl。

現代 HTTP 請求彼此獨立。沒有初始化交握，也沒有
通訊協定工作階段 ID。啟動 [基本驗證 TypeScript 伺服器](../11-simple-auth/code/basic/typescript/README.md)
並於 `http://127.0.0.1:8000/mcp`設定 `MCP_TOKEN` 為在本機產生的
密碼；兩個殼層都要設定。以下 Bash 範例使用 curl；在 PowerShell 中，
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
的便利方法可能會將這些欄位正規化並移除：驗證線路合約時，
請檢查原始回應。不支援的修訂版本會回傳錯誤
`-32022`。缺少認證資料會回傳 HTTP 401；遭拒的 Hosts 和 Origins
會回傳 403。此範例不會公開獨立的 GET 串流。

使用 [自動化 JS/TS 通訊協定套件](../tests/javascript/README.md) 以
在無需雲端認證的情況下，可重現地檢查這些合約。

### 單元測試

為工具和資源建立單元測試，確保它們如預期運作。以下是測試程式碼範例。
安裝 [共用的 Python 測試需求](../tests/python/README.md),
將此範例儲存為 `test_example.py`，並在相同環境中執行：

```sh
python -m pytest -q test_example.py
```

通過的執行結果會回報一項測試。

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

- 運用 pytest 架構，讓您可以將測試建立為函式並使用 assert 陳述式。
- 建立一個包含 `add` 工具的 MCP 伺服器。
- 使用 `assert` 陳述式檢查特定條件是否成立。

如需更多範例，請參閱 [Python SDK 清單方法測試](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

有了上述檔案，您可以測試自己的伺服器，確保功能依預期建立。

所有主要 SDK 都有類似的測試章節，因此您可以依所選的執行階段進行調整。

### 三種工具，三個問題

某個工具的結果顯示成功，並不代表它回答了其他工具所要檢查的問題：

| 證據 | 可回答的問題 | 無法證明的事項 |
| --- | --- | --- |
| 在 Inspector 2.18.0 中成功呼叫 | 此用戶端能否連線至此伺服器並成功取得一次結果？ | 執行的是哪個通訊協定修訂版本，或伺服器如何處理無效輸入 |
| 套件還原 | 是否已安裝釘選的 SDK 版本？ | 程式碼使用現代 API 或進行協商 `2026-07-28` |
| 上游一致性測試情境通過 | 伺服器是否符合某項指定的規格要求？ | 您的工具是否正確，或未執行的情境是否通過 |

此儲存庫會在 CI 中執行釘選的上游一致性閘道。
[一致性閘道指南](../../.github/conformance/README.md) 列出確切的
套件版本、提交和情境，並包含一個必須讓工作失敗的刻意損壞伺服器。
請以此為範本設定自己的 CI：釘選測試套件、記錄執行了哪些情境，並保留一個負向測試項目。
作為範本：釘選測試套件、記錄執行的情境，並保留一個負向測試項目。

## 確認您的理解

為什麼要測試無效的工具引數？這可確認無效輸入會產生
錯誤，而不會被誤認為成功的結果。

## 摘要

使用 Inspector 進行互動式探索、使用原始 HTTP 檢視線路細節，並使用
自動化測試執行可重複的檢查。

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