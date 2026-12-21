# Model Context Protocol सह Streamable HTTP (MCP)

हा धडा यासाठी आहे [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** प्रारंभिक. **नियोजनासाठी अंदाजित वेळ:** सेटअप वगळता ४५–९० मिनिटे.
**पूर्वअट:** [stdio transport](../05-stdio-server/README.md) आणि
HTTP ची मूलभूत ओळख.

**प्रवास:** [मागील: stdio transport](../05-stdio-server/README.md) |
[पुढील: MCP Inspector](../13-mcp-inspector/README.md).

या धड्यात Streamable HTTP द्वारे streaming ची ओळख करून दिली आहे. स्थानिक उदाहरणांमध्ये
loopback वरील HTTP वापरले आहे; दूरस्थ deployment साठी HTTPS आणि योग्य authorization
तसेच नेटवर्क नियंत्रणांची आवश्यकता असते. तुम्ही transports, progress notifications आणि
जुन्या HTTP+SSE transport मधून स्थलांतर यांचा अभ्यास कराल.

## तुम्ही काय शिकाल

- deployment साठी stdio आणि Streamable HTTP यांपैकी निवड करा.
- request-scoped progress notifications समजावून सांगा.
- स्थानिक HTTP उदाहरण चालवा आणि दूरस्थ deployment साठी आवश्यक नियंत्रणे ओळखा.

> [!NOTE]
> रिपॉझिटरीमध्ये समाविष्ट केलेली उत्तरे याला लक्ष्य करतात **MCP तपशील `2026-07-28`**.
> सध्याच्या Streamable HTTP विनंत्या स्वयंपूर्ण असतात
> सह POST विनंत्या `MCP-Protocol-Version` आणि `Mcp-Method` हेडर्स, तसेच
> `Mcp-Name` आवश्यक असल्यास. पाहा
> [MCP मध्ये काय बदलले: 2026-07-28 चे तपशील](../../01-CoreConcepts/mcp-2026-07-28.md)
> नवीन अंमलबजावणीत ही उदाहरणे वापरण्यापूर्वी.

## MCP मधील Transport Mechanisms आणि Streaming

या विभागात MCP मध्ये उपलब्ध असलेल्या विविध transport mechanisms आणि क्लायंट व सर्व्हर यांच्यातील रिअल-टाइम संवादासाठी streaming क्षमता सक्षम करण्यात त्यांची भूमिका पाहिली आहे.

### Transport Mechanism म्हणजे काय?

Transport mechanism क्लायंट आणि सर्व्हर यांच्यात डेटाची देवाणघेवाण कशी होते हे ठरवते. वेगवेगळ्या वातावरणांच्या आणि आवश्यकतांच्या पूर्ततेसाठी MCP अनेक transport प्रकारांना समर्थन देते:

- **stdio**: मानक इनपुट/आउटपुट; स्थानिक आणि CLI-आधारित साधनांसाठी योग्य. सोपे, परंतु वेब किंवा क्लाउडसाठी योग्य नाही.
- **HTTP+SSE**: जुना दूरस्थ transport, MCP मध्ये कालबाह्य घोषित `2025-03-26`
    आणि त्याची जागा Streamable HTTP ने घेतली आहे. नवीन अंमलबजावणींसाठी याचा वापर करू नका.
- **Streamable HTTP**: सूचनांना समर्थन देणारा आणि अधिक चांगली विस्तारक्षमता असलेला आधुनिक HTTP-आधारित streaming transport. बहुतेक उत्पादन आणि क्लाउड परिस्थितींसाठी शिफारस केलेला.

### तुलना सारणी

या transport mechanisms मधील फरक समजून घेण्यासाठी खालील तुलना सारणी पाहा:

| Transport | स्थिती | सूचना | सामान्य वापर |
|---|---|---|---|
| stdio | सध्याचा | होय | स्थानिक subprocesses |
| HTTP+SSE | कालबाह्य घोषित | होय | जुन्या दूरस्थ अंमलबजावण्या |
| Streamable HTTP | सध्याचा | होय | दूरस्थ आणि क्लाउड सर्व्हर्स |

> **टीप:** योग्य transport निवडल्याने कार्यक्षमता, विस्तारक्षमता आणि वापरकर्ता अनुभवावर परिणाम होतो. **Streamable HTTP** आधुनिक, विस्तारक्षम आणि क्लाउडसाठी सज्ज अनुप्रयोगांसाठी शिफारस केलेला आहे.

मानक transports म्हणजे stdio आणि Streamable HTTP. HTTP+SSE फक्त
जुन्या उदाहरणांमध्ये दिसतो.

## Streaming: संकल्पना आणि प्रेरणा

प्रभावी रिअल-टाइम संवाद प्रणाली अंमलात आणण्यासाठी streaming मागील मूलभूत संकल्पना आणि प्रेरणा समजून घेणे आवश्यक आहे.

**Streaming** हे नेटवर्क प्रोग्रामिंगमधील असे तंत्र आहे ज्यामुळे संपूर्ण प्रतिसाद तयार होण्याची वाट न पाहता डेटा लहान, व्यवस्थापनीय भागांमध्ये किंवा घटनांच्या क्रमाने पाठवता आणि प्राप्त करता येतो. हे विशेषतः पुढील गोष्टींसाठी उपयुक्त आहे:

- मोठ्या फायली किंवा डेटासेट.
- रिअल-टाइम अद्यतने (उदा., चॅट, प्रगती पट्ट्या).
- वापरकर्त्याला माहिती देत राहायचे असेल अशी दीर्घकाळ चालणारी गणना.

उच्च स्तरावर streaming बद्दल तुम्हाला या गोष्टी माहीत असाव्यात:

- डेटा एकदम न येता टप्प्याटप्प्याने वितरित होतो.
- डेटा येताच क्लायंट त्यावर प्रक्रिया करू शकतो.
- जाणवणारा विलंब कमी होतो आणि वापरकर्ता अनुभव सुधारतो.

### Streaming का वापरावे?

Streaming वापरण्याची कारणे पुढीलप्रमाणे आहेत:

- वापरकर्त्यांना केवळ शेवटीच नव्हे, तर लगेच प्रतिसाद मिळतो
- रिअल-टाइम अनुप्रयोग आणि प्रतिसादक्षम UIs सक्षम होतात
- नेटवर्क आणि संगणकीय संसाधनांचा अधिक कार्यक्षम वापर

### उदाहरण: सध्याचे MCP आणि सर्वसाधारण HTTP streaming

Python उदाहरणात सध्याचे MCP वापरले आहे. Java WebFlux ची संक्षिप्त तुलना
खाली सर्वसाधारण HTTP आहे, **MCP ची अंमलबजावणी नाही**: त्याचा GET endpoint
discovery, tools किंवा विनंतीचा metadata अंमलात आणत नाही. पूर्ण आणि सध्याच्या
Java MCP अंमलबजावणींसाठी, वापरा [server आणि client मार्गदर्शक](solution/java/README.md),
जे एका `calculate` tool call दरम्यान progress कळवते.

#### Python

**सर्व्हर (Python, अधिकृत MCP HTTP app वापरून):**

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

**क्लायंट (Python, अधिकृत MCP client वापरून):**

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

एक संपूर्ण tool result परत करण्यापूर्वी सर्व्हर progress च्या तीन सूचना पाठवतो.
SDK POST प्रतिसादाच्या stream चे व्यवस्थापन करते आणि progress ला
विनंतीच्या callback शी जोडते. यासाठी `requests` किंवा FastAPI अवलंबित्वाची गरज नाही.

#### Java

**सर्व्हर (Java, Spring Boot आणि Server-Sent Events वापरून):**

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

**क्लायंट (Java, Spring WebFlux WebClient वापरून):**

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

**Java अंमलबजावणीविषयीच्या नोंदी:**

- Spring Boot चा reactive stack वापरतो, ज्यामध्ये `Flux` streaming साठी
- `ServerSentEvent` घटनांच्या प्रकारांसह संरचित event streaming पुरवते
- `WebClient` याच्या मदतीने `bodyToFlux()` reactive streaming वापरणे शक्य होते
- `delayElements()` घटनांमधील प्रक्रिया वेळेचे अनुकरण करते
- घटनांचे प्रकार असू शकतात (`info`, `result`) क्लायंटकडून अधिक चांगल्या हाताळणीसाठी

### तुलना: पारंपरिक Streaming आणि MCP Streaming

पारंपरिक पद्धतीने streaming कसे कार्य करते आणि MCP मध्ये ते कसे कार्य करते यातील फरक पुढीलप्रमाणे दाखवता येतो:

| वैशिष्ट्य                | पारंपरिक HTTP Streaming         | MCP Streaming (सूचना)      |
|------------------------|-------------------------------|-------------------------------------|
| मुख्य प्रतिसाद          | खंडांमध्ये                       | एकच, शेवटी                      |
| प्रगती अद्यतने       | डेटा खंडांप्रमाणे पाठवली जातात           | सूचनांप्रमाणे पाठवली जातात               |
| क्लायंटच्या आवश्यकता    | stream वर प्रक्रिया करणे आवश्यक           | प्रत्येक विनंतीसाठी SDK progress callback      |
| वापराची परिस्थिती               | मोठ्या फायली, AI token streams | विनंतीशी निगडित progress             |

### शिफारसी

Java `/calculate`
तुलनेप्रमाणे सर्वसाधारण HTTP endpoint आणि MCP यांपैकी क्लायंटच्या करारानुसार निवडा. सर्वसाधारण endpoint
सोप्या data streams साठी योग्य असू शकतो; MCP progress notifications मुळे
अंतिम निकाल वेगळा ठेवून दीर्घकाळ चालणाऱ्या tool calls ची स्थिती कळवता येते.

## MCP मधील Streaming

MCP मध्ये, अंतिम tool प्रतिसाद हा संपूर्ण JSON-RPC निकालच राहतो.
विनंती सुरू असताना, तिच्या प्रतिसादाचा stream यातून पाठवू शकतो
`notifications/progress` त्या विनंतीच्या progress token शी संबंधित संदेश.

### हे कसे कार्य करते

मुख्य निकाल अजूनही एकाच प्रतिसादात पाठवला जातो. मात्र, प्रक्रियेदरम्यान स्वतंत्र संदेश म्हणून सूचना पाठवता येतात आणि त्यामुळे क्लायंटला रिअल-टाइममध्ये अद्यतनित करता येते. क्लायंटला या सूचना हाताळता आणि दाखवता आल्या पाहिजेत.

### सराव: विनंतीशी निगडित progress वापरणे

सुरू करा [स्थानिक Python सर्व्हर](./solution/python/README.md)हा क्लायंट
रिपॉझिटरीमध्ये समाविष्ट केलेले `process_files` tool वापरतो; सध्याच्या तपशीलांना बाह्य
होस्ट केलेली सेवा समर्थन देते असे गृहीत धरत नाही. कोणताही डेटा loopback च्या बाहेर जात नाही.

CPython 3.13.17 आणि सक्रिय virtual environment वापरून SDK स्थापित करा:

```sh
python -m pip install "mcp==2.3.0"
```

हे म्हणून जतन करा `progress_client.py` आणि चालवा `python progress_client.py`:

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

तीन वाढत्या progress अद्यतनांनंतर संपूर्ण फाइलचा निकाल मिळण्याची अपेक्षा ठेवा.
ही स्क्रिप्ट तपासते `is_error` कारण HTTP यशस्वी झाले तरी tool अयशस्वी होऊ शकते.
Progress हा या POST प्रतिसादाचाच भाग असतो; कायमस्वरूपी protocol session,
स्वतंत्र GET stream किंवा session identifier आवश्यक नाही.

## सूचना म्हणजे काय?

आपण “सूचना” असे म्हटले; MCP च्या संदर्भात त्याचा अर्थ काय?

सूचना हा असा JSON-RPC संदेश असतो ज्यामध्ये `id` नसतो आणि
त्याला प्रतिसाद मिळत नाही. MCP progress, रद्दीकरण आणि
इतर एकमार्गी घटनांसाठी सूचनांचा वापर करते.

MCP `2026-07-28` यामध्ये initialization handshake किंवा
`notifications/initialized`नसतो. SDK प्रत्येक operation वर विनंतीचा metadata स्वतंत्रपणे पाठवते
.

JSON संदेश म्हणून सूचना अशा दिसते:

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

सुरुवातीच्या विनंतीच्या metadata मध्ये क्लायंट progress token पुरवतो.
टोकन स्वतः तयार करण्याऐवजी SDK progress callbacks वापरा.
Progress हा out-of-band channel नाही: तो सक्रिय विनंतीशी संबंधित असतो.
निदानासाठी, stdio सह stderr किंवा
OpenTelemetry सारखी संरचित observability वापरा; कालबाह्य protocol Logging सुविधा वापरू नका.

## MCP मध्ये सूचना अंमलात आणणे

MCP मध्ये सूचना अंमलात आणण्यासाठी, रिअल-टाइम अद्यतने हाताळता येतील अशी सर्व्हर आणि क्लायंट या दोन्ही बाजूंची व्यवस्था करावी लागते. त्यामुळे दीर्घकाळ चालणाऱ्या प्रक्रियांदरम्यान तुमचा अनुप्रयोग वापरकर्त्यांना त्वरित प्रतिसाद देऊ शकतो.

### सर्व्हर बाजू: सूचना पाठवणे

सर्व्हर बाजूपासून सुरुवात करूया. MCP मध्ये, विनंत्यांवर प्रक्रिया करताना सूचना पाठवू शकणारी tools तुम्ही परिभाषित करता. सर्व्हर context object वापरतो (सामान्यतः `ctx`) क्लायंटला संदेश पाठवण्यासाठी.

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

हे `process_files` tool फायलींवर प्रक्रिया करताना progress कळवते.
`ctx.report_progress(...)` पाठवते `notifications/progress`; ते
कालबाह्य logging callback वापरत नाही.

Progress साठी HTTP प्रतिसादाचे streaming सुरू ठेवा आणि
`progress_callback` tool कॉल करताना पुरवा. रिपॉझिटरीमधील सर्व्हर पुढीलप्रमाणे चालतो:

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

या .NET उदाहरणात, `ProcessFiles` tool ला `[McpServerTool]` attribute दिलेले आहे आणि प्रत्येक फाइलवर प्रक्रिया करताना ते क्लायंटला progress च्या तीन सूचना पाठवते. SDK आपोआप `IProgress<ProgressNotificationValue>` पॅरामीटर समाविष्ट करते (तो tool च्या इनपुट schema मध्ये दिसत नाही)आणि प्रत्येक `progress.Report(...)` call क्लायंटला `notifications/progress` संदेश पाठवते.

.NET MCP सर्व्हरमध्ये सूचना सक्षम करण्यासाठी, तुम्ही `ModelContextProtocol.AspNetCore` पॅकेजमधील Streamable HTTP transport वापरत असल्याची खात्री करा:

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

### क्लायंट बाजू: सूचना प्राप्त करणे

क्लायंटने संदेश येताच त्यांवर प्रक्रिया करून त्या दाखवण्यासाठी message handler अंमलात आणला पाहिजे.

#### Python

मध्ये [सरावाचा क्लायंट](#exercise-consume-request-scoped-progress),
`show_progress` call मधील progress हाताळतो. स्पष्ट wire discovery द्वारे
सर्व्हरची capabilities स्थापित केली जातात; त्यानंतर `call_tool`SDK अद्यतनांना
सुरुवातीच्या विनंतीशी जोडते.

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

या .NET उदाहरणात, क्लायंट एक `IProgress<ProgressNotificationValue>`
handler `CallToolAsync`ला पुरवतो. SDK विनंतीला progress token जोडते
आणि जुळणारे `notifications/progress` संदेश त्या handler कडे पाठवते.
Callback चे scheduling आउटपुट कधी दिसेल यावर परिणाम करू शकते. इतर प्रकारच्या सूचनांसाठी,
handler नोंदवू शकता. `client.RegisterNotificationHandler(...)`.

Streamable HTTP साठी प्रतिसादाचे streaming सुरू ठेवा आणि विनंतीवर progress
callback द्या. Stdio देखील सूचनांना समर्थन देते.

## Progress Notifications आणि परिस्थिती

या विभागात MCP मधील progress notifications ची संकल्पना, त्यांचे महत्त्व आणि Streamable HTTP वापरून त्यांची अंमलबजावणी कशी करावी हे स्पष्ट केले आहे. तुमचे आकलन पक्के करण्यासाठी एक व्यावहारिक असाइनमेंटही दिले आहे.

Progress notifications हे दीर्घकाळ चालणाऱ्या प्रक्रियांदरम्यान सर्व्हरकडून क्लायंटला पाठवले जाणारे रिअल-टाइम संदेश आहेत. संपूर्ण प्रक्रिया पूर्ण होण्याची वाट पाहण्याऐवजी, सर्व्हर क्लायंटला सध्याच्या स्थितीबद्दल अद्ययावत ठेवतो. यामुळे पारदर्शकता आणि वापरकर्ता अनुभव सुधारतो तसेच debugging सोपे होते.

**उदाहरण:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### Progress Notifications कशा अंमलात आणाव्यात

MCP मध्ये progress notifications अशा प्रकारे अंमलात आणता येतात:

- **सर्व्हरवर:** वापरा `ctx.report_progress(progress, total, message)` प्रत्येक घटकावर प्रक्रिया होत असताना
  अंतिम निकाल परत करण्यापूर्वी.
- **क्लायंटवर:** संदेश येताच ते ऐकून दाखवणारा message handler अंमलात आणा. हा handler सूचना आणि अंतिम निकाल यांत फरक ओळखतो.

या [सरावात](#exercise-consume-request-scoped-progress) संपूर्ण
Python क्लायंट आणि त्याच्या सर्व्हरची लिंक समाविष्ट आहे.

## सुरक्षा विचार

कोणताही सर्व्हर अंमलात आणताना सुरक्षा सर्वोच्च प्राधान्य असले पाहिजे; विशेषतः MCP मधील Streamable HTTP सारखे HTTP-आधारित transports वापरताना.

HTTP-आधारित transports सह MCP सर्व्हर अंमलात आणताना, अनेक आक्रमण मार्ग आणि संरक्षण यंत्रणांकडे काळजीपूर्वक लक्ष देणे आवश्यक असते; त्यामुळे सुरक्षा अत्यंत महत्त्वाची ठरते.

### आढावा

HTTP द्वारे MCP सर्व्हर उपलब्ध करताना सुरक्षा अत्यावश्यक आहे. Streamable HTTP मुळे आक्रमणासाठी नवे मार्ग निर्माण होतात आणि काळजीपूर्वक कॉन्फिगरेशन आवश्यक असते.

सुरक्षेसंबंधी काही महत्त्वाच्या बाबी पुढीलप्रमाणे:

- **Host आणि Origin validation**: HTTP host आणि आवश्यक असल्यास कोणतेही `Origin`
  header तपासा; यामुळे DNS rebinding पासून संरक्षण मिळण्यास मदत होते.
  Origin तपासणी ही authentication नाही; non-browser क्लायंट हा header वगळू शकतात.
- **Loopback binding**: स्थानिक विकासासाठी, loopback address शी bind करा
  उदाहरणार्थ `127.0.0.1` सार्वजनिक interface ऐवजी.
- **Authentication**: Authentication अंमलात आणा (उदा., API keys, OAuth) उत्पादन deployment साठी.
- **CORS**: Cross-Origin Resource Sharing कॉन्फिगर करा (CORS) प्रवेश मर्यादित करणाऱ्या धोरणांसाठी.
- **HTTPS**: वाहतूक एन्क्रिप्ट करण्यासाठी उत्पादनात HTTPS वापरा.

### सर्वोत्तम पद्धती

याशिवाय, MCP streaming server मध्ये सुरक्षा अंमलात आणताना अनुसरण्यासाठी काही सर्वोत्तम पद्धती पुढीलप्रमाणे:

- आलेली विनंती तपासल्याशिवाय तिच्यावर कधीही विश्वास ठेवू नका.
- प्रमाणपत्रे किंवा संवेदनशील इनपुट नोंदविल्याशिवाय प्रवेश आणि त्रुटींवर लक्ष ठेवा.
- सुरक्षा त्रुटी दूर करण्यासाठी अवलंबित्वे नियमितपणे अद्ययावत करा.

### आव्हाने

MCP streaming सर्व्हर्समध्ये सुरक्षा अंमलात आणताना तुम्हाला काही आव्हानांना सामोरे जावे लागेल:

- सुरक्षा आणि विकासाची सुलभता यांचा समतोल राखणे
- विविध क्लायंट वातावरणांशी सुसंगतता सुनिश्चित करणे

## SSE वरून Streamable HTTP कडे स्थलांतर

लेगसी HTTP+SSE ट्रान्सपोर्ट वापरणाऱ्या अॅप्लिकेशन्सनी Streamable
HTTP. सर्व्हर-सेंट इव्हेंट्स (SSE) हे Streamable HTTP मधील प्रतिसादाचे स्वरूप म्हणून कायम राहतात.

### अपग्रेड का करावे?

रिमोट MCP सर्व्हरसाठी आधुनिक Streamable HTTP वापरा. SSE द्वारे
POST प्रतिसादातही प्रगतीची माहिती देता येते; पण त्यामुळे नापसंत केलेले स्वतंत्र
HTTP+SSE ट्रान्सपोर्ट किंवा प्रोटोकॉल सत्र कायम ठेवण्याचे कारण ठरत नाही.

### स्थलांतराची पावले

HTTP+SSE वरून Streamable HTTP कडे स्थलांतर कसे करायचे ते येथे दिले आहे:

- **सर्व्हर अद्ययावत करा** चेक-इन केलेल्या सोल्यूशनमध्ये दाखवलेल्या स्टेटलेस HTTP अॅपचा वापर करा.
- **क्लायंटला** या आवृत्तीवर `2026-07-28` निश्चित करा आणि प्रत्यक्ष क्षमता स्पष्टपणे शोधा.
- **प्रगतीसाठी कॉलबॅक जोडा** प्रत्येक दीर्घकाळ चालणाऱ्या टूल कॉलमध्ये.
- **वायर कॉन्ट्रॅक्टची चाचणी घ्या**: विनंतीचा मेटाडेटा, राउटिंग हेडर, पूर्ण परिणाम,
  असमर्थित आवृत्तीच्या त्रुटी आणि Host/Origin तपासण्या.

### सुसंगतता कायम ठेवणे

हे नमुने गुपचूप जुन्या पद्धतीकडे वळण्याऐवजी लेगसी निगोशिएशन नाकारतात.
क्लायंट आणि सर्व्हर एकत्र स्थलांतरित करा. उत्पादनासाठी स्वतंत्र सुसंगतता
एंडपॉइंट आवश्यक असल्यास, तो वेगळा ठेवा आणि तो कधी निवृत्त केला जाईल हे नोंदवा; तो
या वर्तमान-विनिर्देश नमुन्यांचा भाग नाही.

### आव्हाने

स्थलांतरादरम्यान पुढील आव्हानांचा विचार करा:

- सर्व क्लायंट अद्ययावत असल्याची खात्री करणे
- सूचना पोहोचवण्यातील फरक हाताळणे

### असाइनमेंट: स्वतःचे स्ट्रीमिंग MCP अॅप तयार करा

**परिस्थिती:**
असा MCP सर्व्हर आणि क्लायंट तयार करा, ज्यामध्ये सर्व्हर वस्तूंच्या यादीवर प्रक्रिया करतो (उदा., फाइल्स किंवा दस्तऐवज) आणि प्रत्येक प्रक्रिया केलेल्या वस्तूसाठी सूचना पाठवतो. सूचना आल्याबरोबर क्लायंटने त्या दाखवाव्यात.

**पायऱ्या:**

1. यादीवर प्रक्रिया करणारे आणि प्रत्येक वस्तूसाठी सूचना पाठवणारे सर्व्हर टूल लागू करा.
2. अपडेट्स दाखवण्यासाठी प्रत्येक कॉलसाठी स्वतंत्र प्रगती कॉलबॅक असलेला क्लायंट तयार करा.
3. सर्व्हर आणि क्लायंट दोन्ही चालवून, आणि सूचना पाहून तुमच्या अंमलबजावणीची चाचणी घ्या.

[सोल्यूशन](./solution/README.md)

## सारांश

Streamable HTTP स्वतंत्र विनंत्या पाठवते आणि विनंती सुरू असताना प्रगतीच्या
सूचना परत करू शकते. लोकल लूपबॅक उदाहरणांना रिमोटवर तैनात करण्यापूर्वी
अतिरिक्त सुरक्षा नियंत्रणांची आवश्यकता असते.

## तुमची समज तपासा

विनंतीच्या संदर्भातील प्रगतीच्या सूचना कुठे येतात? त्या निर्माण करणाऱ्या विनंतीच्या
प्रतिसाद प्रवाहात, अंतिम प्रतिसाद येण्यापूर्वी.

## अधिक वाचन आणि पुढे काय?

MCP स्ट्रीमिंगमधील तुमचा प्रवास पुढे सुरू ठेवण्यासाठी आणि ज्ञान वाढवण्यासाठी, अधिक प्रगत अॅप्लिकेशन्स तयार करण्याकरिता हा विभाग अतिरिक्त संसाधने आणि सुचवलेल्या पुढील पायऱ्या देतो.

### अधिक वाचन

- [Microsoft: .NET मध्ये HTTP प्रतिसाद प्रवाह वाचा](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: सर्व्हर-सेंट इव्हेंट्स (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: ASP.NET Core मधील CORS](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: स्ट्रीमिंग विनंत्या](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### पुढे काय?

- रिअल-टाइम विश्लेषण, चॅट किंवा सहयोगी संपादनासाठी स्ट्रीमिंग वापरणारी अधिक प्रगत MCP टूल्स तयार करून पाहा.
- MCP स्ट्रीमिंगचे फ्रंटएंड फ्रेमवर्कसोबत एकत्रीकरण करून पाहा (React, Vue इत्यादी) लाइव्ह UI अपडेट्ससाठी.
- पुढे: [MCP Inspector वापरून डीबगिंग](../13-mcp-inspector/README.md).
- ऐच्छिक: [Microsoft Foundry Toolkit वापरा](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->