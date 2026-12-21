# 使用 Model Context Protocol 的 Streamable HTTP (MCP)

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 初級。 **預計所需時間:** 45–90 分鐘，不包括設定時間。
**先修課程:** [stdio 傳輸](../05-stdio-server/README.md) 以及
對 HTTP 的基本認識。

**學習路線:** [上一課：stdio 傳輸](../05-stdio-server/README.md) |
[下一課：MCP Inspector](../13-mcp-inspector/README.md).

本課會介紹 Streamable HTTP 的串流功能。本機範例使用
loopback 上的 HTTP；遠端部署則需要 HTTPS、適當的授權
和網絡控制。你會了解傳輸方式、進度通知，以及
如何從較舊的 HTTP+SSE 傳輸方式遷移。

## 你將學到

- 為部署選擇 stdio 或 Streamable HTTP。
- 解釋請求範圍的進度通知。
- 執行本機 HTTP 範例，並識別遠端部署所需的控制措施。

> [!NOTE]
> 程式庫中隨附的解決方案以 **MCP 規格 `2026-07-28`**.
> 為目標。現時的 Streamable HTTP 請求均可獨立處理，
> POST 請求會包含 `MCP-Protocol-Version` 和 `Mcp-Method` 標頭，並在需要時附上
> `Mcp-Name` 。使用這些範例實作新方案前，請先參閱
> [MCP 有何變更：2026-07-28 規格](../../01-CoreConcepts/mcp-2026-07-28.md)
> 。

## MCP 中的傳輸機制與串流

本節會探討 MCP 可用的不同傳輸機制，以及它們如何在用戶端與伺服器之間實時通訊時提供串流功能。

### 甚麼是傳輸機制？

傳輸機制定義用戶端與伺服器之間如何交換資料。MCP 支援多種傳輸類型，以滿足不同環境和需求：

- **stdio**: 標準輸入/／輸出，適用於本機及以 CLI 為主的工具。它簡單易用，但不適用於網頁或雲端。
- **HTTP+SSE**: 舊有的遠端傳輸方式，已在 MCP 中 `2025-03-26`
    棄用，並由 Streamable HTTP 取代。新實作請勿使用。
- **Streamable HTTP**: 新式的 HTTP 串流傳輸方式，支援通知並具備更佳的可擴充性。建議大部分正式環境和雲端情境使用。

### 比較表

請參閱下方比較表，了解這些傳輸機制之間的差異：

| 傳輸方式 | 狀態 | 通知 | 常見用途 |
|---|---|---|---|
| stdio | 現行 | 有 | 本機子程序 |
| HTTP+SSE | 已棄用 | 有 | 舊有遠端實作 |
| Streamable HTTP | 現行 | 有 | 遠端及雲端伺服器 |

> **提示:** 選擇合適的傳輸方式會影響效能、可擴充性和使用者體驗。 **Streamable HTTP** 建議用於現代化、可擴充並適用於雲端的應用程式。

標準傳輸方式為 stdio 和 Streamable HTTP。HTTP+SSE 只會出現在
較舊的範例中。

## 串流：概念與動機

了解串流背後的基本概念和動機，對實作有效的實時通訊系統至關重要。

<strong>串流</strong> 是網絡程式設計中的一種技術，讓資料以細小、易管理的區塊或事件序列傳送和接收，而不用等待整個回應準備就緒。以下情況尤其適合使用：

- 大型檔案或資料集。
- 實時更新 (例如聊天、進度列).
- 需要讓使用者掌握進度的長時間運算。

以下是串流的基本要點：

- 資料會逐步送達，而非一次過送出。
- 用戶端可在資料送達時即時處理。
- 可減低感知延遲並改善使用者體驗。

### 為何使用串流？

使用串流的原因如下：

- 使用者可即時取得回饋，而不用等到最後
- 支援實時應用程式和反應靈敏的使用者介面
- 更有效運用網絡和運算資源

### 範例：現行 MCP 與一般 HTTP 串流

Python 範例使用現行 MCP。以下簡短的 Java WebFlux 比較範例
屬於一般 HTTP， **並非 MCP 實作**: 其 GET 端點
沒有實作服務探索、工具或請求中繼資料。如需完整的現行
Java MCP 實作，請參閱 [伺服器與用戶端指南](solution/java/README.md),
此指南會在 `calculate` 工具呼叫期間回報進度。

#### Python

**伺服器 (Python，使用官方 MCP HTTP 應用程式):**

```python
"""Stateless MCP Streamable HTTP with request-scoped progress."""

import asyncio

from mcp.server import MCPServer
from mcp.server.mcpserver import Context
from mcp.server.transport_security import TransportSecuritySettings

mcp = MCPServer("File processing")
security = TransportSecuritySettings(
    enable_dns_rebinding_protection=True,
    allowed_hosts=["127.0.0.1:*", "localhost:*"],
    allowed_origins=["http://127.0.0.1:*", "http://localhost:*"],
)


@mcp.tool()
async def process_files(message: str, ctx: Context) -> dict[str, object]:
    """Simulate processing three files and stream increasing progress."""
    files = [f"file_{index}.txt" for index in range(1, 4)]
    for completed, name in enumerate(files, 1):
        await asyncio.sleep(0.05)
        await ctx.report_progress(completed, total=len(files), message=f"Processed {name}")
    return {"files": files, "message": message}


app = mcp.streamable_http_app(
    stateless_http=True, transport_security=security, host="127.0.0.1",
)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
```

**用戶端 (Python，使用官方 MCP 用戶端):**

```python
"""Consume MCP progress on the POST response, without a legacy GET stream."""

import asyncio

from mcp import Client
from mcp.types import DiscoverResult


async def show_progress(progress: float, total: float | None, message: str | None) -> None:
    print(f"{progress}/{total}: {message}")


async def main() -> None:
    async with Client("http://127.0.0.1:8000/mcp", mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        result = await client.call_tool(
            "process_files", {"message": "hello"}, progress_callback=show_progress,
        )
        if result.is_error:
            raise RuntimeError(str(result.content))
        print(result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
```

伺服器會在傳回一個完整的
工具結果前，發出三次進度通知。SDK 會管理 POST 回應串流，並將進度
與呼叫的回呼函式關聯。無需使用 `requests` 或 FastAPI 依賴項。

#### Java

**伺服器 (Java，使用 Spring Boot 和 Server-Sent Events):**

```java
@RestController
public class CalculatorController {

    @GetMapping(value = "/calculate", produces = MediaType.TEXT_EVENT_STREAM_VALUE)
    public Flux<ServerSentEvent<String>> calculate(@RequestParam double a,
                                                   @RequestParam double b,
                                                   @RequestParam String op) {
        
        double result;
        switch (op) {
            case "add": result = a + b; break;
            case "sub": result = a - b; break;
            case "mul": result = a * b; break;
            case "div": result = b != 0 ? a / b : Double.NaN; break;
            default: result = Double.NaN;
        }

        return Flux.<ServerSentEvent<String>>just(
                    ServerSentEvent.<String>builder()
                        .event("info")
                        .data("Calculating: " + a + " " + op + " " + b)
                        .build(),
                    ServerSentEvent.<String>builder()
                        .event("result")
                        .data(String.valueOf(result))
                        .build()
                )
                .delayElements(Duration.ofSeconds(1));
    }
}
```

**用戶端 (Java，使用 Spring WebFlux WebClient):**

```java
@SpringBootApplication
public class CalculatorClientApplication implements CommandLineRunner {

    private final WebClient client = WebClient.builder()
            .baseUrl("http://localhost:8080")
            .build();

    @Override
    public void run(String... args) {
        client.get()
                .uri(uriBuilder -> uriBuilder
                        .path("/calculate")
                        .queryParam("a", 7)
                        .queryParam("b", 5)
                        .queryParam("op", "mul")
                        .build())
                .accept(MediaType.TEXT_EVENT_STREAM)
                .retrieve()
                .bodyToFlux(String.class)
                .doOnNext(System.out::println)
                .blockLast();
    }
}
```

**Java 實作備註:**

- 使用 Spring Boot 的響應式堆疊，並以 `Flux` 進行串流
- `ServerSentEvent` 提供結構化事件串流，事件類型包括
- `WebClient` ；使用 `bodyToFlux()` 可啟用響應式串流消費
- `delayElements()` 模擬事件之間的處理時間
- 事件可設定類型，例如 (`info`, `result`) ，方便用戶端處理

### 比較：傳統串流與 MCP 串流

傳統方式與 MCP 的串流運作方式差異如下：

| 功能                | 傳統 HTTP 串流         | MCP 串流 (通知)      |
|------------------------|-------------------------------|-------------------------------------|
| 主要回應          | 分塊傳送                       | 結尾時一次傳送                      |
| 進度更新       | 以資料區塊傳送           | 以通知傳送               |
| 用戶端要求    | 必須處理串流           | 每次呼叫的 SDK 進度回呼      |
| 用途               | 大型檔案、AI token 串流 | 請求範圍的進度             |

### 建議

根據用戶端合約，選擇一般 HTTP 端點（例如 Java `/calculate`
比較範例）或 MCP。一般端點或適用於
簡單資料串流；MCP 進度通知則有助回報
長時間工具呼叫的狀態，同時將最終結果分開處理。

## MCP 中的串流

在 MCP 中，最終工具回應仍然是完整的 JSON-RPC 結果。
請求執行期間，其回應串流可傳送與該請求進度 token
`notifications/progress` 相關聯的訊息。

### 運作方式

主要結果仍會以單一回應傳送。不過，處理期間可另行傳送通知，讓用戶端即時更新。用戶端必須能夠處理並顯示這些通知。

### 練習：接收請求範圍的進度

啟動 [本機 Python 伺服器](./solution/python/README.md)。此用戶端
會使用程式庫中隨附的 `process_files` 工具，而非假設外部代管服務支援現行規格。資料不會離開 loopback。
。

啟用 CPython 3.13.17 和虛擬環境後，安裝 SDK：

```sh
python -m pip install "mcp==2.3.0"
```

將以下內容儲存為 `progress_client.py` 並執行 `python progress_client.py`:

```python
"""Consume MCP progress on the POST response, without a legacy GET stream."""

import asyncio

from mcp import Client
from mcp.types import DiscoverResult


async def show_progress(progress: float, total: float | None, message: str | None) -> None:
    print(f"{progress}/{total}: {message}")


async def main() -> None:
    async with Client("http://127.0.0.1:8000/mcp", mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        result = await client.call_tool(
            "process_files", {"message": "hello"}, progress_callback=show_progress,
        )
        if result.is_error:
            raise RuntimeError(str(result.content))
        print(result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
```

預期會收到三次遞增的進度更新，接着收到完整的檔案結果。
此指令碼會檢查 `is_error` ，因為即使 HTTP 成功，工具仍可能失敗。
進度屬於此 POST 回應；無需持續的協定工作階段、
獨立 GET 串流或工作階段識別碼。

## 甚麼是通知？

我們提到「通知」，在 MCP 的語境中是甚麼意思？

通知是一種 JSON-RPC 訊息，不包含 `id` ，亦不會
收到回應。MCP 使用通知傳送進度、取消操作
和其他單向事件。

MCP `2026-07-28` 沒有初始化交握或
`notifications/initialized`。SDK 會在每項操作中獨立傳送請求中繼資料。
。

通知的 JSON 訊息格式如下：

```json
{
  "jsonrpc": "2.0",
  "method": "notifications/progress",
  "params": {
    "progressToken": "request-42",
    "progress": 1,
    "total": 3,
    "message": "Processed file 1"
  }
}
```

用戶端會在發起請求的中繼資料中提供進度 token。
請使用 SDK 進度回呼，而非手動建立 token。
進度並非帶外通道，而是屬於目前進行中的請求。
診斷時，請使用 stdio 的 stderr，或 OpenTelemetry 等結構化可觀測性工具，
而非已棄用的協定 Logging 功能。

## 在 MCP 中實作通知

要在 MCP 中實作通知，必須設定伺服器端和用戶端，以處理實時更新。這樣應用程式便能在長時間操作期間，向使用者提供即時回饋。

### 伺服器端：傳送通知

先從伺服器端開始。在 MCP 中，你可以定義工具，讓它們在處理請求時傳送通知。伺服器會使用 context 物件， (通常是 `ctx`) ，向用戶端傳送訊息。

#### Python

```python
from mcp.server.mcpserver import Context

@mcp.tool()
async def process_files(message: str, ctx: Context) -> dict[str, object]:
    """Simulate processing three files and stream increasing progress."""
    files = [f"file_{index}.txt" for index in range(1, 4)]
    for completed, name in enumerate(files, 1):
        await asyncio.sleep(0.05)
        await ctx.report_progress(completed, total=len(files), message=f"Processed {name}")
    return {"files": files, "message": message}
```

這個 `process_files` 工具會在處理檔案時回報進度。
`ctx.report_progress(...)` 會傳送 `notifications/progress`；它不會使用
已棄用的 logging 回呼。

請保持 HTTP 回應串流啟用，以接收進度，並在呼叫工具時提供
`progress_callback` 。程式庫中隨附的伺服器會如下執行：

```python
# app was built with stateless_http=True and Host/Origin checks.
import uvicorn
uvicorn.run(app, host="127.0.0.1", port=8000)
```

#### .NET

```csharp
using System.ComponentModel;
using ModelContextProtocol;
using ModelContextProtocol.Server;

[McpServerToolType]
public sealed class FileTools
{
    [McpServerTool, Description("A tool that sends progress notifications")]
    public static async Task<string> ProcessFiles(
        string message,
        IProgress<ProgressNotificationValue> progress,
        CancellationToken cancellationToken)
    {
        for (int i = 1; i <= 3; i++)
        {
            progress.Report(new ProgressNotificationValue
            {
                Progress = i,
                Total = 3,
                Message = $"Processing file {i}/3..."
            });
            await Task.Delay(500, cancellationToken);
        }

        return $"Done: {message}";
    }
}
```

在這個 .NET 範例中， `ProcessFiles` 工具標記了 `[McpServerTool]` 屬性，並在處理每個檔案時向用戶端傳送三次進度通知。SDK 會自動注入 `IProgress<ProgressNotificationValue>` 參數 (；它不會出現在工具的輸入結構描述中)，而每次 `progress.Report(...)` 呼叫都會向用戶端傳送一則 `notifications/progress` 訊息。

若要在 .NET MCP 伺服器中啟用通知，請確保使用來自 `ModelContextProtocol.AspNetCore` 套件的 Streamable HTTP 傳輸：

```csharp
var builder = WebApplication.CreateBuilder(args);
builder.Configuration["AllowedHosts"] = "localhost;127.0.0.1;[::1]";
builder.WebHost.UseUrls("http://127.0.0.1:5000");

builder.Services
    .AddMcpServer()
    .WithHttpTransport(options => options.Stateless = true)
    .WithTools<FileTools>();

var app = builder.Build();
app.Use(async (context, next) =>
{
    var origin = context.Request.Headers.Origin;
    if (origin.Count > 0 &&
        (origin.Count != 1 || !string.Equals(origin[0],
            $"{context.Request.Scheme}://{context.Request.Host}", StringComparison.OrdinalIgnoreCase)))
    {
        context.Response.StatusCode = StatusCodes.Status403Forbidden;
        return;
    }
    await next(context);
});
app.MapMcp("/mcp");
app.Run();
```

### 用戶端：接收通知

用戶端必須實作訊息處理器，以便在通知送達時處理並顯示。

#### Python

在 [練習用戶端](#exercise-consume-request-scoped-progress),
`show_progress` 中，會處理該呼叫的進度。明確進行線上探索會先載入
伺服器的功能，再進行 `call_tool`；SDK 會將更新與發起的請求關聯。
。

#### .NET

```csharp
using ModelContextProtocol;
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;

var transport = new HttpClientTransport(new()
{
    Endpoint = new Uri("http://127.0.0.1:5000/mcp")
});

await using var client = await McpClient.CreateAsync(transport,
    new McpClientOptions { ProtocolVersion = "2026-07-28" });

// Handle progress notifications as they arrive
var progress = new Progress<ProgressNotificationValue>(p =>
    Console.WriteLine($"NOTIFICATION: {p.Progress}/{p.Total} {p.Message}"));

var result = await client.CallToolAsync(
    "process_files",
    new Dictionary<string, object?> { ["message"] = "hello" },
    progress);

Console.WriteLine(result.Content.OfType<TextContentBlock>().First().Text);
```

在這個 .NET 範例中，用戶端會將 `IProgress<ProgressNotificationValue>`
處理器傳入 `CallToolAsync`。SDK 會將進度 token 附加至請求，
並將相符的 `notifications/progress` 訊息傳送至該處理器。
回呼排程會影響輸出的顯示時間。如需處理其他通知
類型，可使用 `client.RegisterNotificationHandler(...)`.

對於 Streamable HTTP，請保持回應串流啟用，並在請求中提供進度
回呼。stdio 同樣支援通知。

## 進度通知與情境

本節會說明 MCP 中進度通知的概念、重要性，以及如何使用 Streamable HTTP 實作通知。你亦會找到實作練習，鞏固所學。

進度通知是伺服器在長時間操作期間傳送給用戶端的實時訊息。伺服器不必等待整個程序完成，而可持續向用戶端更新目前狀態。這有助提高透明度、改善使用者體驗，亦令除錯更容易。

**範例:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### 如何實作進度通知

以下說明如何在 MCP 中實作進度通知：

- **在伺服器端:** 使用 `ctx.report_progress(progress, total, message)` ，在處理每個項目時傳送進度，
  然後才傳回最終結果。
- **在用戶端:** 實作訊息處理器，監聽通知並在通知送達時顯示。此處理器會區分通知與最終結果。

這個 [練習](#exercise-consume-request-scoped-progress) 提供完整的
Python 用戶端，並連結至其伺服器。

## 安全注意事項

實作任何伺服器時，安全都應是首要考慮，尤其是使用 MCP 中 Streamable HTTP 等 HTTP 傳輸方式時。

使用 HTTP 傳輸方式實作 MCP 伺服器時，安全至關重要；必須仔細留意多種攻擊途徑和防護機制。

### 概覽

透過 HTTP 對外提供 MCP 伺服器時，安全至關重要。Streamable HTTP 會帶來新的攻擊面，必須小心設定。

以下是一些重要的安全注意事項：

- **Host 和 Origin 驗證**: 按傳輸方式要求驗證 HTTP host 和任何 `Origin`
  標頭，以協助防範 DNS rebinding。
  Origin 檢查並不等同身份驗證；非瀏覽器用戶端可以省略該標頭。
- **繫結至 loopback**: 本機開發時，請繫結至 loopback 位址，
  例如 `127.0.0.1` 而非公開網絡介面。
- <strong>身份驗證</strong>: 在正式環境部署時， (請實作身份驗證，例如 API 金鑰、OAuth) 。
- **CORS**: 設定跨源資源共享 (（CORS）) 政策以限制存取。
- **HTTPS**: 在正式環境中使用 HTTPS 加密流量。

### 最佳做法

此外，實作 MCP 串流伺服器的安全措施時，請遵循以下最佳做法：

- 切勿在未驗證的情況下信任傳入請求。
- 監察存取情況和錯誤，但不要記錄憑證或敏感輸入。
- 定期更新依賴項，修補安全漏洞。

### 挑戰

實作 MCP 串流伺服器的安全措施時，你會面對以下挑戰：

- 在安全性與開發便利性之間取得平衡
- 確保與各種用戶端環境相容

## 從 SSE 遷移至 Streamable HTTP

遷移至 Streamable
HTTP。伺服器傳送事件 (SSE) 仍是 Streamable HTTP 中的一種回應格式。

### 為何要升級？

遠端 MCP 伺服器請使用現代的 Streamable HTTP。SSE 仍可在 POST 回應中
傳送進度；但這並非保留已棄用的獨立 HTTP+SSE 傳輸方式或協定工作階段的理由。
不應保留已棄用的獨立 HTTP+SSE 傳輸方式或協定工作階段。

### 遷移步驟

以下說明如何從 HTTP+SSE 遷移至 Streamable HTTP：

- <strong>更新伺服器</strong> 改用已簽入解決方案中所示的無狀態 HTTP 應用程式。
- <strong>固定用戶端</strong> 至 `2026-07-28` 並明確探索實際功能。
- <strong>附加進度回呼</strong> 至每次長時間執行的工具呼叫。
- <strong>測試線路合約</strong>: 請求中繼資料、路由標頭、完整結果、
  不支援版本錯誤，以及 Host/Origin 檢查。

### 維持相容性

這些範例會拒絕舊版協商，而不會在沒有提示的情況下降級。
請同時遷移用戶端和伺服器。如果需要獨立的正式環境相容性
端點，請將其隔離並記錄其退役安排；它並不屬於這些符合現行規格的
範例。

### 挑戰

遷移期間，請確保處理以下挑戰：

- 確保所有用戶端均已更新
- 處理通知傳送方式的差異

### 作業：自行建置串流 MCP 應用程式

**情境:**
建置一個 MCP 伺服器和用戶端，讓伺服器處理一份項目清單 (例如檔案或文件) 並為每個已處理的項目傳送通知。用戶端應在收到每則通知時立即顯示。

**步驟:**

1. 實作一個伺服器工具，用來處理清單並為每個項目傳送通知。
2. 實作一個用戶端，使用每次呼叫專屬的進度回呼來顯示更新。
3. 同時執行伺服器和用戶端，並觀察通知，以測試你的實作。

[解決方案](./solution/README.md)

## 摘要

Streamable HTTP 會傳送自成一體的請求，並可在請求執行期間傳回進度通知。
本機迴路範例在部署至遠端之前，
需要額外的安全控制。

## 檢查你的理解

與請求相關的進度通知會在哪裏到達？在產生這些通知的請求所對應的回應串流中，
並且會在該請求的最終回應之前到達。

## 延伸閱讀及下一步

如要繼續探索 MCP 串流並擴展知識，本節提供其他資源和建議的後續步驟，助你建置更進階的應用程式。

### 延伸閱讀

- [Microsoft：在 .NET 中讀取 HTTP 回應串流](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft：伺服器傳送事件 (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft：ASP.NET Core 中的 CORS](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests：串流請求](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### 下一步

- 試著建置更進階的 MCP 工具，利用串流進行即時分析、聊天或協作編輯。
- 探索將 MCP 串流整合至前端框架 (例如 React、Vue 等) 以即時更新使用者介面。
- 下一步： [使用 MCP Inspector 進行偵錯](../13-mcp-inspector/README.md).
- 選用： [使用 Microsoft Foundry Toolkit](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->