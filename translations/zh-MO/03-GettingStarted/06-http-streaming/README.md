# 流式 HTTP 與模型上下文協定 (MCP)

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 初級。 **預計時間:** 45–90 分鐘，不包括設定時間。
**先修課程:** [stdio 傳輸](../05-stdio-server/README.md) 及
對 HTTP 的基本認識。

**學習進度:** [上一課：stdio 傳輸](../05-stdio-server/README.md) |
[下一課：MCP Inspector](../13-mcp-inspector/README.md).

本課程介紹使用 Streamable HTTP 進行串流。本機範例使用
loopback 上的 HTTP；遠端部署則需要 HTTPS、適當的授權
及網絡控制。你將了解傳輸方式、進度通知，以及
如何從較舊的 HTTP+SSE 傳輸方式遷移。

## 你將學到

- 為部署選擇 stdio 或 Streamable HTTP。
- 說明限定於請求範圍的進度通知。
- 執行本機 HTTP 範例，並識別遠端部署所需的控制措施。

> [!NOTE]
> 程式庫中提供的解決方案以 **MCP Specification `2026-07-28`**.
> 目前的 Streamable HTTP 請求均為自包含請求
> POST 請求及 `MCP-Protocol-Version` 與 `Mcp-Method` 標頭，並在需要時加入
> `Mcp-Name` 。使用這些範例實作新功能前，請參閱
> [MCP 有何變更：2026-07-28 規格](../../01-CoreConcepts/mcp-2026-07-28.md)
> 。

## MCP 中的傳輸機制與串流

本節將探討 MCP 中可用的不同傳輸機制，以及它們在實現用戶端與伺服器之間即時通訊串流功能方面所扮演的角色。

### 甚麼是傳輸機制？

傳輸機制定義用戶端與伺服器之間如何交換資料。MCP 支援多種傳輸類型，以適應不同環境和需求：

- **stdio**: 標準輸入/輸出，適用於本機及以 CLI 為基礎的工具。此方式簡單，但不適用於網頁或雲端。
- **HTTP+SSE**: 舊有的遠端傳輸方式，已在 MCP 中棄用 `2025-03-26`
    並由 Streamable HTTP 取代。新實作不應使用此方式。
- **Streamable HTTP**: 現代的 HTTP 串流傳輸方式，支援通知並具備更佳的可擴展性。建議用於大部分生產及雲端情境。

### 比較表

請參閱下方的比較表，了解這些傳輸機制之間的差異：

| 傳輸方式 | 狀態 | 通知 | 典型用途 |
|---|---|---|---|
| stdio | 目前使用 | 是 | 本機子程序 |
| HTTP+SSE | 已棄用 | 是 | 舊有遠端實作 |
| Streamable HTTP | 目前使用 | 是 | 遠端及雲端伺服器 |

> **提示:** 選擇合適的傳輸方式會影響效能、可擴展性及使用者體驗。 **Streamable HTTP** 建議用於現代化、可擴展且適合雲端的應用程式。

標準傳輸方式為 stdio 和 Streamable HTTP。HTTP+SSE 只會出現在
較舊的範例中。

## 串流：概念與動機

了解串流背後的基本概念和動機，是實作有效即時通訊系統的關鍵。

<strong>串流</strong> 是網絡程式設計中的一種技術，讓資料以小而易管理的區塊或事件序列傳送及接收，而不必等待整個回應準備就緒。這對以下情況尤其有用：

- 大型檔案或資料集。
- 即時更新 (例如聊天、進度列).
- 需要讓使用者掌握進度的長時間運算。

以下是串流的基本要點：

- 資料會逐步傳送，而非一次過傳送。
- 用戶端可在資料到達時即時處理。
- 降低感知延遲並改善使用者體驗。

### 為何使用串流？

使用串流的原因如下：

- 使用者可即時取得回饋，而非只在最後收到結果
- 支援即時應用程式及反應靈敏的使用者介面
- 更有效地運用網絡及運算資源

### 範例：目前的 MCP 串流與一般 HTTP 串流

Python 範例使用目前的 MCP。以下簡短的 Java WebFlux 比較範例
屬於一般 HTTP， **並非 MCP 實作**: 其 GET 端點
並未實作探索、工具或請求中繼資料。若要取得完整且最新的
Java MCP 實作，請使用 [伺服器及用戶端指南](solution/java/README.md),
其中會在 `calculate` 工具呼叫期間回報進度。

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

伺服器會回報三次進度通知，然後傳回一個完整的
工具結果。SDK 會管理 POST 回應串流，並將進度通知與
呼叫的回呼函式關聯。無需 `requests` 或 FastAPI 相依項目。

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

**Java 實作說明:**

- 使用 Spring Boot 的反應式堆疊，並以 `Flux` 進行串流
- `ServerSentEvent` 提供結構化事件串流，事件類型為
- `WebClient` 及 `bodyToFlux()` 支援反應式串流消費
- `delayElements()` 模擬事件之間的處理時間
- 事件可使用類型 (`info`, `result`) 以便用戶端更妥善地處理

### 比較：傳統串流與 MCP 串流

傳統串流與 MCP 串流的運作方式差異如下：

| 功能                | 傳統 HTTP 串流         | MCP 串流 (通知)      |
|------------------------|-------------------------------|-------------------------------------|
| 主要回應          | 分塊傳送                       | 最後一次傳送                      |
| 進度更新       | 以資料區塊傳送           | 以通知傳送               |
| 用戶端要求    | 必須處理串流           | 每次呼叫的 SDK 進度回呼      |
| 用途               | 大型檔案、AI token 串流 | 限定於請求範圍的進度             |

### 建議

根據用戶端合約，選擇一般 HTTP 端點（例如 Java `/calculate`
比較範例）或 MCP。一般端點可能適合簡單的資料串流；MCP 進度通知則有助回報
長時間工具呼叫的狀態，同時將最終結果分開處理。
使最終結果保持獨立。

## MCP 中的串流

在 MCP 中，最終工具回應仍然是完整的 JSON-RPC 結果。
請求執行期間，其回應串流可以包含
`notifications/progress` 與該請求進度 token 關聯的訊息。

### 運作方式

主要結果仍會以單一回應傳送。不過，處理期間可以另外傳送通知，讓用戶端即時更新。用戶端必須能夠處理並顯示這些通知。

### 練習：接收限定於請求範圍的進度

啟動 [本機 Python 伺服器](./solution/python/README.md)。此用戶端
使用程式庫中提供的 `process_files` 工具，而非假設外部
託管服務支援現行規格。資料不會離開 loopback。

啟用虛擬環境後，使用 CPython 3.13.17 安裝 SDK：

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

預期會收到三次逐步增加的進度更新，然後收到完整的檔案結果。
此程式會檢查 `is_error` 因為即使 HTTP 請求成功，工具仍可能失敗。
進度屬於此 POST 回應；不需要持續的協定工作階段、
獨立 GET 串流或工作階段識別碼。

## 甚麼是通知？

我們提到「通知」，在 MCP 的語境中是甚麼意思？

通知是一種 JSON-RPC 訊息，不包含 `id` ，亦不會
收到回應。MCP 使用通知來傳達進度、取消操作，以及
其他單向事件。

MCP `2026-07-28` 沒有初始化交握，也沒有
`notifications/initialized`。SDK 會在每項操作中獨立傳送請求中繼資料
。

JSON 訊息中的通知如下所示：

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
進度並非帶外通道：它屬於目前正在執行的請求。
診斷時，請使用 stderr（stdio 情況下），或 OpenTelemetry 等結構化可觀測性工具，
而非已棄用的協定 Logging 功能。

## 在 MCP 中實作通知

要在 MCP 中實作通知，你需要設定伺服器端和用戶端，以處理即時更新。這樣應用程式便可在長時間操作期間向使用者提供即時回饋。

### 伺服器端：傳送通知

先從伺服器端開始。在 MCP 中，你可以定義工具，讓工具在處理請求時傳送通知。伺服器會使用 context 物件 (通常是 `ctx`) 向用戶端傳送訊息。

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

此 `process_files` 工具會在處理檔案時回報進度。
`ctx.report_progress(...)` 會傳送 `notifications/progress`；它不會使用
已棄用的 logging 回呼。

請保持啟用 HTTP 回應串流以傳送進度，並在呼叫工具時提供
`progress_callback` 。程式庫中的伺服器執行方式如下：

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

在此 .NET 範例中， `ProcessFiles` 工具使用 `[McpServerTool]` 屬性標記，並在處理每個檔案時向用戶端傳送三次進度通知。SDK 會自動注入 `IProgress<ProgressNotificationValue>` 參數 (此參數不會出現在工具的輸入結構描述中)，而每次 `progress.Report(...)` 呼叫都會向用戶端傳送一則 `notifications/progress` 訊息。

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

用戶端必須實作訊息處理常式，以處理並顯示收到的通知。

#### Python

在 [練習用戶端](#exercise-consume-request-scoped-progress),
`show_progress` 會處理該呼叫的進度。明確進行線路探索，以載入
伺服器的功能，然後再 `call_tool`；SDK 會將更新與
發起請求關聯。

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

在此 .NET 範例中，用戶端會傳入一個 `IProgress<ProgressNotificationValue>`
處理常式至 `CallToolAsync`。SDK 會將進度 token 附加到請求
，並將相符的 `notifications/progress` 訊息傳送至該處理常式。
回呼的排程方式會影響輸出的顯示時間。對於其他通知
類型，你可以使用 `client.RegisterNotificationHandler(...)`.

對於 Streamable HTTP，請保持啟用回應串流，並在請求中提供進度
回呼。stdio 同樣支援通知。

## 進度通知及情境

本節說明 MCP 中進度通知的概念、其重要性，以及如何使用 Streamable HTTP 實作。你亦會找到一項實作練習，以加深理解。

進度通知是伺服器在長時間操作期間傳送至用戶端的即時訊息。伺服器不會讓用戶端一直等待整個程序完成，而是持續更新目前狀態。這樣可提高透明度、改善使用者體驗，並讓除錯更容易。

**範例:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### 如何實作進度通知

以下說明如何在 MCP 中實作進度通知：

- **在伺服器端:** 使用 `ctx.report_progress(progress, total, message)` ，在處理每個項目時傳送通知，然後才傳回最終結果。
  處理每個項目時，先傳送通知，再傳回最終結果。
- **在用戶端:** 實作訊息處理常式，監聽並顯示收到的通知。此處理常式會區分通知與最終結果。

此 [練習](#exercise-consume-request-scoped-progress) 包含完整的
Python 用戶端，並提供伺服器連結。

## 安全注意事項

安全性應是實作任何伺服器時的首要考量，尤其是在 MCP 中使用 Streamable HTTP 等 HTTP 傳輸方式時。

使用 HTTP 傳輸方式實作 MCP 伺服器時，安全性至關重要，需要仔細留意多種攻擊途徑及防護機制。

### 概覽

透過 HTTP 公開 MCP 伺服器時，安全性至關重要。Streamable HTTP 帶來新的攻擊面，因此必須仔細設定。

以下是一些重要的安全注意事項：

- **Host 和 Origin 驗證**: 驗證 HTTP host，以及傳輸方式要求的任何 `Origin`
  標頭，以協助防範 DNS rebinding。
  Origin 檢查並不等同於驗證；非瀏覽器用戶端可以不提供該標頭。
- **綁定至 loopback**: 本機開發時，請綁定至 loopback 位址，
  例如 `127.0.0.1` 而非公開介面。
- <strong>驗證</strong>: 實作驗證機制 (例如 API 金鑰、OAuth) 以供生產環境部署使用。
- **CORS**: 設定跨來源資源共享 (CORS) 政策以限制存取。
- **HTTPS**: 在生產環境使用 HTTPS 加密流量。

### 最佳做法

此外，以下是在 MCP 串流伺服器中實作安全措施時應遵循的最佳做法：

- 絕不要未經驗證便信任傳入的請求。
- 監察存取情況及錯誤，但不要記錄憑證或敏感輸入。
- 定期更新相依項目，以修補安全漏洞。

### 挑戰

在 MCP 串流伺服器中實作安全措施時，你會面對以下挑戰：

- 在安全性與開發便利性之間取得平衡
- 確保與不同用戶端環境相容

## 從 SSE 升級至 Streamable HTTP

對於使用舊版 HTTP+SSE 傳輸的應用程式，請遷移至 Streamable
HTTP。伺服器傳送事件 (SSE) 仍是 Streamable HTTP 中的一種回應格式。

### 為何要升級？

遠端 MCP 伺服器請使用現代的 Streamable HTTP。SSE 仍可用來在
POST 回應中傳送進度；這並非保留已棄用的獨立 HTTP+SSE 傳輸或協定工作階段的理由。
POST 回應中傳送進度；這並非保留已棄用的獨立 HTTP+SSE 傳輸或協定工作階段的理由。

### 遷移步驟

以下說明如何從 HTTP+SSE 遷移至 Streamable HTTP：

- <strong>更新伺服器</strong> 改用已納入解決方案中的無狀態 HTTP 應用程式。
- <strong>固定客戶端使用</strong> 版本 `2026-07-28` 並明確探索實際功能。
- <strong>附加進度回呼</strong> 至每次長時間執行的工具呼叫。
- <strong>測試線路合約</strong>: 請求中繼資料、路由標頭、完整結果、
  不支援的版本錯誤，以及 Host/Origin 檢查。

### 維持相容性

這些範例會拒絕舊版協商，而不會在未作提示的情況下降級。
請同時遷移客戶端和伺服器。如果需要另外設置正式環境相容端點，
請將其隔離並說明淘汰時間；此端點不屬於這些符合現行規格的範例。
請將其隔離並說明淘汰時間；此端點不屬於這些符合現行規格的範例。

### 挑戰

遷移期間請確保處理以下挑戰：

- 確保所有客戶端均已更新
- 處理通知傳送方式的差異

### 作業：自行建立串流 MCP 應用程式

**情境:**
建立一個 MCP 伺服器和客戶端，伺服器會處理一系列項目， (例如檔案或文件，) 並為每個已處理的項目傳送通知。客戶端應在收到每項通知時即時顯示。

**步驟:**

1. 實作一個伺服器工具，以處理一系列項目，並為每個項目傳送通知。
2. 實作一個客戶端，使用每次呼叫專屬的進度回呼來顯示更新。
3. 同時執行伺服器和客戶端，並觀察通知，以測試你的實作。

[解決方案](./solution/README.md)

## 摘要

Streamable HTTP 會傳送自成一體的請求，並可在請求執行期間傳回進度通知。
本機迴送範例在部署至遠端之前，需要額外的安全控制。
本機迴送範例在部署至遠端之前，需要額外的安全控制。

## 檢查你的理解

請求範圍內的進度通知會在哪裏收到？在產生這些通知的
請求所對應的回應串流中，並且在最終回應之前。

## 延伸閱讀及下一步

如要繼續探索 MCP 串流並拓展知識，本節提供額外資源和建議的後續步驟，助你建立更進階的應用程式。

### 延伸閱讀

- [Microsoft：在 .NET 中讀取 HTTP 回應串流](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft：伺服器傳送事件 (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft：ASP.NET Core 中的 CORS](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests：串流請求](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### 下一步

- 試著建立更進階的 MCP 工具，利用串流進行即時分析、聊天或協作編輯。
- 探索將 MCP 串流整合至前端框架 (例如 React、Vue 等) 以即時更新使用者介面。
- 下一篇： [使用 MCP Inspector 進行偵錯](../13-mcp-inspector/README.md).
- 選擇性： [使用 Microsoft Foundry Toolkit](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->