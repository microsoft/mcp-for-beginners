# 可串流 HTTP 與 Model Context Protocol (MCP)

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 初級。 **預計時間:** 45–90 分鐘，不包括設定時間。
**先修課程:** [stdio 傳輸](../05-stdio-server/README.md) 及
對 HTTP 的基本認識。

**學習路徑:** [上一課：stdio 傳輸](../05-stdio-server/README.md) |
[下一課：MCP Inspector](../13-mcp-inspector/README.md).

本課介紹如何使用 Streamable HTTP 進行串流。本地範例會使用
迴環位址上的 HTTP；遠端部署則需要 HTTPS，以及適當的授權
和網絡控制措施。你將了解傳輸方式、進度通知，以及
如何從舊式 HTTP+SSE 傳輸方式遷移。

## 你將學到的內容

- 為部署選擇 stdio 或 Streamable HTTP。
- 說明限定於請求的進度通知。
- 執行本地 HTTP 範例，並識別遠端部署所需的控制措施。

> [!NOTE]
> 儲存庫內的解決方案以 **MCP 規格 `2026-07-28`**.
> 目前的 Streamable HTTP 請求均為自包含請求
> POST 請求包含 `MCP-Protocol-Version` 及 `Mcp-Method` 標頭，並在
> `Mcp-Name` 有需要時使用。請參閱
> [MCP 有何變更：2026-07-28 規格](../../01-CoreConcepts/mcp-2026-07-28.md)
> 再於新的實作中使用這些範例。

## MCP 中的傳輸機制與串流

本節將探討 MCP 中可用的不同傳輸機制，以及它們在實現用戶端與伺服器之間即時通訊串流功能方面所擔當的角色。

### 甚麼是傳輸機制？

傳輸機制定義用戶端與伺服器之間如何交換資料。MCP 支援多種傳輸類型，以滿足不同環境和需求：

- **stdio**: 標準輸入/輸出，適用於本地工具及命令列工具。簡單易用，但不適合網頁或雲端環境。
- **HTTP+SSE**: 舊式遠端傳輸方式，已在 MCP 中棄用， `2025-03-26`
    並由 Streamable HTTP 取代。新實作請勿使用。
- **Streamable HTTP**: 現代化的 HTTP 串流傳輸方式，支援通知且擴展性更佳。建議用於大部分正式環境及雲端情境。

### 比較表

請查看以下比較表，了解這些傳輸機制之間的差異：

| 傳輸方式 | 狀態 | 通知 | 典型用途 |
|---|---|---|---|
| stdio | 現行 | 有 | 本地子程序 |
| HTTP+SSE | 已棄用 | 有 | 舊式遠端實作 |
| Streamable HTTP | 現行 | 有 | 遠端及雲端伺服器 |

> **提示:** 選擇合適的傳輸方式會影響效能、擴展性和使用者體驗。 **Streamable HTTP** 建議用於現代化、可擴展且適合雲端的應用程式。

標準傳輸方式為 stdio 和 Streamable HTTP。HTTP+SSE 只會出現在
較舊的範例中。

## 串流：概念與動機

了解串流的基本概念及其背後動機，是實作有效即時通訊系統的重要基礎。

<strong>串流</strong> 是網絡程式設計中的一種技術，讓資料以細小、易於管理的區塊，或以一連串事件的形式傳送和接收，而不必等待整個回應準備就緒。以下情況尤其適用：

- 大型檔案或資料集。
- 即時更新 (例如聊天、進度列).
- 需要讓使用者隨時了解進度的長時間運算。

以下是串流的基本須知：

- 資料會逐步傳送，而非一次全部傳送。
- 用戶端可在資料送達時進行處理。
- 降低感知延遲，改善使用者體驗。

### 為何使用串流？

使用串流的原因如下：

- 使用者可立即獲得回饋，而非只在最後才收到
- 支援即時應用程式和反應靈敏的使用者介面
- 更有效地運用網絡及運算資源

### 範例：現行 MCP 與一般 HTTP 串流

Python 範例使用現行 MCP。下方簡短的 Java WebFlux 比較範例
屬於一般 HTTP， **並非 MCP 實作；**: 其 GET 端點
並未實作探索、工具或請求中繼資料。如需完整的現行
Java MCP 實作，請使用 [伺服器與用戶端指南](solution/java/README.md),
該範例會在一次 `calculate` 工具呼叫期間回報進度。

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

伺服器會在傳回一個完整工具結果前，發出三則進度通知。
SDK 會管理 POST 回應串流，並將進度與相應的
呼叫回調關聯。無須使用 `requests` 或 FastAPI 依賴項。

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

- 使用 Spring Boot 的反應式技術堆疊，配合 `Flux` 進行串流
- `ServerSentEvent` 提供結構化事件串流，並使用事件類型
- `WebClient` 配合 `bodyToFlux()` 實現反應式串流消費
- `delayElements()` 模擬事件之間的處理時間
- 事件可使用類型 (`info`, `result`) 以方便用戶端處理

### 比較：傳統串流與 MCP 串流

傳統方式與 MCP 中的串流運作方式，可按如下方式比較：

| 功能                | 傳統 HTTP 串流         | MCP 串流 (通知)      |
|------------------------|-------------------------------|-------------------------------------|
| 主要回應          | 分塊                       | 結束時一次傳回                      |
| 進度更新       | 以資料區塊傳送           | 以通知傳送               |
| 用戶端要求    | 必須處理串流           | 每次呼叫的 SDK 進度回調      |
| 用途               | 大型檔案、AI 文字串流 | 限定於請求的進度             |

### 建議

請根據用戶端合約，選擇一般 HTTP 端點（例如 Java `/calculate`
比較範例）或 MCP。一般端點或適用於
簡單資料串流；MCP 進度通知則有助於回報
長時間工具呼叫的狀態，同時將最終結果分開傳送。

## MCP 中的串流

在 MCP 中，最終工具回應仍然是一個完整的 JSON-RPC 結果。
請求執行期間，其回應串流可以傳送
`notifications/progress` 與該請求進度權杖相關聯的訊息。

### 運作方式

主要結果仍會以單一回應傳送。不過，在處理期間可以傳送獨立訊息通知用戶端，並即時更新狀態。用戶端必須能夠處理並顯示這些通知。

### 練習：接收限定於請求的進度

啟動 [本地 Python 伺服器](./solution/python/README.md)。此用戶端
會使用儲存庫內的 `process_files` 工具，而非假設外部
託管服務支援現行規格。資料不會離開迴環位址。

啟用 CPython 3.13.17 及虛擬環境後，安裝 SDK：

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

預期會收到三次逐步增加的進度更新，然後是完整的檔案結果。
此腳本會檢查 `is_error` 因為即使 HTTP 請求成功，工具仍可能失敗。
進度屬於此 POST 回應；無須持續的協定工作階段、
獨立 GET 串流或工作階段識別碼。

## 甚麼是通知？

我們提到了「通知」，在 MCP 的語境中是甚麼意思？

通知是一種 JSON-RPC 訊息，不含 `id` 而且不會
收到回應。MCP 使用通知傳遞進度、取消操作及
其他單向事件。

MCP `2026-07-28` 不設初始化交握，也不使用
`notifications/initialized`。SDK 會在每項操作中獨立傳送請求中繼資料
。

通知的 JSON 訊息如下：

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

用戶端會在發起請求的中繼資料中提供進度權杖。
請使用 SDK 進度回調，而不要自行建立權杖。
進度並非頻外通道：它屬於進行中的請求。
如需診斷，請使用 stdio 的 stderr，或 OpenTelemetry 等結構化可觀測性工具，
而不要使用已棄用的協定 Logging 功能。

## 在 MCP 中實作通知

要在 MCP 中實作通知，你需要設定伺服器端和用戶端，以處理即時更新。這樣應用程式便能在長時間操作期間向使用者提供即時回饋。

### 伺服器端：傳送通知

先從伺服器端開始。在 MCP 中，你可以定義工具，讓工具在處理請求時傳送通知。伺服器會使用 context 物件， (通常會透過 `ctx`) 向用戶端傳送訊息。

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
`ctx.report_progress(...)` 使用 `notifications/progress`；它不會使用
已棄用的 logging 回調。

請保持啟用 HTTP 回應串流以傳送進度，並在呼叫工具時提供
`progress_callback` 。儲存庫內的伺服器會按如下方式執行：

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

在此 .NET 範例中， `ProcessFiles` 工具以 `[McpServerTool]` 屬性標記，並在處理每個檔案時向用戶端傳送三則進度通知。SDK 會自動注入 `IProgress<ProgressNotificationValue>` 參數 (它不會出現在工具的輸入結構描述中)，而每次 `progress.Report(...)` 呼叫都會向用戶端傳送一則 `notifications/progress` 訊息。

如要在 .NET MCP 伺服器中啟用通知，請確保使用來自 `ModelContextProtocol.AspNetCore` 套件的 Streamable HTTP 傳輸：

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
`show_progress` 會處理呼叫的進度。明確進行線路探索，以載入
伺服器的功能，然後再 `call_tool`；SDK 會將更新與發起的請求
關聯。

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
處理常式至 `CallToolAsync`。SDK 會為請求附加進度權杖，
並將相符的 `notifications/progress` 訊息轉送至該處理常式。
回調的排程方式可能會影響輸出的顯示時間。至於其他通知
類型，你可以註冊處理常式，並使用 `client.RegisterNotificationHandler(...)`.

對於 Streamable HTTP，請保持啟用回應串流，並為請求提供進度
回調。stdio 亦支援通知。

## 進度通知與情境

本節將說明 MCP 中進度通知的概念、其重要性，以及如何使用 Streamable HTTP 實作。你亦會找到一項實踐作業，以鞏固所學。

進度通知是伺服器在長時間操作期間傳送給用戶端的即時訊息。伺服器不必等到整個程序完成才回應，而是會持續向用戶端更新目前狀態。這能提升透明度和使用者體驗，亦有助於除錯。

**範例:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### 如何實作進度通知

以下說明如何在 MCP 中實作進度通知：

- **在伺服器端:** 使用 `ctx.report_progress(progress, total, message)` 在處理每個項目時傳送，
  然後才傳回最終結果。
- **在用戶端:** 實作訊息處理常式，監聽並顯示收到的通知。此處理常式會區分通知與最終結果。

此 [練習](#exercise-consume-request-scoped-progress) 包含完整的
Python 用戶端，並連結至其伺服器。

## 安全性注意事項

實作任何伺服器時，安全性都應是首要考量；使用 MCP 中的 Streamable HTTP 等 HTTP 傳輸方式時尤其如此。

使用 HTTP 傳輸方式實作 MCP 伺服器時，安全性至關重要，必須仔細留意多種攻擊途徑和防護機制。

### 概覽

透過 HTTP 公開 MCP 伺服器時，安全性至關重要。Streamable HTTP 會帶來新的攻擊面，因此需要仔細設定。

以下是一些重要的安全性注意事項：

- **Host 和 Origin 驗證**: 請驗證 HTTP Host，以及傳輸方式要求的任何 `Origin`
  標頭，以協助防範 DNS 重新繫結攻擊。
  Origin 檢查不等同於驗證；非瀏覽器用戶端可以省略該標頭。
- <strong>繫結至迴環位址</strong>: 本地開發時，請繫結至迴環位址
  例如 `127.0.0.1` 而非公開網絡介面。
- <strong>驗證</strong>: 請實作驗證機制 (例如 API 金鑰、OAuth) 以用於正式環境部署。
- **CORS**: 設定跨來源資源共享 (CORS) 政策，以限制存取。
- **HTTPS**: 在正式環境中使用 HTTPS 加密流量。

### 最佳做法

此外，實作 MCP 串流伺服器時，還應遵循以下安全性最佳做法：

- 未經驗證，切勿信任傳入的請求。
- 監察存取及錯誤，但不要記錄憑證或敏感輸入。
- 定期更新依賴項，以修補安全漏洞。

### 挑戰

在 MCP 串流伺服器中實作安全性時，你會遇到以下挑戰：

- 在安全性與開發便利性之間取得平衡
- 確保與各種用戶端環境相容

## 從 SSE 升級至 Streamable HTTP

對於使用舊版 HTTP+SSE 傳輸的應用程式，請遷移至 Streamable
HTTP。伺服器傳送事件 (SSE) 仍是 Streamable HTTP 中的一種回應格式。

### 為何要升級？

遠端 MCP 伺服器請使用新式 Streamable HTTP。SSE 仍可在 POST 回應中
傳送進度；這並非保留已棄用的獨立 HTTP+SSE 傳輸或協定工作階段的理由。
（此處為空）

### 遷移步驟

以下說明如何從 HTTP+SSE 遷移至 Streamable HTTP：

- <strong>更新伺服器</strong> 改用已納入存放庫的解決方案中所示的無狀態 HTTP 應用程式。
- <strong>固定用戶端版本</strong> 至 `2026-07-28` 並明確探索實際功能。
- <strong>附加進度回呼</strong> 至每次長時間執行的工具呼叫。
- <strong>測試線路合約</strong>: 要求中繼資料、路由標頭、完整結果、
  不支援的版本錯誤，以及 Host 和/Origin 檢查。

### 維持相容性

這些範例會拒絕舊版交涉，而非靜默降級。
請一併遷移用戶端和伺服器。如果需要獨立的正式環境相容端點，
請將其隔離並記錄其退役安排；這並非這些現行規格範例的一部分。
（此處為空）

### 挑戰

遷移期間，請確保處理以下挑戰：

- 確保所有用戶端均已更新
- 處理通知傳送方式的差異

### 作業：自行建構串流 MCP 應用程式

**情境:**
建構一個 MCP 伺服器和用戶端；伺服器會處理一份項目清單， (例如檔案或文件，) 並為每個已處理的項目傳送通知。用戶端應在收到每則通知時立即顯示。

**步驟:**

1. 實作一個處理項目清單並逐項傳送通知的伺服器工具。
2. 實作一個用戶端，使用每次呼叫專屬的進度回呼來顯示更新。
3. 執行伺服器和用戶端以測試實作，並觀察通知。

[解決方案](./solution/README.md)

## 摘要

Streamable HTTP 會傳送獨立完整的要求，並可在要求執行期間傳回進度
通知。本機迴路範例在部署至遠端環境前，
需要額外的安全控制。

## 檢查你的理解

要求範圍內的進度通知會在哪裡收到？在產生這些通知的要求
所使用的回應串流中，並且在最終回應之前。

## 延伸閱讀與下一步

若要繼續探索 MCP 串流並擴展知識，本節提供額外資源和建議的後續步驟，助你建構更進階的應用程式。

### 延伸閱讀

- [Microsoft：在 .NET 中讀取 HTTP 回應串流](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft：伺服器傳送事件 (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft：ASP.NET Core 中的 CORS](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests：串流要求](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### 下一步

- 嘗試建構更進階的 MCP 工具，運用串流進行即時分析、聊天或協作編輯。
- 探索將 MCP 串流整合至前端框架 (例如 React、Vue 等) 以即時更新使用者介面。
- 下一步： [使用 MCP Inspector 進行偵錯](../13-mcp-inspector/README.md).
- 選用： [使用 Microsoft Foundry Toolkit](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->