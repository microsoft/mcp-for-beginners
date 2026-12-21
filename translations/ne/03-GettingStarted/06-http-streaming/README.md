# Model Context Protocol सँग Streamable HTTP (MCP)

यो पाठ्यसामग्री लक्षित छ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** सुरुआती। **योजना अनुमान:** सेटअपबाहेक ४५–९० मिनेट।
**पूर्वसर्त:** [stdio transport](../05-stdio-server/README.md) र
HTTP सम्बन्धी आधारभूत परिचय।

**यात्रा:** [अघिल्लो: stdio transport](../05-stdio-server/README.md) |
[अर्को: MCP Inspector](../13-mcp-inspector/README.md).

यस पाठमा Streamable HTTP मार्फत स्ट्रिमिङको परिचय दिइन्छ। स्थानीय उदाहरणहरूमा
लुपब्याकमा HTTP प्रयोग गरिएको छ; टाढाको डिप्लोयमेन्टका लागि HTTPS र उपयुक्त प्राधिकरण
तथा नेटवर्क नियन्त्रण आवश्यक हुन्छ। तपाईंले transport, प्रगति सूचना र
पुरानो HTTP+SSE transport बाट स्थानान्तरणबारे जान्नुहुनेछ।

## तपाईंले के सिक्नुहुनेछ

- डिप्लोयमेन्टका लागि stdio र Streamable HTTP मध्ये छनोट गर्नुहोस्।
- अनुरोध-सीमित प्रगति सूचनाहरू व्याख्या गर्नुहोस्।
- स्थानीय HTTP उदाहरण चलाउनुहोस् र टाढाको डिप्लोयमेन्टका लागि आवश्यक नियन्त्रणहरू पहिचान गर्नुहोस्।

> [!NOTE]
> रिपोजिटरीमा समावेश गरिएका समाधानहरू लक्षित छन् **MCP Specification `2026-07-28`**.
> हालका Streamable HTTP अनुरोधहरू आफैँमा पूर्ण हुन्छन्
> POST अनुरोधहरू, जसमा `MCP-Protocol-Version` र `Mcp-Method` हेडरहरू हुन्छन्, साथै
> `Mcp-Name` आवश्यक परेमा। नयाँ कार्यान्वयनमा यी उदाहरण प्रयोग गर्नुअघि हेर्नुहोस्
> [MCP मा के परिवर्तन भयो: 2026-07-28 को Specification](../../01-CoreConcepts/mcp-2026-07-28.md)
> ।

## MCP मा Transport Mechanism र स्ट्रिमिङ

यस खण्डमा MCP मा उपलब्ध विभिन्न transport mechanism र क्लाइन्ट तथा सर्भरबीच वास्तविक समयमा सञ्चार गर्न स्ट्रिमिङ क्षमता सक्षम पार्न तिनले खेल्ने भूमिका हेरिन्छ।

### Transport Mechanism के हो?

Transport mechanism ले क्लाइन्ट र सर्भरबीच डेटा कसरी आदानप्रदान हुन्छ भनेर परिभाषित गर्छ। विभिन्न वातावरण र आवश्यकता अनुरूप MCP ले धेरै transport प्रकारहरू समर्थन गर्छ:

- **stdio**: मानक इनपुट/आउटपुट, स्थानीय र CLI-आधारित उपकरणहरूका लागि उपयुक्त। सरल भए पनि वेब वा क्लाउडका लागि उपयुक्त छैन।
- **HTTP+SSE**: MCP मा खारेज गरिएको पुरानो टाढाको transport, `2025-03-26`
    जसलाई Streamable HTTP ले प्रतिस्थापन गरेको छ। नयाँ कार्यान्वयनमा यसको प्रयोग नगर्नुहोस्।
- **Streamable HTTP**: सूचना र राम्रो स्केलेबिलिटी समर्थन गर्ने आधुनिक HTTP-आधारित स्ट्रिमिङ transport। अधिकांश उत्पादन तथा क्लाउड परिदृश्यका लागि सिफारिस गरिन्छ।

### तुलना तालिका

यी transport mechanism बीचको भिन्नता बुझ्न तलको तुलना तालिका हेर्नुहोस्:

| Transport | स्थिति | सूचनाहरू | सामान्य प्रयोग |
|---|---|---|---|
| stdio | हालको | हो | स्थानीय subprocess |
| HTTP+SSE | खारेज गरिएको | हो | पुराना टाढाका कार्यान्वयनहरू |
| Streamable HTTP | हालको | हो | टाढाका र क्लाउड सर्भरहरू |

> **सुझाव:** उपयुक्त transport छनोटले कार्यसम्पादन, स्केलेबिलिटी र प्रयोगकर्ता अनुभवमा असर गर्छ। **Streamable HTTP** आधुनिक, स्केलेबल र क्लाउडका लागि तयार अनुप्रयोगहरूमा सिफारिस गरिन्छ।

मानक transport हरू stdio र Streamable HTTP हुन्। HTTP+SSE भने
पुराना उदाहरणहरूमा मात्र देखिन्छ।

## स्ट्रिमिङ: अवधारणा र यसको कारण

प्रभावकारी वास्तविक-समय सञ्चार प्रणाली कार्यान्वयन गर्न स्ट्रिमिङका आधारभूत अवधारणा र त्यसका कारण बुझ्नु आवश्यक छ।

**स्ट्रिमिङ** नेटवर्क प्रोग्रामिङको एउटा प्रविधि हो, जसले सम्पूर्ण प्रतिक्रिया तयार नहुँदासम्म पर्खनुको सट्टा डेटालाई साना, व्यवस्थापन गर्न सकिने टुक्रा वा घटनाहरूको शृङ्खलाका रूपमा पठाउन र प्राप्त गर्न दिन्छ। यो विशेष गरी उपयोगी हुन्छ:

- ठूला फाइल वा डेटासेटहरूका लागि।
- वास्तविक-समयका अद्यावधिकहरू (जस्तै, च्याट वा प्रगति पट्टीहरू).
- प्रयोगकर्तालाई जानकारी दिइरहन चाहिने लामो समय चल्ने गणनाहरूका लागि।

उच्च तहमा स्ट्रिमिङबारे तपाईंले जान्नुपर्ने कुरा:

- डेटा एकैपटक होइन, क्रमशः पठाइन्छ।
- क्लाइन्टले डेटा आइपुग्दै गर्दा प्रशोधन गर्न सक्छ।
- अनुभूत हुने विलम्ब घटाउँछ र प्रयोगकर्ता अनुभव सुधार्छ।

### स्ट्रिमिङ किन प्रयोग गर्ने?

स्ट्रिमिङ प्रयोग गर्नुका कारणहरू यस्ता छन्:

- प्रयोगकर्ताले अन्त्यमा मात्र होइन, तुरुन्तै प्रतिक्रिया पाउँछन्
- वास्तविक-समयका अनुप्रयोग र छरिता UI सक्षम बनाउँछ
- नेटवर्क र कम्प्युट स्रोतहरूको अझ प्रभावकारी प्रयोग

### उदाहरण: हालको MCP र सामान्य HTTP स्ट्रिमिङ

Python उदाहरणले हालको MCP प्रयोग गर्छ। Java WebFlux को छोटो तुलना
तलको उदाहरण सामान्य HTTP हो, **MCP कार्यान्वयन होइन**: यसको GET endpoint ले
discovery, tools वा अनुरोधको metadata कार्यान्वयन गर्दैन। हालका पूर्ण
Java MCP कार्यान्वयनहरूका लागि प्रयोग गर्नुहोस् [server and client guide](solution/java/README.md),
जसले एउटा `calculate` tool call का क्रममा प्रगति रिपोर्ट गर्छ।

#### Python

**सर्भर (Python, आधिकारिक MCP HTTP app प्रयोग गरेर):**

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

**क्लाइन्ट (Python, आधिकारिक MCP client प्रयोग गरेर):**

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

सर्भरले एउटा पूर्ण tool नतिजा फर्काउनुअघि तीनवटा प्रगति सूचना पठाउँछ।
SDK ले POST प्रतिक्रिया स्ट्रिम व्यवस्थापन गर्छ र प्रगतिलाई
कलको callback सँग जोड्छ। `requests` वा FastAPI निर्भरता आवश्यक छैन।

#### Java

**सर्भर (Java, Spring Boot र Server-Sent Events प्रयोग गरेर):**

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

**क्लाइन्ट (Java, Spring WebFlux WebClient प्रयोग गरेर):**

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

**Java कार्यान्वयनसम्बन्धी टिप्पणीहरू:**

- Spring Boot को reactive stack प्रयोग गर्छ, जसमा `Flux` स्ट्रिमिङका लागि
- `ServerSentEvent` event type सहितको संरचित event streaming उपलब्ध गराउँछ
- `WebClient` मार्फत `bodyToFlux()` reactive streaming उपभोग गर्न सक्षम बनाउँछ
- `delayElements()` घटनाहरूबीचको प्रशोधन समयको अनुकरण गर्छ
- घटनाहरूका प्रकार हुन सक्छन् (`info`, `result`) क्लाइन्टले अझ राम्रोसँग व्यवस्थापन गर्न सकून् भनेर

### तुलना: परम्परागत स्ट्रिमिङ र MCP स्ट्रिमिङ

परम्परागत तरिकामा स्ट्रिमिङ कसरी चल्छ र MCP मा कसरी चल्छ भन्ने भिन्नता यसरी देखाउन सकिन्छ:

| विशेषता                | परम्परागत HTTP स्ट्रिमिङ         | MCP स्ट्रिमिङ (सूचनाहरू)      |
|------------------------|-------------------------------|-------------------------------------|
| मुख्य प्रतिक्रिया          | टुक्र्याइएको                       | अन्त्यमा एकपटक                      |
| प्रगति अद्यावधिकहरू       | डेटा खण्डका रूपमा पठाइन्छ           | सूचनाका रूपमा पठाइन्छ               |
| क्लाइन्टका आवश्यकताहरू    | स्ट्रिम प्रशोधन गर्नुपर्छ           | प्रति-अनुरोध SDK प्रगति callback      |
| प्रयोगको अवस्था               | ठूला फाइल, AI token स्ट्रिमहरू | अनुरोध-सीमित प्रगति             |

### सिफारिसहरू

सामान्य HTTP endpoint, जस्तै Java `/calculate`
तुलना, र MCP मध्ये क्लाइन्टको सम्झौताका आधारमा छनोट गर्नुहोस्। सामान्य endpoint
सरल डेटा स्ट्रिमका लागि उपयुक्त हुन सक्छ; MCP का प्रगति सूचनाले
अन्तिम नतिजालाई अलग राख्दै लामो समय चल्ने tool call को स्थिति रिपोर्ट गर्न मद्दत गर्छ।

## MCP मा स्ट्रिमिङ

MCP मा अन्तिम tool प्रतिक्रिया पूर्ण JSON-RPC नतिजा नै रहन्छ।
अनुरोध चलिरहेको बेला यसको प्रतिक्रिया स्ट्रिमले
`notifications/progress` त्यस अनुरोधको प्रगति token सँग सम्बन्धित सन्देशहरू बोक्न सक्छ।

### यसले कसरी काम गर्छ

मुख्य नतिजा अझै पनि एउटै प्रतिक्रियाका रूपमा पठाइन्छ। तर प्रशोधन चलिरहँदा छुट्टाछुट्टै सन्देशका रूपमा सूचना पठाएर क्लाइन्टलाई वास्तविक समयमा अद्यावधिक गर्न सकिन्छ। क्लाइन्टले यी सूचनाहरू सम्हाल्न र देखाउन सक्नुपर्छ।

### अभ्यास: अनुरोध-सीमित प्रगति प्राप्त गर्नुहोस्

सुरु गर्नुहोस् [स्थानीय Python सर्भर](./solution/python/README.md)। यो क्लाइन्ट
रिपोजिटरीमा समावेश गरिएको `process_files` tool प्रयोग गर्छ; बाह्य
होस्ट गरिएको सेवाले हालको specification समर्थन गर्छ भनेर मान्दैन। कुनै डेटा लुपब्याकबाहिर जाँदैन।

CPython 3.13.17 र सक्रिय virtual environment प्रयोग गरी SDK स्थापना गर्नुहोस्:

```sh
python -m pip install "mcp==2.3.0"
```

यस रूपमा सुरक्षित गर्नुहोस् `progress_client.py` र चलाउनुहोस् `python progress_client.py`:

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

तीनवटा बढ्दो प्रगति अद्यावधिकपछि पूर्ण फाइल नतिजा आउने अपेक्षा गर्नुहोस्।
स्क्रिप्टले जाँच गर्छ `is_error` किनकि HTTP सफल भए पनि tool असफल हुन सक्छ।
प्रगति यो POST प्रतिक्रियाकै हो; स्थायी protocol session,
छुट्टै GET stream वा session identifier आवश्यक पर्दैन।

## सूचना के हो?

हामीले “सूचना” भन्यौँ, MCP को सन्दर्भमा यसको अर्थ के हो?

सूचना भनेको JSON-RPC सन्देश हो, जसमा `id` हुँदैन र
प्रतिक्रिया प्राप्त हुँदैन। MCP ले प्रगति, रद्दीकरण र
अन्य एकतर्फी घटनाका लागि सूचना प्रयोग गर्छ।

MCP `2026-07-28` मा initialization handshake वा
`notifications/initialized`छैन। SDK ले प्रत्येक कार्यमा अनुरोधको metadata छुट्टै पठाउँछ
।

JSON सन्देशका रूपमा सूचना यस्तो देखिन्छ:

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

सुरुआती अनुरोधको metadata मा क्लाइन्टले प्रगति token उपलब्ध गराउँछ।
token हातैले बनाउनुको सट्टा SDK को प्रगति callback प्रयोग गर्नुहोस्।
प्रगति बाह्य च्यानल होइन: यो सक्रिय अनुरोधकै अंश हो।
डायग्नोस्टिक्सका लागि stdio सँग stderr वा
OpenTelemetry जस्ता संरचित observability प्रयोग गर्नुहोस्; खारेज गरिएको protocol Logging सुविधा होइन।

## MCP मा सूचना कार्यान्वयन

MCP मा सूचना कार्यान्वयन गर्न, वास्तविक-समयका अद्यावधिकहरू सम्हाल्ने गरी सर्भर र क्लाइन्ट दुवै पक्ष सेटअप गर्नुपर्छ। यसले लामो समय चल्ने कामका क्रममा अनुप्रयोगले प्रयोगकर्तालाई तुरुन्तै प्रतिक्रिया दिन मद्दत गर्छ।

### सर्भर-पक्ष: सूचना पठाउने

सर्भर पक्षबाट सुरु गरौँ। MCP मा अनुरोध प्रशोधन गर्दा सूचना पठाउन सक्ने tools परिभाषित गरिन्छ। सर्भरले context object प्रयोग गर्छ (सामान्यतः `ctx`) क्लाइन्टलाई सन्देश पठाउन।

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

यो `process_files` tool ले फाइलहरू प्रशोधन गर्दा प्रगति रिपोर्ट गर्छ।
`ctx.report_progress(...)` यसले पठाउँछ `notifications/progress`; यसले
खारेज गरिएको logging callback प्रयोग गर्दैन।

प्रगतिका लागि HTTP प्रतिक्रिया स्ट्रिमिङ सक्षम राख्नुहोस्, र tool बोलाउँदा
`progress_callback` उपलब्ध गराउनुहोस्। रिपोजिटरीमा समावेश गरिएको सर्भर यसरी चल्छ:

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

यस .NET उदाहरणमा `ProcessFiles` tool लाई `[McpServerTool]` attribute ले चिनो लगाइएको छ र प्रत्येक फाइल प्रशोधन गर्दा क्लाइन्टलाई तीनवटा प्रगति सूचना पठाउँछ। SDK ले `IProgress<ProgressNotificationValue>` प्यारामिटर स्वतः समावेश गर्छ (यो tool को इनपुट schema मा देखिँदैन)र प्रत्येक `progress.Report(...)` कलले क्लाइन्टलाई एउटा `notifications/progress` सन्देश पठाउँछ।

आफ्नो .NET MCP सर्भरमा सूचना सक्षम गर्न, तपाईंले `ModelContextProtocol.AspNetCore` package बाट Streamable HTTP transport प्रयोग गरिरहनुभएको छ भनी निश्चित गर्नुहोस्:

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

### क्लाइन्ट-पक्ष: सूचना प्राप्त गर्ने

आउँदै गरेका सूचनाहरू प्रशोधन र प्रदर्शन गर्न क्लाइन्टले message handler कार्यान्वयन गर्नुपर्छ।

#### Python

यस [अभ्यासको क्लाइन्टमा](#exercise-consume-request-scoped-progress),
`show_progress` कलको प्रगति सम्हालिन्छ। स्पष्ट wire discovery ले
अघि सर्भरका क्षमता दर्ता गर्छ; `call_tool`SDK ले अद्यावधिकहरूलाई
सुरुआती अनुरोधसँग जोड्छ।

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

यस .NET उदाहरणमा क्लाइन्टले एउटा `IProgress<ProgressNotificationValue>`
handler, `CallToolAsync`लाई दिन्छ। SDK ले अनुरोधमा प्रगति token थप्छ
र मेल खाने `notifications/progress` सन्देशहरू उक्त handler मा पठाउँछ।
callback को समयतालिकाले आउटपुट कहिले देखिन्छ भन्नेमा असर गर्न सक्छ। अन्य सूचना
प्रकारका लागि, तपाईंले handler दर्ता गर्न सक्नुहुन्छ `client.RegisterNotificationHandler(...)`.

Streamable HTTP मा प्रतिक्रिया स्ट्रिमिङ सक्षम राख्नुहोस् र अनुरोधमा प्रगति
callback उपलब्ध गराउनुहोस्। Stdio ले पनि सूचनाहरू समर्थन गर्छ।

## प्रगति सूचनाहरू र परिदृश्यहरू

यस खण्डमा MCP मा प्रगति सूचनाको अवधारणा, तिनको महत्त्व र Streamable HTTP प्रयोग गरी कार्यान्वयन गर्ने तरिका व्याख्या गरिएको छ। आफ्नो बुझाइ बलियो बनाउन यहाँ व्यावहारिक अभ्यास पनि छ।

प्रगति सूचनाहरू लामो समय चल्ने कामका क्रममा सर्भरबाट क्लाइन्टमा पठाइने वास्तविक-समयका सन्देश हुन्। सम्पूर्ण प्रक्रिया पूरा हुने समय पर्खनुको सट्टा, सर्भरले हालको स्थितिबारे क्लाइन्टलाई अद्यावधिक गरिरहन्छ। यसले पारदर्शिता र प्रयोगकर्ता अनुभव सुधार्छ तथा डिबगिङ सजिलो बनाउँछ।

**उदाहरण:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### प्रगति सूचना कसरी कार्यान्वयन गर्ने

MCP मा प्रगति सूचना यसरी कार्यान्वयन गर्न सकिन्छ:

- **सर्भरमा:** प्रयोग गर्नुहोस् `ctx.report_progress(progress, total, message)` प्रत्येक वस्तु प्रशोधन हुँदा, अन्तिम नतिजा फर्काउनुअघि
  ।
- **क्लाइन्टमा:** आउँदै गरेका सूचनाहरू सुन्ने र देखाउने message handler कार्यान्वयन गर्नुहोस्। यो handler ले सूचना र अन्तिम नतिजाबीच भिन्नता छुट्याउँछ।

यस [अभ्यासमा](#exercise-consume-request-scoped-progress) पूर्ण
Python क्लाइन्ट र त्यसको सर्भरको लिङ्क समावेश छन्।

## सुरक्षा विचारहरू

कुनै पनि सर्भर कार्यान्वयन गर्दा सुरक्षालाई सर्वोच्च प्राथमिकता दिनुपर्छ, विशेष गरी MCP मा Streamable HTTP जस्ता HTTP-आधारित transport प्रयोग गर्दा।

HTTP-आधारित transport प्रयोग गरेर MCP सर्भर कार्यान्वयन गर्दा, विभिन्न आक्रमणका मार्ग र सुरक्षा संयन्त्रमा सावधानीपूर्वक ध्यान दिनुपर्ने भएकाले सुरक्षा अत्यन्त महत्त्वपूर्ण हुन्छ।

### अवलोकन

HTTP मार्फत MCP सर्भर सार्वजनिक गर्दा सुरक्षा अत्यावश्यक हुन्छ। Streamable HTTP ले नयाँ आक्रमण सतहहरू थप्छ र सावधानीपूर्वक कन्फिगरेसन आवश्यक पार्छ।

यहाँ विचार गर्नुपर्ने केही मुख्य सुरक्षा पक्ष छन्:

- **Host र Origin प्रमाणीकरण**: DNS rebinding विरुद्ध सुरक्षा गर्न HTTP host र कुनै पनि `Origin`
  header लाई transport को आवश्यकता अनुसार प्रमाणीकरण गर्नुहोस्।
  Origin जाँच प्रमाणीकरण होइन; ब्राउजरबाहेकका क्लाइन्टले यो header नपठाउन सक्छन्।
- **लुपब्याकमा बाँध्ने**: स्थानीय विकासका लागि लुपब्याक ठेगानामा bind गर्नुहोस्
  जस्तै `127.0.0.1` सार्वजनिक interface मा होइन।
- **प्रमाणीकरण**: प्रमाणीकरण लागू गर्नुहोस् (जस्तै, API key वा OAuth) उत्पादन डिप्लोयमेन्टका लागि।
- **CORS**: Cross-Origin Resource Sharing कन्फिगर गर्नुहोस् (CORS) पहुँच सीमित गर्ने नीतिहरू।
- **HTTPS**: ट्राफिक गुप्तिकरण गर्न उत्पादनमा HTTPS प्रयोग गर्नुहोस्।

### उत्तम अभ्यासहरू

थप रूपमा, आफ्नो MCP स्ट्रिमिङ सर्भरको सुरक्षा कार्यान्वयन गर्दा पालना गर्नुपर्ने केही उत्तम अभ्यासहरू यस्ता छन्:

- प्रमाणीकरण नगरी आउने अनुरोधलाई कहिल्यै विश्वास नगर्नुहोस्।
- प्रमाणपत्र वा संवेदनशील इनपुट लग नगरी पहुँच र त्रुटिहरू अनुगमन गर्नुहोस्।
- सुरक्षा कमजोरीहरू सुधार्न निर्भरताहरू नियमित रूपमा अद्यावधिक गर्नुहोस्।

### चुनौतीहरू

MCP स्ट्रिमिङ सर्भरमा सुरक्षा कार्यान्वयन गर्दा तपाईंले केही चुनौती सामना गर्नुहुनेछ:

- सुरक्षा र विकासको सहजताबीच सन्तुलन कायम गर्ने
- विभिन्न क्लाइन्ट वातावरणसँग अनुकूलता सुनिश्चित गर्ने

## SSE बाट Streamable HTTP मा स्तरोन्नति

पुरानो HTTP+SSE ट्रान्सपोर्ट प्रयोग गर्ने अनुप्रयोगहरूका लागि, Streamable
HTTP मा सार्नुहोस्। Server-Sent Events (SSE) Streamable HTTP भित्र अझै पनि प्रतिक्रिया ढाँचा नै रहन्छन्।

### किन अपग्रेड गर्ने?

रिमोट MCP सर्भरहरूका लागि आधुनिक Streamable HTTP प्रयोग गर्नुहोस्। SSE ले
POST प्रतिक्रियामा प्रगति जनाउन अझै सक्छ; यो हटाइएको
स्वतन्त्र HTTP+SSE ट्रान्सपोर्ट वा प्रोटोकल सत्र कायम राख्ने कारण होइन।

### माइग्रेसनका चरणहरू

HTTP+SSE बाट Streamable HTTP मा कसरी माइग्रेट गर्ने भन्ने यहाँ छ:

- **सर्भर अपडेट गर्नुहोस्** चेक-इन गरिएको समाधानमा देखाइएको स्टेटलेस HTTP एप प्रयोग गर्न।
- **क्लाइन्टलाई पिन गर्नुहोस्** मा `2026-07-28` र वास्तविक क्षमताहरू स्पष्ट रूपमा पत्ता लगाउनुहोस्।
- **प्रगति कलब्याक जोड्नुहोस्** हरेक लामो समय लाग्ने टुल कलमा।
- **वायर कन्ट्र्याक्ट परीक्षण गर्नुहोस्**: अनुरोध मेटाडेटा, राउटिङ हेडरहरू, पूर्ण नतिजाहरू,
  असमर्थित संस्करणका त्रुटिहरू, र Host/Origin जाँचहरू।

### पछिल्लो संस्करणसँग अनुकूलता कायम राख्ने

यी नमुनाहरूले पुरानो नेगोशिएसनलाई चुपचाप डाउनग्रेड गर्नुको सट्टा अस्वीकार गर्छन्।
क्लाइन्ट र सर्भर दुवैलाई सँगै माइग्रेट गर्नुहोस्। यदि छुट्टै उत्पादन अनुकूलता
एन्डपोइन्ट आवश्यक छ भने, त्यसलाई अलग राख्नुहोस् र त्यसलाई कहिले हटाइने हो भनेर लेख्नुहोस्; यो
हालको विशिष्टीकरणअनुसारका यी नमुनाहरूको भाग होइन।

### चुनौतीहरू

माइग्रेसनका क्रममा निम्न चुनौतीहरू सम्बोधन गर्नुहोस्:

- सबै क्लाइन्ट अपडेट भएको सुनिश्चित गर्ने
- सूचना पठाउने तरिकामा भएका भिन्नताहरू व्यवस्थापन गर्ने

### असाइनमेन्ट: आफ्नै स्ट्रिमिङ MCP एप बनाउनुहोस्

**परिदृश्य:**
एउटा MCP सर्भर र क्लाइन्ट बनाउनुहोस्, जहाँ सर्भरले वस्तुहरूको सूची (जस्तै, फाइल वा कागजातहरू) प्रक्रिया गर्छ र प्रत्येक वस्तु प्रशोधन भएपछि सूचना पठाउँछ। क्लाइन्टले प्रत्येक सूचना प्राप्त हुनासाथ देखाउनुपर्छ।

**चरणहरू:**

1. सूची प्रशोधन गर्ने र प्रत्येक वस्तुका लागि सूचना पठाउने सर्भर टुल कार्यान्वयन गर्नुहोस्।
2. अपडेटहरू देखाउन प्रति-कल प्रगति कलब्याक भएको क्लाइन्ट कार्यान्वयन गर्नुहोस्।
3. सर्भर र क्लाइन्ट दुवै चलाएर आफ्नो कार्यान्वयन परीक्षण गर्नुहोस् र सूचनाहरू हेर्नुहोस्।

[समाधान](./solution/README.md)

## सारांश

Streamable HTTP ले आफैंमा पूर्ण अनुरोधहरू पठाउँछ र अनुरोध चलिरहेको बेला
प्रगति सूचनाहरू फर्काउन सक्छ। स्थानीय लुपब्याक उदाहरणहरूलाई रिमोट रूपमा डिप्लोय गर्नुअघि
थप सुरक्षा नियन्त्रणहरू आवश्यक पर्छन्।

## आफ्नो बुझाइ जाँच्नुहोस्

अनुरोधको दायरामा सीमित प्रगति सूचनाहरू कहाँ आउँछन्? तिनलाई उत्पन्न गर्ने अनुरोधको प्रतिक्रिया स्ट्रिममा,
अन्तिम प्रतिक्रियाअघि।

## थप पढाइ र अब के गर्ने?

MCP स्ट्रिमिङको यात्रा जारी राख्न र आफ्नो ज्ञान विस्तार गर्न, यस खण्डमा अझ उन्नत अनुप्रयोगहरू निर्माण गर्नका लागि थप स्रोतहरू र सुझाइएका आगामी कदमहरू दिइएका छन्।

### थप पढाइ

- [Microsoft: .NET मा HTTP प्रतिक्रिया स्ट्रिमहरू पढ्नुहोस्](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: Server-Sent Events (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: ASP.NET Core मा CORS](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: स्ट्रिमिङ अनुरोधहरू](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### अब के गर्ने?

- वास्तविक-समयको विश्लेषण, च्याट वा सहकार्यात्मक सम्पादनका लागि स्ट्रिमिङ प्रयोग गर्ने अझ उन्नत MCP टुलहरू बनाउन प्रयास गर्नुहोस्।
- फ्रन्टएन्ड फ्रेमवर्कहरूसँग MCP स्ट्रिमिङ एकीकृत गर्नेबारे अन्वेषण गर्नुहोस् (React, Vue आदि) प्रत्यक्ष UI अपडेटका लागि।
- अर्को: [MCP Inspector प्रयोग गरेर डिबग गर्ने](../13-mcp-inspector/README.md).
- ऐच्छिक: [Microsoft Foundry Toolkit प्रयोग गर्नुहोस्](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->