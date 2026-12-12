# 使用 Streamable HTTP 與 Model Context Protocol (MCP)

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 初學者。 **預估時間:** 45–90 分鐘，不含設定時間。
**先備知識:** [stdio 傳輸](../05-stdio-server/README.md) 以及
對 HTTP 的基本認識。

**學習路徑:** [上一課：stdio 傳輸](../05-stdio-server/README.md) |
[下一課：MCP Inspector](../13-mcp-inspector/README.md).

本課將介紹如何透過 Streamable HTTP 進行串流。本機範例使用
迴圈位址上的 HTTP；遠端部署則需要 HTTPS、適當的授權
和網路控管。你將了解傳輸方式、進度通知，以及
如何從較舊的 HTTP+SSE 傳輸方式遷移。

## 你將學到什麼

- 為部署情境選擇 stdio 或 Streamable HTTP。
- 說明以請求為範圍的進度通知。
- 執行本機 HTTP 範例，並了解遠端部署所需的控管措施。

> [!NOTE]
> 已納入版本控制的解決方案以 **MCP 規格 `2026-07-28`**.
> 目前的 Streamable HTTP 請求皆為自包含
> POST 請求，包含 `MCP-Protocol-Version` 和 `Mcp-Method` 標頭，以及
> `Mcp-Name` （如有需要）。請參閱
> [MCP 有哪些變更：2026-07-28 規格](../../01-CoreConcepts/mcp-2026-07-28.md)
> 再將這些範例用於新的實作。

## MCP 中的傳輸機制與串流

本節將探討 MCP 中可用的不同傳輸機制，以及它們如何支援用戶端與伺服器之間的即時通訊串流功能。

### 什麼是傳輸機制？

傳輸機制定義用戶端與伺服器如何交換資料。MCP 支援多種傳輸類型，以符合不同環境與需求：

- **stdio**: 標準輸入/輸出，適用於本機及 CLI 工具。簡單易用，但不適合網頁或雲端環境。
- **HTTP+SSE**: 舊版遠端傳輸方式，已在 MCP 中棄用 `2025-03-26`
    並由 Streamable HTTP 取代。新實作請勿使用。
- **Streamable HTTP**: 新式 HTTP 串流傳輸方式，支援通知且擴充性更佳。建議用於大多數正式環境與雲端情境。

### 比較表

請參閱下方的比較表，了解這些傳輸機制之間的差異：

| 傳輸方式 | 狀態 | 通知 | 典型用途 |
|---|---|---|---|
| stdio | 目前使用中 | 是 | 本機子程序 |
| HTTP+SSE | 已棄用 | 是 | 舊版遠端實作 |
| Streamable HTTP | 目前使用中 | 是 | 遠端與雲端伺服器 |

> **提示:** 選擇適當的傳輸方式會影響效能、擴充性和使用者體驗。 **Streamable HTTP** 適用於新式、可擴充且適合雲端的應用程式。

標準傳輸方式為 stdio 和 Streamable HTTP。HTTP+SSE 僅出現在
較舊的範例中。

## 串流：概念與動機

了解串流背後的基本概念與動機，是建置有效即時通訊系統的關鍵。

<strong>串流</strong> 是網路程式設計中的一種技術，可將資料分成小而易管理的區塊，或以一連串事件的形式傳送與接收，而不必等到整個回應準備好才處理。這在以下情況特別實用：

- 大型檔案或資料集。
- 即時更新 (例如聊天、進度列).
- 需要讓使用者掌握進度的長時間運算。

以下是串流的基本須知：

- 資料會逐步送達，而非一次全部送出。
- 用戶端可在資料送達時立即處理。
- 降低感知延遲並改善使用者體驗。

### 為什麼要使用串流？

使用串流的原因如下：

- 使用者能立即獲得回饋，而不是只能等到最後
- 支援即時應用程式與反應靈敏的 UI
- 更有效率地運用網路與運算資源

### 範例：目前的 MCP 與一般 HTTP 串流

Python 範例使用目前的 MCP。下方簡短的 Java WebFlux 比較範例
是一般 HTTP， **並非 MCP 實作；**: 其 GET 端點
未實作探索、工具或請求中繼資料。若要取得完整的目前版
Java MCP 實作，請使用 [伺服器與用戶端指南](solution/java/README.md),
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

伺服器會在傳回一個完整的工具結果前，回報三次進度通知。
SDK 會管理 POST 回應串流，並將進度與
呼叫的回呼連結。不需要 `requests` 或 FastAPI 相依項目。

#### Java

**伺服器 (Java，使用 Spring Boot 與 Server-Sent Events):**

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

**Java 實作注意事項:**

- 使用 Spring Boot 的反應式堆疊，搭配 `Flux` 進行串流
- `ServerSentEvent` 提供結構化事件串流，並使用事件類型
- `WebClient` 搭配 `bodyToFlux()` 支援反應式串流消費
- `delayElements()` 模擬事件之間的處理時間
- 事件可以有類型 (`info`, `result`) 以便用戶端更妥善地處理

### 比較：傳統串流與 MCP 串流

傳統串流與 MCP 串流的運作方式差異如下：

| 功能                | 傳統 HTTP 串流         | MCP 串流 (通知)      |
|------------------------|-------------------------------|-------------------------------------|
| 主要回應          | 分塊傳送                       | 在最後一次傳送                      |
| 進度更新       | 以資料區塊傳送           | 以通知傳送               |
| 用戶端需求    | 必須處理串流           | 每次呼叫的 SDK 進度回呼      |
| 用途               | 大型檔案、AI token 串流 | 以請求為範圍的進度             |

### 建議

請根據用戶端契約，選擇一般 HTTP 端點（例如 Java `/calculate`
比較範例）或 MCP。一般端點可能適用於
簡單的資料串流；MCP 進度通知則有助於回報
長時間工具呼叫的狀態，同時讓最終結果保持獨立。

## MCP 中的串流

在 MCP 中，最終工具回應仍是完整的 JSON-RPC 結果。
請求執行期間，其回應串流可以傳送與該請求進度權杖相關聯的
`notifications/progress` 訊息。

### 運作方式

主要結果仍以單一回應傳送。不過，處理期間可以另行傳送通知訊息，讓用戶端即時更新。用戶端必須能夠處理並顯示這些通知。

### 練習：接收以請求為範圍的進度

啟動 [本機 Python 伺服器](./solution/python/README.md)。這個用戶端
使用已納入版本控制的 `process_files` 工具，不會假設外部託管
服務支援目前規格。資料不會離開迴圈位址。

啟用虛擬環境並使用 CPython 3.13.17 時，請安裝 SDK：

```sh
python -m pip install "mcp==2.3.0"
```

將內容存成 `progress_client.py` 並執行 `python progress_client.py`:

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

預期會先收到三次逐步增加的進度更新，接著收到完整的檔案結果。
指令碼會檢查 `is_error` 因為即使 HTTP 成功，工具仍可能失敗。
進度屬於這個 POST 回應；不需要持續性的協定工作階段、
獨立的 GET 串流或工作階段識別碼。

## 什麼是通知？

我們提到「通知」，在 MCP 的脈絡中是什麼意思？

通知是不帶 `id` 且不會
收到回應的 JSON-RPC 訊息。MCP 使用通知來傳遞進度、取消請求和
其他單向事件。

MCP `2026-07-28` 沒有初始化交握，也沒有
`notifications/initialized`。SDK 會在每項操作中獨立傳送請求中繼資料。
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
請使用 SDK 進度回呼，而不要手動建立權杖。
進度不是頻外通道：它屬於目前作用中的請求。
診斷時，stdio 請使用 stderr，或使用 OpenTelemetry 等結構化可觀測性工具，
不要使用已棄用的協定 Logging 功能。

## 在 MCP 中實作通知

若要在 MCP 中實作通知，必須設定伺服器端與用戶端，以處理即時更新。如此一來，應用程式便能在長時間作業期間立即向使用者提供回饋。

### 伺服器端：傳送通知

先從伺服器端開始。在 MCP 中，你可以定義處理請求時能傳送通知的工具。伺服器會使用 context 物件 (（通常 `ctx`) ）向用戶端傳送訊息。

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
`ctx.report_progress(...)` 會傳送 `notifications/progress`；不會使用
已棄用的 logging 回呼。

請保持啟用 HTTP 回應串流以傳送進度，並在呼叫工具時提供
`progress_callback` 。已納入版本控制的伺服器執行方式如下：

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

在這個 .NET 範例中， `ProcessFiles` 工具會標註 `[McpServerTool]` 屬性，並在處理每個檔案時向用戶端傳送三次進度通知。SDK 會自動注入 `IProgress<ProgressNotificationValue>` 參數 (它不會出現在工具的輸入結構描述中)，而且每次 `progress.Report(...)` 呼叫都會向用戶端傳送 `notifications/progress` 訊息。

若要在 .NET MCP 伺服器中啟用通知，請確認使用來自 `ModelContextProtocol.AspNetCore` 套件的 Streamable HTTP 傳輸方式：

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
`show_progress` 中，會處理呼叫的進度。明確的線上探索會在
之前安裝伺服器的功能；SDK 會將更新關聯至 `call_tool`發起的請求。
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

在這個 .NET 範例中，用戶端會傳入 `IProgress<ProgressNotificationValue>`
處理常式給 `CallToolAsync`。SDK 會將進度權杖附加至請求
，並將相符的 `notifications/progress` 訊息路由至該處理常式。
回呼排程可能會影響輸出顯示的時機。若要處理其他通知
類型，可以使用 `client.RegisterNotificationHandler(...)`.

註冊處理常式。使用 Streamable HTTP 時，請保持啟用回應串流，並在請求中提供進度
回呼。stdio 也支援通知。

## 進度通知與情境

本節將說明 MCP 中進度通知的概念、其重要性，以及如何使用 Streamable HTTP 實作進度通知。你也會找到一項實作練習，幫助你鞏固所學。

進度通知是在長時間作業期間，從伺服器傳送至用戶端的即時訊息。不必等待整個處理流程結束，伺服器就能持續向用戶端更新目前狀態。這能提升透明度與使用者體驗，也讓除錯更容易。

**範例:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### 如何實作進度通知

以下說明如何在 MCP 中實作進度通知：

- **在伺服器端:** 使用 `ctx.report_progress(progress, total, message)` 來回報
  每個項目的處理進度，然後再傳回最終結果。
- **在用戶端:** 實作訊息處理常式，以接收並顯示到達的通知。此處理常式會區分通知與最終結果。

這個 [練習](#exercise-consume-request-scoped-progress) 包含完整的
Python 用戶端，以及其伺服器的連結。

## 安全性注意事項

安全性應是實作任何伺服器時的首要考量，尤其是使用 MCP 中 Streamable HTTP 這類 HTTP 傳輸方式時。

使用 HTTP 傳輸方式實作 MCP 伺服器時，安全性至關重要，必須審慎留意多種攻擊途徑與防護機制。

### 概覽

透過 HTTP 對外提供 MCP 伺服器時，安全性至關重要。Streamable HTTP 帶來新的攻擊面，因此需要謹慎設定。

以下是一些重要的安全性考量：

- **Host 與 Origin 驗證**: 驗證 HTTP Host，以及傳輸方式要求的任何 `Origin`
  標頭，以協助防範 DNS rebinding。
  Origin 檢查不等於驗證；非瀏覽器用戶端可以省略該標頭。
- <strong>繫結至迴圈位址</strong>: 本機開發時，請繫結至迴圈位址
  例如 `127.0.0.1` 而非公開介面。
- <strong>驗證</strong>: 請實作驗證機制 (例如 API 金鑰、OAuth) 以供正式環境部署使用。
- **CORS**: 設定跨來源資源共享 (CORS) 政策以限制存取。
- **HTTPS**: 在正式環境中使用 HTTPS 加密流量。

### 最佳實務

此外，實作 MCP 串流伺服器時，請遵循以下安全性最佳實務：

- 絕不在未驗證的情況下信任傳入的請求。
- 監控存取情況與錯誤，但不要記錄憑證或敏感輸入。
- 定期更新相依項目，以修補安全漏洞。

### 挑戰

實作 MCP 串流伺服器的安全性時，會面臨一些挑戰：

- 在安全性與開發便利性之間取得平衡
- 確保與各種用戶端環境相容

## 從 SSE 升級至 Streamable HTTP

對於使用舊版 HTTP+SSE 傳輸的應用程式，請遷移至 Streamable
HTTP。伺服器傳送事件 (SSE) 仍是 Streamable HTTP 中的一種回應格式。

### 為何要升級？

遠端 MCP 伺服器請使用新式 Streamable HTTP。SSE 仍可編碼
POST 回應中的進度；這並不是保留已棄用的獨立 HTTP+SSE
傳輸或通訊協定工作階段的理由。

### 遷移步驟

以下說明如何從 HTTP+SSE 遷移至 Streamable HTTP：

- <strong>更新伺服器</strong> 改用已納入解決方案的無狀態 HTTP 應用程式。
- <strong>固定用戶端版本</strong> 為 `2026-07-28` 並明確探索實際功能。
- <strong>附加進度回呼</strong> 至每次長時間執行的工具呼叫。
- <strong>測試線路合約</strong>: 要求中繼資料、路由標頭、完整結果、
  不支援的版本錯誤，以及 Host/Origin 檢查。

### 維持相容性

這些範例會拒絕舊版協商，而不會靜默降級。
請同時遷移用戶端和伺服器。如果需要獨立的正式環境相容性
端點，請將其隔離並記錄其淘汰時程；它並不屬於這些
符合目前規格的範例。

### 挑戰

遷移期間請務必處理下列挑戰：

- 確保所有用戶端都已更新
- 處理通知傳遞方式的差異

### 作業：打造自己的串流 MCP 應用程式

**情境:**
打造一個 MCP 伺服器和用戶端，讓伺服器處理一份項目清單 (例如檔案或文件) 並為每個已處理的項目傳送通知。用戶端應在每則通知抵達時立即顯示。

**步驟:**

1. 實作一項伺服器工具，用於處理清單並為每個項目傳送通知。
2. 實作用戶端，並為每次呼叫設定進度回呼以顯示更新。
3. 執行伺服器和用戶端來測試實作，並觀察通知。

[解決方案](./solution/README.md)

## 摘要

Streamable HTTP 會傳送自包含的要求，並可在要求執行期間
傳回進度通知。本機迴送範例在部署至遠端之前，
需要額外的安全性控制。

## 確認你的理解

要求範圍的進度通知會在哪裡抵達？在產生這些通知的要求所對應的回應串流中，
並且會在最終回應之前抵達。

## 延伸閱讀與下一步

若要繼續探索 MCP 串流並拓展知識，本節提供更多資源和建議的後續步驟，協助你打造更進階的應用程式。

### 延伸閱讀

- [Microsoft：在 .NET 中讀取 HTTP 回應串流](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft：伺服器傳送事件 (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft：ASP.NET Core 中的 CORS](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests：串流要求](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### 下一步

- 試著打造更進階的 MCP 工具，運用串流進行即時分析、聊天或協作編輯。
- 探索將 MCP 串流與前端架構整合 (React、Vue 等) 以即時更新 UI。
- 下一篇： [使用 MCP Inspector 偵錯](../13-mcp-inspector/README.md).
- 選用： [使用 Microsoft Foundry Toolkit](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->