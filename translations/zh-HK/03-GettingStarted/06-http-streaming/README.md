# Model Context Protocol 的 Streamable HTTP (MCP)

本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 初學者。 **預計時間:** 45–90 分鐘，不包括設定時間。
**先修知識:** [stdio 傳輸](../05-stdio-server/README.md) 及
HTTP 的基本知識。

**學習路線:** [上一課：stdio 傳輸](../05-stdio-server/README.md) |
[下一課：MCP Inspector](../13-mcp-inspector/README.md).

本課程介紹如何使用 Streamable HTTP 進行串流。以下本機範例使用
迴環介面上的 HTTP；遠端部署則需要 HTTPS、適當的授權
及網絡控制措施。你將探索傳輸機制、進度通知，以及
如何從舊版 HTTP+SSE 傳輸遷移。

## 學習目標

- 為部署選擇 stdio 或 Streamable HTTP。
- 解釋請求範圍內的進度通知。
- 執行本機 HTTP 範例，並辨識遠端部署所需的控制措施。

> [!NOTE]
> 已提交的解決方案以以下版本為目標： **MCP 規範 `2026-07-28`**.
> 現行的 Streamable HTTP 請求是獨立完整的
> POST 請求，帶有 `MCP-Protocol-Version` 及 `Mcp-Method` 標頭，並在有需要時帶有
> `Mcp-Name` 。在新實作中使用這些範例前，請參閱
> [MCP 有甚麼變更：2026-07-28 規範](../../01-CoreConcepts/mcp-2026-07-28.md)
> 。

## MCP 中的傳輸機制與串流

本節探討 MCP 提供的不同傳輸機制，以及它們如何支援用戶端與伺服器之間的即時串流通訊。

### 甚麼是傳輸機制？

傳輸機制定義了用戶端與伺服器之間如何交換資料。MCP 支援多種傳輸類型，以配合不同環境和需求：

- **stdio**: 標準輸入/輸出，適用於本機及以 CLI 為基礎的工具。簡單易用，但不適合網頁或雲端環境。
- **HTTP+SSE**: 舊版遠端傳輸機制，已在 MCP `2025-03-26`
    中棄用，並由 Streamable HTTP 取代。新實作不應使用它。
- **Streamable HTTP**: 現代化的 HTTP 串流傳輸機制，支援通知，並具備更佳的擴展能力。建議用於大多數生產及雲端場景。

### 比較表

請參閱下表，了解這些傳輸機制之間的分別：

| 傳輸機制 | 狀態 | 通知 | 常見用途 |
|---|---|---|---|
| stdio | 現行 | 支援 | 本機子程序 |
| HTTP+SSE | 已棄用 | 支援 | 舊版遠端實作 |
| Streamable HTTP | 現行 | 支援 | 遠端及雲端伺服器 |

> **提示:** 選擇合適的傳輸機制會影響效能、擴展能力及用戶體驗。 **Streamable HTTP** 適合現代、可擴展及支援雲端的應用程式。

標準傳輸機制是 stdio 和 Streamable HTTP。HTTP+SSE 只會出現在
較舊的範例中。

## 串流：概念與目的

了解串流的基本概念和目的，是實作有效即時通訊系統的基礎。

<strong>串流</strong> 是一種網絡程式設計技術，讓資料以細小、易於處理的區塊或事件序列傳送和接收，而無須等待整個回應準備完成。這尤其適用於：

- 大型檔案或資料集。
- 即時更新 (例如聊天、進度列).
- 需要讓用戶持續了解進度的長時間運算。

以下是串流的主要概念：

- 資料逐步傳送，而非一次過送達。
- 用戶端可在資料到達時進行處理。
- 減少用戶感受到的延遲，改善用戶體驗。

### 為何使用串流？

使用串流的原因如下：

- 用戶可即時獲得回饋，而非只在結束時才收到
- 支援即時應用程式及反應靈敏的用戶介面
- 更有效地運用網絡及運算資源

### 範例：現行 MCP 與一般 HTTP 串流

Python 範例使用現行 MCP。下方簡短的 Java WebFlux 比較
屬於一般 HTTP， **並非 MCP 實作**: ：其 GET 端點
沒有實作探索、工具或請求中繼資料。如需完整的現行
Java MCP 實作，請參閱 [伺服器及用戶端指南](solution/java/README.md),
，當中會在 `calculate` 工具呼叫期間報告進度。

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

伺服器會先報告三個進度通知，然後傳回一個完整的
工具結果。SDK 會管理 POST 回應串流，並將進度
與該呼叫的回呼關聯起來。無須 `requests` 或 FastAPI 依賴項。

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

- 使用 Spring Boot 的響應式技術棧，配合 `Flux` 進行串流
- `ServerSentEvent` 提供帶有事件類型的結構化事件串流
- `WebClient` 配合 `bodyToFlux()` 可實現響應式串流消費
- `delayElements()` 模擬事件之間的處理時間
- 事件可以有類型 (`info`, `result`) ，方便用戶端處理

### 比較：傳統串流與 MCP 串流

傳統串流與 MCP 串流的運作方式可比較如下：

| 特性                | 傳統 HTTP 串流         | MCP 串流 (通知)      |
|------------------------|-------------------------------|-------------------------------------|
| 主要回應          | 分塊傳送                       | 最後一次過傳送                      |
| 進度更新       | 以資料區塊傳送           | 以通知傳送               |
| 用戶端要求    | 必須處理串流           | 每次呼叫的 SDK 進度回呼      |
| 使用場景               | 大型檔案、AI token 串流 | 請求範圍內的進度             |

### 建議

應根據用戶端的約定，選擇一般 HTTP 端點（例如 Java `/calculate`
比較範例）或 MCP。一般端點可能適合
簡單資料串流；MCP 進度通知則有助報告
長時間工具呼叫的狀態，同時將最終結果分開處理。

## MCP 中的串流

在 MCP 中，最終工具回應仍然是一個完整的 JSON-RPC 結果。
請求執行期間，其回應串流可承載
`notifications/progress` 訊息，並透過該請求的進度 token 將兩者關聯。

### 運作方式

主要結果仍以單一回應傳送，但處理期間可傳送獨立的通知訊息，從而即時更新用戶端。用戶端必須能夠處理及顯示這些通知。

### 練習：接收請求範圍內的進度

啟動 [本機 Python 伺服器](./solution/python/README.md)。此用戶端
使用已提交的 `process_files` 工具，而不是假設外部
託管服務支援現行規範。資料不會離開迴環介面。

使用 CPython 3.13.17 並啟用虛擬環境後，安裝 SDK：

```sh
python -m pip install "mcp==2.3.0"
```

將此儲存為 `progress_client.py` 並執行 `python progress_client.py`:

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

你應會看到三次遞增的進度更新，然後是完整的檔案結果。
指令碼會檢查 `is_error` ，因為即使 HTTP 請求成功，工具仍可能失敗。
進度屬於此 POST 回應；無須持續的協定工作階段、
獨立的 GET 串流或工作階段識別碼。

## 甚麼是通知？

我們提到「通知」，但它在 MCP 的語境中是甚麼意思？

通知是不含 `id` 且不會
收到回應的 JSON-RPC 訊息。MCP 使用通知來傳遞進度、取消及
其他單向事件。

MCP `2026-07-28` 沒有初始化交握或
`notifications/initialized`。SDK 會在每項操作中
獨立傳送請求中繼資料。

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

用戶端在發起請求的中繼資料中提供進度 token。
應使用 SDK 進度回呼，而非手動建立 token。
進度並非頻外通道：它屬於進行中的請求。
診斷時，請在使用 stdio 時採用 stderr，或使用結構化可觀測性工具，
例如 OpenTelemetry，而非已棄用的協定 Logging 功能。

## 在 MCP 中實作通知

要在 MCP 中實作通知，你需要設定伺服器和用戶端兩端以處理即時更新。這讓應用程式在長時間操作期間向用戶提供即時回饋。

### 伺服器端：傳送通知

先從伺服器端開始。在 MCP 中，你可以定義處理請求時傳送通知的工具。伺服器使用上下文物件 (通常是 `ctx`) 向用戶端傳送訊息。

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

這個 `process_files` 工具會在處理檔案時報告進度。
`ctx.report_progress(...)` 會傳送 `notifications/progress`；它不使用
已棄用的日誌回呼。

請保持 HTTP 回應串流啟用，以接收進度，並在呼叫工具時提供
`progress_callback` 。已提交的伺服器執行方式如下：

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

在這個 .NET 範例中， `ProcessFiles` 工具標有 `[McpServerTool]` 屬性，並在處理每個檔案時向用戶端傳送三個進度通知。SDK 會自動注入 `IProgress<ProgressNotificationValue>` 參數 (它不會出現在工具的輸入 schema 中)，而每次 `progress.Report(...)` 呼叫都會向用戶端傳送 `notifications/progress` 訊息。

要在 .NET MCP 伺服器中啟用通知，請確保使用來自 `ModelContextProtocol.AspNetCore` 套件的 Streamable HTTP 傳輸：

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

用戶端必須實作訊息處理器，在通知到達時處理及顯示通知。

#### Python

在 [練習用戶端](#exercise-consume-request-scoped-progress),
`show_progress` 中，負責處理該呼叫的進度。明確的通訊協定探索會在
之前載入伺服器的功能資訊 `call_tool`；SDK 會將更新與
發起的請求關聯起來。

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

在這個 .NET 範例中，用戶端將 `IProgress<ProgressNotificationValue>`
處理器傳給 `CallToolAsync`。SDK 會將進度 token 附加到請求，
並將相符的 `notifications/progress` 訊息轉交給該處理器。
回呼的排程可能影響輸出出現的時間。對於其他類型的通知，
你可以使用以下項目註冊處理器： `client.RegisterNotificationHandler(...)`.

使用 Streamable HTTP 時，請保持回應串流啟用，並在請求中提供進度
回呼。stdio 亦支援通知。

## 進度通知與使用場景

本節解釋 MCP 中進度通知的概念、重要性，以及如何使用 Streamable HTTP 實作。你亦會找到一項實作練習，以鞏固所學。

進度通知是在長時間操作期間由伺服器傳送至用戶端的即時訊息。伺服器無須等待整個程序完成，便可持續向用戶端更新目前狀態。這可提高透明度、改善用戶體驗，亦令除錯更容易。

**範例:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### 如何實作進度通知

你可以按以下方式在 MCP 中實作進度通知：

- **伺服器端:** 使用 `ctx.report_progress(progress, total, message)` ，在
  處理每個項目時發送進度，然後才傳回最終結果。
- **用戶端:** 實作訊息處理器，在通知到達時監聽及顯示通知。此處理器會區分通知與最終結果。

此 [練習](#exercise-consume-request-scoped-progress) 包含完整的
Python 用戶端及其伺服器連結。

## 安全考量

實作任何伺服器時都應優先考慮安全，尤其是在 MCP 中使用 Streamable HTTP 等以 HTTP 為基礎的傳輸機制時。

使用以 HTTP 為基礎的傳輸機制實作 MCP 伺服器時，安全至關重要，必須仔細考慮多種攻擊途徑及防護機制。

### 概覽

透過 HTTP 開放 MCP 伺服器時，安全至關重要。Streamable HTTP 帶來新的攻擊面，需要仔細設定。

以下是一些主要安全考量：

- **Host 及 Origin 驗證**: 按照傳輸機制的要求，驗證 HTTP host 及任何 `Origin`
  標頭，以防範 DNS 重新綁定攻擊。
  Origin 檢查並非身分驗證；非瀏覽器用戶端可以省略該標頭。
- <strong>迴環位址綁定</strong>: 在本機開發時，應綁定至迴環位址，
  例如 `127.0.0.1` ，而非公開網絡介面。
- <strong>身分驗證</strong>: 為生產部署實作身分驗證 (例如 API 金鑰、OAuth) 。
- **CORS**: 設定跨來源資源共享 (CORS) 政策以限制存取。
- **HTTPS**: 在生產環境中使用 HTTPS 加密流量。

### 最佳做法

此外，在 MCP 串流伺服器中實作安全措施時，可遵循以下最佳做法：

- 絕不要在未經驗證的情況下信任傳入的請求。
- 監察存取及錯誤，但不要記錄憑證或敏感輸入。
- 定期更新依賴項，以修補安全漏洞。

### 挑戰

在 MCP 串流伺服器中實作安全措施時，你會面對一些挑戰：

- 在安全性與開發便利性之間取得平衡
- 確保與不同用戶端環境相容

## 從 SSE 升級至 Streamable HTTP

對於使用舊版 HTTP+SSE 傳輸方式的應用程式，請遷移至 Streamable
HTTP。伺服器傳送事件 (SSE) 仍是 Streamable HTTP 中的一種回應格式。

### 為何要升級？

遠端 MCP 伺服器請使用現代化的 Streamable HTTP。SSE 仍可用於編碼
POST 回應中的進度；這並非保留已棄用的獨立 HTTP+SSE 傳輸方式或協定工作階段的理由。
保留已棄用的獨立 HTTP+SSE 傳輸方式或協定工作階段的理由。

### 遷移步驟

以下說明如何由 HTTP+SSE 遷移至 Streamable HTTP：

- <strong>更新伺服器</strong> 改用已簽入解決方案中展示的無狀態 HTTP 應用程式。
- <strong>固定客戶端使用</strong> 至 `2026-07-28` 並明確探索實際功能。
- <strong>附加進度回呼</strong> 至每個長時間執行的工具呼叫。
- <strong>測試線路合約</strong>: 請求中繼資料、路由標頭、完整結果、
  不支援的版本錯誤，以及 Host/Origin 檢查。

### 維持相容性

這些範例會拒絕舊版協商，而非靜默降級。
請同時遷移客戶端和伺服器。如果需要獨立的正式環境相容性
端點，請將其隔離並記錄其退役安排；它並不屬於這些採用目前規格的範例。
端點，請將其隔離並記錄其退役安排；它並不屬於這些採用目前規格的範例。

### 挑戰

遷移期間，請確保處理以下挑戰：

- 確保所有客戶端均已更新
- 處理通知傳送方式的差異

### 作業：自行建置串流 MCP 應用程式

**情境:**
建置一個 MCP 伺服器和客戶端；伺服器會處理項目清單 (例如檔案或文件) 並為每個已處理的項目傳送通知。客戶端應在收到每則通知時立即顯示。

**步驟:**

1. 實作一個伺服器工具，用來處理清單並為每個項目傳送通知。
2. 實作一個客戶端，使用每次呼叫專屬的進度回呼來顯示更新。
3. 執行伺服器和客戶端來測試你的實作，並觀察通知。

[解決方案](./solution/README.md)

## 摘要

Streamable HTTP 會傳送獨立完整的請求，並可在請求執行期間傳回進度
通知。本機迴圈測試範例在部署至遠端之前，
需要額外的安全控制。

## 檢查你的理解

請求範圍的進度通知會在哪裏收到？在產生這些通知的請求所對應的回應串流中，
並且會在最終回應之前收到。

## 延伸閱讀及下一步

如要繼續探索 MCP 串流並擴展知識，本節會提供更多資源，以及建置更進階應用程式的建議後續步驟。

### 延伸閱讀

- [Microsoft：在 .NET 中讀取 HTTP 回應串流](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft：伺服器傳送事件 (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft：ASP.NET Core 中的 CORS](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests：串流請求](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### 下一步

- 嘗試建置更進階的 MCP 工具，利用串流進行即時分析、聊天或協同編輯。
- 探索將 MCP 串流整合至前端框架 (例如 React、Vue 等) 以即時更新 UI。
- 下一篇： [使用 MCP Inspector 偵錯](../13-mcp-inspector/README.md).
- 選讀： [使用 Microsoft Foundry Toolkit](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->