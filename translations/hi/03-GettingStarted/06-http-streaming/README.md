# Model Context Protocol के साथ Streamable HTTP (MCP)

यह पाठ लक्षित है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** शुरुआती। **अनुमानित समय:** सेटअप को छोड़कर 45–90 मिनट।
**पूर्वापेक्षा:** [stdio ट्रांसपोर्ट](../05-stdio-server/README.md) और
HTTP की बुनियादी जानकारी।

**यात्रा:** [पिछला: stdio ट्रांसपोर्ट](../05-stdio-server/README.md) |
[अगला: MCP Inspector](../13-mcp-inspector/README.md).

इस पाठ में Streamable HTTP के साथ स्ट्रीमिंग का परिचय दिया गया है। स्थानीय उदाहरणों में
लूपबैक पर HTTP का उपयोग किया गया है; दूरस्थ परिनियोजन के लिए HTTPS और उचित प्राधिकरण
तथा नेटवर्क नियंत्रण आवश्यक हैं। आप ट्रांसपोर्ट, प्रगति सूचनाओं और पुराने HTTP+SSE ट्रांसपोर्ट से
माइग्रेशन के बारे में जानेंगे।

## आप क्या सीखेंगे

- परिनियोजन के लिए stdio और Streamable HTTP में से चुनें।
- अनुरोध-विशिष्ट प्रगति सूचनाओं को समझाएँ।
- स्थानीय HTTP उदाहरण चलाएँ और दूरस्थ परिनियोजन के लिए आवश्यक नियंत्रण पहचानें।

> [!NOTE]
> चेक-इन किए गए समाधान इनके लिए हैं **MCP विनिर्देश `2026-07-28`**.
> वर्तमान Streamable HTTP अनुरोध अपने आप में संपूर्ण होते हैं
> POST अनुरोधों में `MCP-Protocol-Version` और `Mcp-Method` हेडर होते हैं, साथ ही
> `Mcp-Name` जहाँ आवश्यक हो। देखें
> [MCP में क्या बदला है: 2026-07-28 का विनिर्देश](../../01-CoreConcepts/mcp-2026-07-28.md)
> नए कार्यान्वयन में इन उदाहरणों का उपयोग करने से पहले।

## MCP में ट्रांसपोर्ट तंत्र और स्ट्रीमिंग

यह अनुभाग MCP में उपलब्ध विभिन्न ट्रांसपोर्ट तंत्रों और क्लाइंट तथा सर्वर के बीच रियल-टाइम संचार के लिए स्ट्रीमिंग क्षमताएँ सक्षम करने में उनकी भूमिका का पता लगाता है।

### ट्रांसपोर्ट तंत्र क्या है?

ट्रांसपोर्ट तंत्र यह निर्धारित करता है कि क्लाइंट और सर्वर के बीच डेटा का आदान-प्रदान कैसे किया जाता है। अलग-अलग परिवेशों और आवश्यकताओं के अनुरूप MCP कई ट्रांसपोर्ट प्रकारों का समर्थन करता है:

- **stdio**: मानक इनपुट/आउटपुट, स्थानीय और CLI-आधारित टूल के लिए उपयुक्त। सरल, लेकिन वेब या क्लाउड के लिए उपयुक्त नहीं।
- **HTTP+SSE**: पुराना दूरस्थ ट्रांसपोर्ट, MCP में अप्रचलित `2025-03-26`
    और इसकी जगह Streamable HTTP ने ले ली है। नए कार्यान्वयन में इसका उपयोग न करें।
- **Streamable HTTP**: आधुनिक HTTP-आधारित स्ट्रीमिंग ट्रांसपोर्ट, जो सूचनाओं और बेहतर स्केलेबिलिटी का समर्थन करता है। अधिकांश प्रोडक्शन और क्लाउड परिदृश्यों के लिए अनुशंसित।

### तुलना तालिका

इन ट्रांसपोर्ट तंत्रों के बीच अंतर समझने के लिए नीचे दी गई तुलना तालिका देखें:

| ट्रांसपोर्ट | स्थिति | सूचनाएँ | सामान्य उपयोग |
|---|---|---|---|
| stdio | वर्तमान | हाँ | स्थानीय उपप्रक्रियाएँ |
| HTTP+SSE | अप्रचलित | हाँ | पुराने दूरस्थ कार्यान्वयन |
| Streamable HTTP | वर्तमान | हाँ | दूरस्थ और क्लाउड सर्वर |

> **सुझाव:** सही ट्रांसपोर्ट चुनने से प्रदर्शन, स्केलेबिलिटी और उपयोगकर्ता अनुभव प्रभावित होते हैं। **आधुनिक, स्केलेबल और क्लाउड-तैयार अनुप्रयोगों के लिए** Streamable HTTP की अनुशंसा की जाती है।

मानक ट्रांसपोर्ट stdio और Streamable HTTP हैं। HTTP+SSE केवल
पुराने उदाहरणों में दिखाई देता है।

## स्ट्रीमिंग: अवधारणाएँ और उद्देश्य

प्रभावी रियल-टाइम संचार प्रणालियाँ लागू करने के लिए स्ट्रीमिंग की मूल अवधारणाओं और उद्देश्यों को समझना आवश्यक है।

**स्ट्रीमिंग** नेटवर्क प्रोग्रामिंग की एक ऐसी तकनीक है जिसमें पूरा जवाब तैयार होने की प्रतीक्षा करने के बजाय डेटा को छोटे, प्रबंधनीय हिस्सों में या घटनाओं के क्रम के रूप में भेजा और प्राप्त किया जा सकता है। यह विशेष रूप से इन स्थितियों में उपयोगी है:

- बड़ी फ़ाइलें या डेटासेट।
- रियल-टाइम अपडेट (जैसे, चैट, प्रगति पट्टियाँ).
- लंबे समय तक चलने वाली गणनाएँ, जिनमें आप उपयोगकर्ता को जानकारी देते रहना चाहते हैं।

उच्च स्तर पर स्ट्रीमिंग के बारे में जानने योग्य बातें ये हैं:

- डेटा एक साथ नहीं, बल्कि क्रमिक रूप से दिया जाता है।
- क्लाइंट डेटा आते ही उसे संसाधित कर सकता है।
- अनुभूत विलंबता कम होती है और उपयोगकर्ता अनुभव बेहतर होता है।

### स्ट्रीमिंग का उपयोग क्यों करें?

स्ट्रीमिंग का उपयोग करने के कारण ये हैं:

- उपयोगकर्ताओं को केवल अंत में नहीं, बल्कि तुरंत प्रतिक्रिया मिलती है
- रियल-टाइम अनुप्रयोग और प्रतिक्रियाशील UI सक्षम होते हैं
- नेटवर्क और कंप्यूट संसाधनों का अधिक कुशल उपयोग होता है

### उदाहरण: वर्तमान MCP और सामान्य HTTP स्ट्रीमिंग

Python उदाहरण वर्तमान MCP का उपयोग करता है। नीचे दी गई संक्षिप्त Java WebFlux तुलना
सामान्य HTTP है, **MCP कार्यान्वयन नहीं**: इसका GET एंडपॉइंट
डिस्कवरी, टूल या अनुरोध मेटाडेटा लागू नहीं करता। वर्तमान Java MCP के संपूर्ण
कार्यान्वयन के लिए, इसका उपयोग करें [सर्वर और क्लाइंट गाइड](solution/java/README.md),
जो एक `calculate` टूल कॉल के दौरान प्रगति की सूचना देता है।

#### Python

**सर्वर (Python, आधिकारिक MCP HTTP ऐप का उपयोग करते हुए):**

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

**क्लाइंट (Python, आधिकारिक MCP क्लाइंट का उपयोग करते हुए):**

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

सर्वर एक पूरा टूल परिणाम लौटाने से पहले प्रगति की तीन सूचनाएँ भेजता है।
SDK POST प्रतिक्रिया स्ट्रीम को प्रबंधित करता है और प्रगति को कॉल के
कॉलबैक से जोड़ता है। `requests` या FastAPI निर्भरता की आवश्यकता नहीं है।

#### Java

**सर्वर (Java, Spring Boot और Server-Sent Events का उपयोग करते हुए):**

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

**क्लाइंट (Java, Spring WebFlux WebClient का उपयोग करते हुए):**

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

**Java कार्यान्वयन संबंधी टिप्पणियाँ:**

- Spring Boot के प्रतिक्रियाशील स्टैक का उपयोग करता है, जिसमें `Flux` स्ट्रीमिंग के लिए
- `ServerSentEvent` घटना प्रकारों के साथ संरचित इवेंट स्ट्रीमिंग प्रदान करता है
- `WebClient` के साथ `bodyToFlux()` रिएक्टिव स्ट्रीमिंग उपभोग सक्षम करता है
- `delayElements()` घटनाओं के बीच प्रसंस्करण समय का अनुकरण करता है
- घटनाओं के प्रकार हो सकते हैं (`info`, `result`) ताकि क्लाइंट उन्हें बेहतर ढंग से संभाल सके

### तुलना: पारंपरिक स्ट्रीमिंग बनाम MCP स्ट्रीमिंग

पारंपरिक तरीके से स्ट्रीमिंग कैसे काम करती है और MCP में कैसे काम करती है, इनके अंतर को इस प्रकार दर्शाया जा सकता है:

| विशेषता                | पारंपरिक HTTP स्ट्रीमिंग         | MCP स्ट्रीमिंग (सूचनाएँ)      |
|------------------------|-------------------------------|-------------------------------------|
| मुख्य प्रतिक्रिया          | खंडों में                       | अंत में एक बार                      |
| प्रगति अपडेट       | डेटा खंडों के रूप में भेजे जाते हैं           | सूचनाओं के रूप में भेजे जाते हैं               |
| क्लाइंट की आवश्यकताएँ    | स्ट्रीम को संसाधित करना आवश्यक           | प्रति-कॉल SDK प्रगति कॉलबैक      |
| उपयोग का मामला               | बड़ी फ़ाइलें, AI टोकन स्ट्रीम | अनुरोध-विशिष्ट प्रगति             |

### अनुशंसाएँ

Java `/calculate`
तुलना जैसे सामान्य HTTP एंडपॉइंट और MCP में से चुनाव क्लाइंट अनुबंध के आधार पर करें। सामान्य एंडपॉइंट
सरल डेटा स्ट्रीम के लिए उपयुक्त हो सकता है; MCP प्रगति सूचनाएँ अंतिम परिणाम को अलग रखते हुए
लंबे समय तक चलने वाले टूल कॉल की स्थिति बताने में मदद करती हैं।

## MCP में स्ट्रीमिंग

MCP में अंतिम टूल प्रतिक्रिया एक पूर्ण JSON-RPC परिणाम ही रहती है।
अनुरोध चलने के दौरान, इसकी प्रतिक्रिया स्ट्रीम में
`notifications/progress` उस अनुरोध के प्रगति टोकन से संबद्ध संदेश हो सकते हैं।

### यह कैसे काम करता है

मुख्य परिणाम अब भी एक ही प्रतिक्रिया के रूप में भेजा जाता है। हालांकि, प्रसंस्करण के दौरान सूचनाएँ अलग संदेशों के रूप में भेजी जा सकती हैं और इस तरह क्लाइंट को रियल-टाइम में अपडेट कर सकती हैं। क्लाइंट को इन सूचनाओं को संभालने और दिखाने में सक्षम होना चाहिए।

### अभ्यास: अनुरोध-विशिष्ट प्रगति का उपभोग

शुरू करें [स्थानीय Python सर्वर](./solution/python/README.md)। यह क्लाइंट
चेक-इन किए गए `process_files` टूल का उपयोग करता है, न कि यह मानकर चलता है कि कोई बाहरी
होस्ट की गई सेवा वर्तमान विनिर्देश का समर्थन करती है। कोई डेटा लूपबैक से बाहर नहीं जाता।

CPython 3.13.17 के साथ और वर्चुअल वातावरण सक्रिय होने पर, SDK इंस्टॉल करें:

```sh
python -m pip install "mcp==2.3.0"
```

इसे इस नाम से सहेजें `progress_client.py` और चलाएँ `python progress_client.py`:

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

तीन बढ़ते हुए प्रगति अपडेट के बाद पूरी फ़ाइल का परिणाम मिलने की अपेक्षा करें।
स्क्रिप्ट इसकी जाँच करती है `is_error` क्योंकि HTTP सफल होने पर भी कोई टूल विफल हो सकता है।
प्रगति इसी POST प्रतिक्रिया से संबंधित है; किसी स्थायी प्रोटोकॉल सत्र,
अलग GET स्ट्रीम या सत्र पहचानकर्ता की आवश्यकता नहीं है।

## सूचना क्या है?

हमने “सूचना” कहा—MCP के संदर्भ में इसका क्या अर्थ है?

सूचना एक JSON-RPC संदेश है जिसमें `id` नहीं होता
और इसके जवाब में कोई प्रतिक्रिया
नहीं मिलती। MCP प्रगति, रद्दीकरण और अन्य एकतरफ़ा घटनाओं के लिए सूचनाओं का उपयोग करता है।

MCP `2026-07-28` में आरंभीकरण हैंडशेक या
`notifications/initialized`नहीं है। SDK प्रत्येक ऑपरेशन पर अनुरोध मेटाडेटा अलग से भेजता है
।

JSON संदेश के रूप में सूचना कुछ इस तरह दिखती है:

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

क्लाइंट आरंभिक अनुरोध के मेटाडेटा में प्रगति टोकन देता है।
टोकन स्वयं बनाने के बजाय SDK प्रगति कॉलबैक का उपयोग करें।
प्रगति कोई आउट-ऑफ़-बैंड चैनल नहीं है: यह सक्रिय अनुरोध से संबंधित होती है।
निदान के लिए, stdio के साथ stderr या OpenTelemetry जैसी संरचित अवलोकनीयता का उपयोग करें,
न कि अप्रचलित प्रोटोकॉल Logging सुविधा का।

## MCP में सूचनाएँ लागू करना

MCP में सूचनाएँ लागू करने के लिए, रियल-टाइम अपडेट संभालने हेतु आपको सर्वर और क्लाइंट—दोनों पक्षों को सेट अप करना होगा। इससे आपका अनुप्रयोग लंबे समय तक चलने वाले ऑपरेशन के दौरान उपयोगकर्ताओं को तुरंत प्रतिक्रिया दे सकता है।

### सर्वर-पक्ष: सूचनाएँ भेजना

आइए सर्वर-पक्ष से शुरू करें। MCP में आप ऐसे टूल परिभाषित करते हैं जो अनुरोधों को संसाधित करते समय सूचनाएँ भेज सकते हैं। सर्वर क्लाइंट को संदेश भेजने के लिए संदर्भ ऑब्जेक्ट का उपयोग करता है (आमतौर पर `ctx`) ।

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

यह `process_files` टूल फ़ाइलों को संसाधित करते समय प्रगति की सूचना देता है।
`ctx.report_progress(...)` भेजता है `notifications/progress`; यह
अप्रचलित लॉगिंग कॉलबैक का उपयोग नहीं करता।

प्रगति के लिए HTTP प्रतिक्रिया स्ट्रीमिंग चालू रखें, और टूल को कॉल करते समय
`progress_callback` देें। चेक-इन किया गया सर्वर इस प्रकार चलता है:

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

इस .NET उदाहरण में, `ProcessFiles` टूल को `[McpServerTool]` एट्रिब्यूट से चिह्नित किया गया है और प्रत्येक फ़ाइल को संसाधित करते समय क्लाइंट को प्रगति की तीन सूचनाएँ भेजता है। SDK `IProgress<ProgressNotificationValue>` पैरामीटर को अपने आप इंजेक्ट करता है (—यह टूल के इनपुट स्कीमा में दिखाई नहीं देता)और प्रत्येक `progress.Report(...)` कॉल क्लाइंट को एक `notifications/progress` संदेश भेजता है।

अपने .NET MCP सर्वर में सूचनाएँ सक्षम करने के लिए, सुनिश्चित करें कि आप यह Streamable HTTP ट्रांसपोर्ट उपयोग कर रहे हैं, जो `ModelContextProtocol.AspNetCore` पैकेज से आता है:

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

### क्लाइंट-पक्ष: सूचनाएँ प्राप्त करना

सूचनाएँ आते ही उन्हें संसाधित करने और दिखाने के लिए क्लाइंट को एक संदेश हैंडलर लागू करना होगा।

#### Python

में [अभ्यास वाला क्लाइंट](#exercise-consume-request-scoped-progress),
`show_progress` कॉल की प्रगति संभालता है। स्पष्ट वायर डिस्कवरी से
पहले सर्वर की क्षमताएँ स्थापित होती हैं `call_tool`; SDK अपडेट को
आरंभिक अनुरोध से जोड़ता है।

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

इस .NET उदाहरण में, क्लाइंट एक `IProgress<ProgressNotificationValue>`
हैंडलर को `CallToolAsync`देता है। SDK अनुरोध में प्रगति टोकन जोड़ता है
और मेल खाने वाले `notifications/progress` संदेशों को उस हैंडलर तक पहुँचाता है।
कॉलबैक शेड्यूलिंग इस बात को प्रभावित कर सकती है कि आउटपुट कब दिखाई दे। अन्य सूचना
प्रकारों के लिए, आप एक हैंडलर पंजीकृत कर सकते हैं, जिसका उपयोग `client.RegisterNotificationHandler(...)`.

Streamable HTTP के लिए, प्रतिक्रिया स्ट्रीमिंग चालू रखें और अनुरोध में प्रगति
कॉलबैक दें। stdio भी सूचनाओं का समर्थन करता है।

## प्रगति सूचनाएँ और परिदृश्य

यह अनुभाग MCP में प्रगति सूचनाओं की अवधारणा, उनके महत्व और Streamable HTTP का उपयोग करके उन्हें लागू करने का तरीका समझाता है। आपको अपनी समझ पुख्ता करने के लिए एक व्यावहारिक असाइनमेंट भी मिलेगा।

प्रगति सूचनाएँ लंबे समय तक चलने वाले ऑपरेशन के दौरान सर्वर से क्लाइंट को भेजे गए रियल-टाइम संदेश हैं। पूरी प्रक्रिया समाप्त होने की प्रतीक्षा करने के बजाय, सर्वर क्लाइंट को वर्तमान स्थिति के बारे में अपडेट देता रहता है। इससे पारदर्शिता और उपयोगकर्ता अनुभव बेहतर होते हैं तथा डिबगिंग आसान हो जाती है।

**उदाहरण:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### प्रगति सूचनाएँ कैसे लागू करें

MCP में प्रगति सूचनाएँ लागू करने का तरीका यहाँ दिया गया है:

- **सर्वर पर:** उपयोग करें `ctx.report_progress(progress, total, message)` ताकि
  अंतिम परिणाम लौटाने से पहले, हर आइटम के संसाधित होने पर
- **क्लाइंट पर:** एक संदेश हैंडलर लागू करें, जो सूचनाएँ आते ही उन्हें सुने और दिखाए। यह हैंडलर सूचनाओं और अंतिम परिणाम के बीच अंतर करता है।

इस [अभ्यास](#exercise-consume-request-scoped-progress) में एक संपूर्ण
Python क्लाइंट और उसके सर्वर का लिंक शामिल है।

## सुरक्षा संबंधी विचार

किसी भी सर्वर को लागू करते समय सुरक्षा सर्वोच्च प्राथमिकता होनी चाहिए, विशेष रूप से MCP में Streamable HTTP जैसे HTTP-आधारित ट्रांसपोर्ट का उपयोग करते समय।

HTTP-आधारित ट्रांसपोर्ट के साथ MCP सर्वर लागू करते समय, सुरक्षा अत्यंत महत्वपूर्ण हो जाती है और इसके लिए अनेक हमले के रास्तों तथा सुरक्षा तंत्रों पर सावधानीपूर्वक ध्यान देना आवश्यक है।

### अवलोकन

HTTP पर MCP सर्वर उपलब्ध कराते समय सुरक्षा महत्वपूर्ण है। Streamable HTTP नए हमले के रास्ते प्रस्तुत करता है और इसके लिए सावधानीपूर्वक कॉन्फ़िगरेशन आवश्यक है।

सुरक्षा संबंधी कुछ प्रमुख विचार ये हैं:

- **Host और Origin का सत्यापन**: DNS रीबाइंडिंग से बचाव में मदद के लिए, HTTP host और किसी भी `Origin`
  हेडर का सत्यापन करें, जैसा कि ट्रांसपोर्ट के लिए आवश्यक हो।
  Origin जाँच प्रमाणीकरण नहीं है; गैर-ब्राउज़र क्लाइंट यह हेडर छोड़ सकते हैं।
- **लूपबैक बाइंडिंग**: स्थानीय विकास के लिए, लूपबैक पते से बाँधें
  जैसे `127.0.0.1` किसी सार्वजनिक इंटरफ़ेस के बजाय।
- **प्रमाणीकरण**: प्रमाणीकरण लागू करें (जैसे, API कुंजियाँ, OAuth) प्रोडक्शन परिनियोजनों के लिए।
- **CORS**: क्रॉस-ऑरिजिन रिसोर्स शेयरिंग कॉन्फ़िगर करें (CORS) पहुँच सीमित करने के लिए नीतियाँ।
- **HTTPS**: ट्रैफ़िक एन्क्रिप्ट करने के लिए प्रोडक्शन में HTTPS का उपयोग करें।

### सर्वोत्तम अभ्यास

इसके अलावा, अपने MCP स्ट्रीमिंग सर्वर में सुरक्षा लागू करते समय अपनाने के लिए यहाँ कुछ सर्वोत्तम अभ्यास दिए गए हैं:

- सत्यापन के बिना आने वाले अनुरोधों पर कभी भरोसा न करें।
- क्रेडेंशियल या संवेदनशील इनपुट लॉग किए बिना पहुँच और त्रुटियों की निगरानी करें।
- सुरक्षा कमज़ोरियों को ठीक करने के लिए निर्भरताएँ नियमित रूप से अपडेट करें।

### चुनौतियाँ

MCP स्ट्रीमिंग सर्वर में सुरक्षा लागू करते समय आपको कुछ चुनौतियों का सामना करना पड़ेगा:

- सुरक्षा और विकास की सहजता के बीच संतुलन बनाना
- विभिन्न क्लाइंट परिवेशों के साथ संगतता सुनिश्चित करना

## SSE से Streamable HTTP पर अपग्रेड करना

लेगेसी HTTP+SSE ट्रांसपोर्ट का उपयोग करने वाले एप्लिकेशन Streamable
HTTP पर माइग्रेट करें। Server-Sent Events (SSE) Streamable HTTP में प्रतिक्रिया फ़ॉर्मैट के रूप में बने रहते हैं।

### अपग्रेड क्यों करें?

रिमोट MCP सर्वर के लिए आधुनिक Streamable HTTP का उपयोग करें। SSE अब भी
POST प्रतिक्रिया में प्रगति की जानकारी दे सकता है; यह बहिष्कृत स्वतंत्र
HTTP+SSE ट्रांसपोर्ट या प्रोटोकॉल सत्र बनाए रखने का कारण नहीं है।

### माइग्रेशन के चरण

यहाँ HTTP+SSE से Streamable HTTP पर माइग्रेट करने का तरीका दिया गया है:

- **सर्वर अपडेट करें** चेक-इन किए गए समाधान में दिखाए गए स्टेटलेस HTTP ऐप पर।
- **क्लाइंट को निर्धारित संस्करण पर रखें** के `2026-07-28` और वास्तविक क्षमताओं को स्पष्ट रूप से खोजें।
- **प्रगति कॉलबैक जोड़ें** हर लंबे समय तक चलने वाली टूल कॉल में।
- **वायर कॉन्ट्रैक्ट का परीक्षण करें**: अनुरोध मेटाडेटा, रूटिंग हेडर, पूरे परिणाम,
  Host/Origin हेडर की जाँच करें।

### संगतता बनाए रखना

ये नमूने चुपचाप पुराने प्रोटोकॉल पर लौटने के बजाय लेगेसी नेगोशिएशन को अस्वीकार करते हैं।
क्लाइंट और सर्वर को साथ-साथ माइग्रेट करें। अगर अलग से कोई उत्पादन-संगतता
एंडपॉइंट आवश्यक हो, तो उसे अलग रखें और उसके हटाए जाने की योजना दर्ज करें; यह
वर्तमान विनिर्देश वाले इन नमूनों का हिस्सा नहीं है।

### चुनौतियाँ

माइग्रेशन के दौरान निम्नलिखित चुनौतियों का समाधान अवश्य करें:

- सुनिश्चित करना कि सभी क्लाइंट अपडेट हों
- सूचनाएँ पहुँचाने के तरीक़ों में अंतर संभालना

### असाइनमेंट: अपना खुद का स्ट्रीमिंग MCP ऐप बनाएँ

**परिदृश्य:**
एक MCP सर्वर और क्लाइंट बनाएँ, जहाँ सर्वर आइटमों की सूची (उदाहरण के लिए, फ़ाइलें या दस्तावेज़) को संसाधित करे और हर संसाधित आइटम के लिए एक सूचना भेजे। क्लाइंट को हर सूचना उसके आते ही दिखानी चाहिए।

**चरण:**

1. ऐसा सर्वर टूल बनाएँ जो सूची को संसाधित करे और हर आइटम के लिए सूचनाएँ भेजे।
2. ऐसा क्लाइंट बनाएँ जिसमें अपडेट दिखाने के लिए प्रति-कॉल प्रगति कॉलबैक हो।
3. सर्वर और क्लाइंट दोनों चलाकर अपने कार्यान्वयन का परीक्षण करें और सूचनाएँ देखें।

[समाधान](./solution/README.md)

## सारांश

Streamable HTTP में हर अनुरोध स्व-पूर्ण होता है और अनुरोध चलते समय प्रगति
सूचनाएँ लौटाई जा सकती हैं। लोकल लूपबैक उदाहरणों को रिमोट परिनियोजन से पहले
अतिरिक्त सुरक्षा नियंत्रणों की आवश्यकता होती है।

## अपनी समझ जाँचें

अनुरोध-विशिष्ट प्रगति सूचनाएँ कहाँ पहुँचती हैं? उस अनुरोध की प्रतिक्रिया स्ट्रीम में
जिसने उन्हें उत्पन्न किया, अंतिम प्रतिक्रिया से पहले।

## आगे पढ़ें और अब आगे क्या?

MCP स्ट्रीमिंग के साथ अपनी यात्रा जारी रखने और अपना ज्ञान बढ़ाने के लिए, यह अनुभाग अधिक उन्नत एप्लिकेशन बनाने हेतु अतिरिक्त संसाधन और सुझाए गए अगले कदम प्रदान करता है।

### आगे पढ़ें

- [Microsoft: .NET में HTTP प्रतिक्रिया स्ट्रीम पढ़ें](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: Server-Sent Events (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: ASP.NET Core में CORS](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: स्ट्रीमिंग अनुरोध](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### अब आगे क्या?

- ऐसे अधिक उन्नत MCP टूल बनाने का प्रयास करें जो रीयल-टाइम विश्लेषण, चैट या सहयोगात्मक संपादन के लिए स्ट्रीमिंग का उपयोग करते हों।
- MCP स्ट्रीमिंग को फ़्रंटएंड फ़्रेमवर्क के साथ एकीकृत करने की पड़ताल करें (React, Vue आदि) लाइव UI अपडेट के लिए।
- अगला: [MCP Inspector के साथ डीबग करना](../13-mcp-inspector/README.md).
- वैकल्पिक: [Microsoft Foundry Toolkit का उपयोग करें](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->