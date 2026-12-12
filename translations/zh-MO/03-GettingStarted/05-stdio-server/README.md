# 使用 stdio 傳輸的 MCP 伺服器

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 初級。 **預計時間:** 45–90 分鐘，不包括設定時間。
**先修課程:** [你的第一個伺服器](../01-first-server/README.md).

**學習路線:** [上一課：VS Code](../04-vscode/README.md) |
[下一課：Streamable HTTP](../06-http-streaming/README.md).

在用戶端啟動本機伺服器程序時，請使用 **stdio** 。如伺服器獨立託管，請使用
**Streamable HTTP** ，並設定驗證
及 HTTP 安全控制。兩種傳輸方式都不是在所有情況下更安全
或更快；請按部署邊界選擇。

stdio 傳輸會透過子程序的標準輸入和標準輸出傳送 MCP 訊息。
已棄用舊版 HTTP+SSE 傳輸；但這並不代表
目前 Streamable HTTP 中的 SSE 回應格式也已棄用。

## 概覽

本課程涵蓋如何使用 stdio 傳輸建立及使用 MCP 伺服器。

## 學習目標

完成本課程後，你將能夠：

- 使用 stdio 傳輸建立 MCP 伺服器。
- 使用 Inspector 偵錯 MCP 伺服器。
- 使用 Visual Studio Code 連接及使用 MCP 伺服器。
- 為由用戶端管理的本機程序選用 stdio，為託管伺服器選用 HTTP。


## stdio 傳輸的運作方式

stdio 傳輸是 MCP Specification 中兩種標準傳輸方式之一
`2026-07-28`。其運作方式如下：

- <strong>簡單通訊</strong>: 伺服器從標準輸入讀取 JSON-RPC 訊息 (`stdin`) 並將訊息傳送至標準輸出 (`stdout`).
- <strong>以程序為基礎</strong>: 用戶端會將 MCP 伺服器作為子程序啟動。
- <strong>訊息格式</strong>: 訊息是以換行符號分隔的獨立 JSON-RPC 請求、通知或回應。
- <strong>記錄</strong>: 伺服器可以將 UTF-8 字串寫入標準錯誤 (`stderr`) 以作記錄用途。

### 主要要求：
- 訊息必須以換行符號分隔，且不得包含內嵌換行符號
- 伺服器不得寫入任何非有效 MCP 訊息的內容至 `stdout` 。
- 用戶端不得寫入任何非有效 MCP 訊息的內容至伺服器的 `stdin` 。

### TypeScript

這個 [TypeScript 範例](#typescript-stdio-server-example) 使用現代的
服務入口，而非舊版握手連線。

### Python

這個 [Python 實作練習](#step-1-create-a-basic-stdio-server) 會建立一個 `MCPServer`
(，並在 SDK 1.x 中使用裝飾器註冊工具 `FastMCP` 。)，然後啟動
stdio 傳輸。 `server.run(transport="stdio")`.

### .NET

這段程式碼設定了傳輸方式；下方的完整範例亦會
定義 `Tools` 類別。

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;

var builder = Host.CreateApplicationBuilder(args);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

// The console logger writes to stdout by default; stdout carries the JSON-RPC
// messages, so send all log output to stderr instead
builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

var app = builder.Build();
await app.RunAsync();
```

與使用舊版 HTTP+SSE 傳輸的伺服器不同，stdio 伺服器：

- 毋須設定網頁伺服器或 HTTP 端點
- 由用戶端以子程序方式啟動
- 透過 stdin/及 stdout 資料流通訊
- 實作及偵錯都較簡單

## 練習：建立 stdio 伺服器

要建立伺服器，我們需要留意兩件事：

- 用戶端會以子程序方式啟動伺服器，並透過 stdin 與其通訊/及 stdout，因此不需要網頁伺服器或 HTTP 端點。
- stdout 專用於 JSON-RPC 訊息，因此所有記錄都必須寫入 stderr。

## 實驗：建立簡單的 MCP stdio 伺服器

在本實驗中，建立一個本機 stdio 伺服器，並加入 MCP 用戶端可呼叫的工具。

### 先決條件

- Python 3.10 或更新版本
- MCP Python SDK： `pip install "mcp[cli]>=2.3.0,<3"`
- 具備非同步程式設計的基本認識

## 與已棄用的 SSE 方式相比有何主要分別

此處所指的已棄用方式是舊版 HTTP+SSE 傳輸，而非
Streamable HTTP 使用的 SSE 回應格式。

**stdio 傳輸 (目前的標準):**

- 簡單的子程序模型：用戶端會將伺服器作為子程序啟動
- 透過 stdin/及 stdout 使用 JSON-RPC 訊息通訊
- 無須設定 HTTP 伺服器
- 本機伺服器程序不需要網絡接聽器
- 更容易偵錯及開發

**HTTP+SSE 傳輸** (自
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- 起已棄用
- 需要設有 SSE 端點的 HTTP 伺服器
- 需要較複雜的網頁伺服器基礎設施設定
- 現已由 Streamable HTTP 取代，用於網頁情境

### 使用 stdio 傳輸建立伺服器

要建立 stdio 伺服器，我們需要：

1. <strong>匯入所需的程式庫</strong> - 我們需要 MCP 伺服器元件及 stdio 傳輸
2. <strong>建立伺服器實例</strong> - 定義伺服器及其功能
3. <strong>定義工具</strong> - 加入我們想要提供的功能
4. <strong>設定傳輸方式</strong> - 設定 stdio 通訊
5. <strong>執行伺服器</strong> - 啟動伺服器並處理訊息

讓我們逐步建構：

### 步驟 1：建立基本的 stdio 伺服器

```python
import logging

from mcp.server import MCPServer

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create the server
server = MCPServer("example-stdio-server")

@server.tool()
def get_greeting(name: str) -> str:
    """Generate a personalized greeting"""
    return f"Hello, {name}! Welcome to MCP stdio server."

if __name__ == "__main__":
    # Run the server over the stdio transport
    server.run(transport="stdio")
```

### 步驟 2：加入更多工具

在 `server.py` 之前加入這些函式，並放在 `if __name__ == "__main__"`
區塊之前。否則伺服器會在函式註冊前啟動。

```python
@server.tool()
def calculate_sum(a: int, b: int) -> int:
    """Calculate the sum of two numbers"""
    return a + b

@server.tool()
def calculate_product(a: int, b: int) -> int:
    """Calculate the product of two numbers"""
    return a * b

@server.tool()
def get_server_info() -> dict:
    """Get information about this MCP server"""
    return {
        "server_name": "example-stdio-server",
        "version": "1.0.0",
        "transport": "stdio",
        "capabilities": ["tools"]
    }
```

### 步驟 3：執行伺服器

將程式碼儲存為 `server.py` ，然後在命令列執行：

```bash
python server.py
```

伺服器會啟動並等候從 stdin 接收輸入。它會使用 stdio 傳輸透過 JSON-RPC 訊息進行通訊。

### 步驟 4：使用 Inspector 測試

你可以使用 MCP Inspector 測試伺服器：

1. 啟動 Inspector： `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. 選擇 <strong>現代</strong> 協定時期，然後連線至伺服器
3. 測試你建立的工具

## 偵錯你的 stdio 伺服器

### 使用 MCP Inspector

MCP Inspector 是偵錯及測試 MCP 伺服器的實用工具。以下說明如何用它測試 stdio 伺服器：

1. **執行 Inspector**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. <strong>選擇現代協定模式並連線</strong>, 然後測試伺服器：
   - 檢視伺服器功能
   - 使用不同參數測試工具
   - 監察 JSON-RPC 訊息
   - 偵錯連線問題

如果你的 npm 登錄檔沒有提供 Inspector 2.18.0，請參閱
[CLI 原始碼建置替代方案](../13-mcp-inspector/README.md#installation).

### 使用 VS Code

Inspector 會啟動自己的伺服器程序。VS Code 的個別偵錯啟動會
啟動另一個程序，因此其中的中斷點不會觸發 Inspector 所啟動伺服器的
中斷點。請使用 stderr 記錄，或附加偵錯工具至用戶端啟動的
程序。

### 常見偵錯提示

- 使用 `stderr` 作記錄用途；切勿寫入 `stdout` ，因為該位置專用於 MCP 訊息
- 確保所有 JSON-RPC 訊息均以換行符號分隔
- 先使用簡單工具進行測試，再加入複雜功能
- 使用 Inspector 確認訊息格式

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## 將 stdio 伺服器連接至 Claude Desktop

建立 MCP stdio 伺服器後，只要 Claude Desktop 的 MCP 用戶端支援伺服器的協定版本，
便可將其作為獨立主機連接。
如要在 VS Code 中使用 Copilot，請參閱
[VS Code 課程](../04-vscode/README.md) 。

### 設定

1. **新增 MCP 伺服器項目** 至 `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) 或 `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac)。如果檔案不存在，請建立檔案，並保留現有項目。
   將範例路徑替換為伺服器的絕對路徑：

   ```json
   {
     "mcpServers": {
       "example-stdio-server": {
         "command": "python",
         "args": ["path/to/your/server.py"]
       }
     }
   }
   ```

   將 `command` 設定為安裝了伺服器相依項目的環境中的 Python 可執行檔。
   在 Windows 路徑中，請跳脫反斜線
   ，使其成為 `\\` JSON 格式。

2. **重新啟動 Claude**: 關閉並重新開啟 Claude，以載入新的伺服器設定。

3. <strong>測試連線</strong>: 與 Claude 開始對話，並嘗試使用伺服器的工具：
   - 「你可以使用問候工具向我問好嗎？」
   - 「計算 15 和 27 的總和」
   - 「伺服器資訊是甚麼？」

### TypeScript stdio 伺服器範例

已提交至程式碼庫的 [TypeScript 解決方案](solution/typescript/README.md) 實作了這四個工具。以下是完整的入口點：

```typescript
#!/usr/bin/env node
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "example-stdio-server", version: "1.0.0" });
  const numbers = z.object({
    a: z.number().describe("First number"),
    b: z.number().describe("Second number"),
  });
  server.registerTool("add", { description: "Add two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} + ${b} = ${a + b}` }] }));
  server.registerTool("multiply", { description: "Multiply two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} * ${b} = ${a * b}` }] }));
  server.registerTool("get_greeting", {
    description: "Generate a personalized greeting",
    inputSchema: z.object({ name: z.string() }),
  }, async ({ name }) => ({
    content: [{ type: "text", text: `Hello, ${name}! Welcome to the MCP stdio server.` }],
  }));
  server.registerTool("get_server_info", { description: "Get information about this server" }, async () => ({
    content: [{ type: "text", text: JSON.stringify({
      server_name: "example-stdio-server",
      version: "1.0.0",
      transport: "stdio",
      protocol: "2026-07-28",
    }) }],
  }));
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
console.error("MCP server serving modern stdio (2026-07-28)");
```

### .NET stdio 伺服器範例

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);

builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

var app = builder.Build();
await app.RunAsync();

[McpServerToolType]
public class Tools
{
    [McpServerTool, Description("Get a personalized greeting")]
    public string GetGreeting(string name)
    {
        return $"Hello, {name}! Welcome to MCP stdio server.";
    }

    [McpServerTool, Description("Calculate the sum of two numbers")]
    public int CalculateSum(int a, int b)
    {
        return a + b;
    }
}
```

## 總結

在本課程更新版中，你學會了如何：

- 使用目前的 **stdio 傳輸建立本機 MCP 伺服器**
- 區分已棄用的 HTTP+SSE 傳輸、stdio 及 Streamable HTTP
- 建立 MCP 用戶端可呼叫的工具
- 使用 MCP Inspector 偵錯伺服器
- 將 stdio 伺服器整合至 VS Code 和 Claude

stdio 可避免本機子程序開啟 HTTP 接聽器，但並不能
取代授權、安全的工具設計，或用於遠端部署的現代 HTTP 傳輸。
。


## 練習：測試你的 stdio 伺服器

現在你已建立 stdio 伺服器，讓我們測試它是否正常運作。

### 先決條件

1. 備有 Node.js 和 npm，以便使用 Inspector 2.18.0。
2. 將伺服器程式碼儲存為 `server.py`.

### 使用 Inspector 測試

1. **啟動 Inspector 及你的伺服器**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. <strong>開啟網頁介面</strong>, 選擇現代協定模式，然後連線。

3. <strong>測試工具</strong>: 
   - 使用不同名稱測試 `get_greeting` 工具
   - 測試 `calculate_sum` 工具，並使用不同數字
   - 呼叫 `get_server_info` 工具以查看伺服器中繼資料

4. <strong>監察通訊</strong>: Inspector 會顯示用戶端與伺服器之間交換的 JSON-RPC 訊息。

### 你應該會看到

伺服器成功啟動後，你應該會看到：
- Inspector 中列出的伺服器功能
- 可供測試的工具
- 成功交換 JSON-RPC 訊息
- 介面中顯示的工具回應

### 常見問題及解決方法

**伺服器無法啟動:**
- 檢查是否已安裝所有相依項目： `pip install "mcp[cli]>=2.3.0,<3"`
- 確認 Python 語法及縮排正確
- 查看主控台中的錯誤訊息

**沒有顯示工具:**
- 確認是否有 `@server.tool()` 裝飾器
- 檢查工具函式是否在 `main()`
- 之前定義，並確認伺服器已正確設定

**連線問題:**
- 確保伺服器正確使用 stdio 傳輸
- 檢查是否有其他程序造成干擾
- 確認 Inspector 指令語法正確

## 作業

在伺服器中加入本機工具，並使用多個輸入進行測試。如果你
選擇呼叫外部 API，請避免傳送敏感資料，並將其
回應視為不可信資料。
## 解答

[解答](./solution/README.md) 以下是一個可正常運作的程式碼解決方案。

## 重點摘要

本章的重點如下：

- stdio 傳輸是本機 MCP 伺服器的建議機制。
- stdio 傳輸透過標準輸入及輸出資料流，讓 MCP 伺服器與用戶端無縫通訊。
- 你可以使用 Inspector 和 Visual Studio Code 直接連接及使用 stdio 伺服器，讓偵錯與整合變得簡單直接。

## 檢查你的理解

stdio 伺服器應在哪裡寫入診斷記錄？使用 stderr；stdout 用來傳送
MCP 訊息給用戶端。

## 範例 

- [Java 計算器](../samples/java/calculator/README.md)
- [.NET 計算器](../../../../03-GettingStarted/samples/csharp)
- [JavaScript 計算器](../samples/javascript/README.md)
- [TypeScript 計算器](../samples/typescript/README.md)
- [Python 計算器](../../../../03-GettingStarted/samples/python) 

## 下一步

現在你已學會如何使用 stdio 傳輸建立 MCP 伺服器，可以進一步探索以下進階主題：

- <strong>下一課</strong>: [使用 MCP 進行 HTTP 串流 (Streamable HTTP)](../06-http-streaming/README.md) - 了解另一種供遠端伺服器使用的支援傳輸方式
- <strong>進階</strong>: [MCP 安全最佳實務](../../02-Security/README.md) - 在 MCP 伺服器中實作安全措施
- <strong>正式環境</strong>: [部署策略](../09-deployment/README.md) - 將伺服器部署至正式環境

## 其他資源

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - 目前的規格
- [MCP SDK 文件](https://github.com/modelcontextprotocol) - 各種語言的 SDK 參考資料
- [社群範例](../../06-CommunityContributions/README.md) - 更多社群提供的伺服器範例

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->