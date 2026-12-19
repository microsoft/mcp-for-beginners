# Model Context Protocol के साथ Streamable HTTP (MCP)

यह पाठ लक्षित करता है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** शुरुआती। **अनुमानित समय:** सेटअप को छोड़कर 45–90 मिनट।
**पूर्वापेक्षा:** [stdio ट्रांसपोर्ट](../05-stdio-server/README.md) और
HTTP की बुनियादी जानकारी।

**पाठ्यक्रम:** [पिछला: stdio ट्रांसपोर्ट](../05-stdio-server/README.md) |
[अगला: MCP Inspector](../13-mcp-inspector/README.md).

इस पाठ में Streamable HTTP के साथ स्ट्रीमिंग का परिचय दिया गया है। स्थानीय उदाहरणों में
लूपबैक पर HTTP का उपयोग किया गया है; रिमोट डिप्लॉयमेंट के लिए HTTPS और उपयुक्त प्राधिकरण
और नेटवर्क नियंत्रणों की आवश्यकता होती है। आप ट्रांसपोर्ट, प्रगति सूचनाओं और
पुराने HTTP+SSE ट्रांसपोर्ट से माइग्रेशन के बारे में जानेंगे।

## आप क्या सीखेंगे

- डिप्लॉयमेंट के लिए stdio और Streamable HTTP में से चुनें।
- अनुरोध-सीमित प्रगति सूचनाओं की व्याख्या करें।
- स्थानीय HTTP उदाहरण चलाएँ और रिमोट डिप्लॉयमेंट के लिए आवश्यक नियंत्रणों की पहचान करें।

> [!NOTE]
> रिपॉज़िटरी में शामिल समाधान लक्षित हैं **MCP विनिर्देश `2026-07-28`**.
> वर्तमान Streamable HTTP अनुरोध अपने आप में पूर्ण होते हैं
> POST अनुरोधों के साथ `MCP-Protocol-Version` और `Mcp-Method` हेडर, साथ ही
> `Mcp-Name` जहाँ आवश्यक हो। देखें
> [MCP में नया क्या है: 2026-07-28 का विनिर्देश](../../01-CoreConcepts/mcp-2026-07-28.md)
> इन उदाहरणों को नए कार्यान्वयन में उपयोग करने से पहले।

## MCP में ट्रांसपोर्ट तंत्र और स्ट्रीमिंग

इस अनुभाग में MCP में उपलब्ध विभिन्न ट्रांसपोर्ट तंत्रों और क्लाइंट तथा सर्वर के बीच रीयल-टाइम संचार के लिए स्ट्रीमिंग क्षमताएँ सक्षम करने में उनकी भूमिका का पता लगाया गया है।

### ट्रांसपोर्ट तंत्र क्या है?

ट्रांसपोर्ट तंत्र यह निर्धारित करता है कि क्लाइंट और सर्वर के बीच डेटा का आदान-प्रदान कैसे होता है। MCP अलग-अलग परिवेशों और आवश्यकताओं के लिए कई ट्रांसपोर्ट प्रकारों का समर्थन करता है:

- **stdio**: मानक इनपुट/आउटपुट, स्थानीय और CLI-आधारित टूल के लिए उपयुक्त। सरल, लेकिन वेब या क्लाउड के लिए उपयुक्त नहीं।
- **HTTP+SSE**: पुराना रिमोट ट्रांसपोर्ट, MCP में अप्रचलित `2025-03-26`
    और जिसकी जगह Streamable HTTP ने ले ली है। नए कार्यान्वयनों में इसका उपयोग न करें।
- **Streamable HTTP**: आधुनिक HTTP-आधारित स्ट्रीमिंग ट्रांसपोर्ट, जो सूचनाओं और बेहतर स्केलेबिलिटी का समर्थन करता है। अधिकांश प्रोडक्शन और क्लाउड परिदृश्यों के लिए अनुशंसित।

### तुलना तालिका

इन ट्रांसपोर्ट तंत्रों के बीच अंतर समझने के लिए नीचे दी गई तुलना तालिका देखें:

| ट्रांसपोर्ट | स्थिति | सूचनाएँ | सामान्य उपयोग |
|---|---|---|---|
| stdio | वर्तमान | हाँ | स्थानीय सबप्रोसेस |
| HTTP+SSE | अप्रचलित | हाँ | पुराने रिमोट कार्यान्वयन |
| Streamable HTTP | वर्तमान | हाँ | रिमोट और क्लाउड सर्वर |

> **सुझाव:** सही ट्रांसपोर्ट चुनने से प्रदर्शन, स्केलेबिलिटी और उपयोगकर्ता अनुभव प्रभावित होते हैं। **Streamable HTTP** आधुनिक, स्केलेबल और क्लाउड-तैयार अनुप्रयोगों के लिए अनुशंसित है।

मानक ट्रांसपोर्ट stdio और Streamable HTTP हैं। HTTP+SSE केवल
पुराने उदाहरणों में दिखाई देता है।

## स्ट्रीमिंग: अवधारणाएँ और उद्देश्य

प्रभावी रीयल-टाइम संचार प्रणालियाँ लागू करने के लिए स्ट्रीमिंग की मूल अवधारणाओं और उद्देश्यों को समझना आवश्यक है।

**स्ट्रीमिंग** नेटवर्क प्रोग्रामिंग की एक तकनीक है, जो डेटा को पूरा उत्तर तैयार होने तक प्रतीक्षा करने के बजाय छोटे, प्रबंधनीय हिस्सों में या घटनाओं के अनुक्रम के रूप में भेजने और प्राप्त करने देती है। यह विशेष रूप से इन स्थितियों में उपयोगी है:

- बड़ी फ़ाइलें या डेटासेट।
- रीयल-टाइम अपडेट (जैसे, चैट, प्रगति पट्टियाँ).
- लंबे समय तक चलने वाली गणनाएँ, जिनमें आप उपयोगकर्ता को जानकारी देते रहना चाहते हैं।

उच्च स्तर पर स्ट्रीमिंग के बारे में आपको ये बातें जाननी चाहिए:

- डेटा एक बार में नहीं, बल्कि क्रमशः पहुँचाया जाता है।
- क्लाइंट डेटा पहुँचते ही उसे संसाधित कर सकता है।
- अनुभूत विलंबता घटती है और उपयोगकर्ता अनुभव बेहतर होता है।

### स्ट्रीमिंग का उपयोग क्यों करें?

स्ट्रीमिंग का उपयोग करने के कारण ये हैं:

- उपयोगकर्ताओं को केवल अंत में नहीं, बल्कि तुरंत प्रतिक्रिया मिलती है
- रीयल-टाइम अनुप्रयोगों और उत्तरदायी UI को सक्षम बनाता है
- नेटवर्क और कंप्यूट संसाधनों का अधिक कुशल उपयोग

### उदाहरण: वर्तमान MCP और सामान्य HTTP स्ट्रीमिंग

Python उदाहरण वर्तमान MCP का उपयोग करता है। Java WebFlux की संक्षिप्त तुलना
नीचे सामान्य HTTP का उदाहरण है, **MCP कार्यान्वयन नहीं**: इसका GET एंडपॉइंट
डिस्कवरी, टूल या अनुरोध मेटाडेटा लागू नहीं करता। पूर्ण वर्तमान
Java MCP कार्यान्वयनों के लिए, इसका उपयोग करें [सर्वर और क्लाइंट गाइड](solution/java/README.md),
जो एक `calculate` टूल कॉल के दौरान प्रगति की रिपोर्ट करता है।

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

सर्वर एक पूर्ण टूल परिणाम लौटाने से पहले तीन प्रगति सूचनाएँ भेजता है।
SDK POST प्रतिक्रिया स्ट्रीम को प्रबंधित करता है और प्रगति को संबंधित
कॉल के कॉलबैक से जोड़ता है। किसी `requests` या FastAPI निर्भरता की आवश्यकता नहीं है।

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

**Java कार्यान्वयन संबंधी नोट्स:**

- Spring Boot के प्रतिक्रियाशील स्टैक का उपयोग करता है `Flux` स्ट्रीमिंग के लिए
- `ServerSentEvent` इवेंट प्रकारों के साथ संरचित इवेंट स्ट्रीमिंग उपलब्ध कराता है
- `WebClient` के साथ `bodyToFlux()` प्रतिक्रियाशील स्ट्रीमिंग उपभोग सक्षम करता है
- `delayElements()` इवेंटों के बीच प्रसंस्करण समय का अनुकरण करता है
- इवेंटों के प्रकार हो सकते हैं (`info`, `result`) ताकि क्लाइंट उन्हें बेहतर ढंग से संभाल सके

### तुलना: पारंपरिक स्ट्रीमिंग बनाम MCP स्ट्रीमिंग

पारंपरिक तरीके से स्ट्रीमिंग कैसे काम करती है और MCP में यह कैसे काम करती है, इनके अंतर को इस प्रकार दर्शाया जा सकता है:

| विशेषता                | पारंपरिक HTTP स्ट्रीमिंग         | MCP स्ट्रीमिंग (सूचनाएँ)      |
|------------------------|-------------------------------|-------------------------------------|
| मुख्य प्रतिक्रिया          | खंडों में                       | अंत में एक बार                      |
| प्रगति अपडेट       | डेटा खंडों के रूप में भेजे जाते हैं           | सूचनाओं के रूप में भेजे जाते हैं               |
| क्लाइंट की आवश्यकताएँ    | स्ट्रीम को संसाधित करना आवश्यक           | प्रति-कॉल SDK प्रगति कॉलबैक      |
| उपयोग का मामला               | बड़ी फ़ाइलें, AI टोकन स्ट्रीम | अनुरोध-सीमित प्रगति             |

### सुझाव

क्लाइंट अनुबंध के आधार पर सामान्य HTTP एंडपॉइंट, जैसे Java `/calculate`
तुलना, और MCP में से चुनें। सरल डेटा स्ट्रीम के लिए सामान्य एंडपॉइंट उपयुक्त हो सकता है; MCP प्रगति सूचनाएँ
अंतिम परिणाम को अलग रखते हुए लंबे समय तक चलने वाले टूल कॉल की
स्थिति बताने में मदद करती हैं।

## MCP में स्ट्रीमिंग

MCP में, टूल का अंतिम उत्तर एक पूर्ण JSON-RPC परिणाम ही रहता है।
अनुरोध चलते समय, उसकी प्रतिक्रिया स्ट्रीम में उस अनुरोध के प्रगति टोकन से संबद्ध
`notifications/progress` संदेश हो सकते हैं।

### यह कैसे काम करता है

मुख्य परिणाम अब भी एक ही प्रतिक्रिया के रूप में भेजा जाता है। हालाँकि, प्रसंस्करण के दौरान अलग-अलग संदेशों के रूप में सूचनाएँ भेजी जा सकती हैं, जिससे क्लाइंट को रीयल-टाइम में अपडेट मिलता है। क्लाइंट को इन सूचनाओं को संभालने और प्रदर्शित करने में सक्षम होना चाहिए।

### अभ्यास: अनुरोध-सीमित प्रगति का उपयोग

शुरू करें [स्थानीय Python सर्वर](./solution/python/README.md)। यह क्लाइंट
रिपॉज़िटरी में शामिल `process_files` टूल का उपयोग करता है, न कि यह मानकर चलता है कि कोई बाहरी
होस्ट की गई सेवा वर्तमान विनिर्देश का समर्थन करती है। कोई डेटा लूपबैक से बाहर नहीं जाता।

CPython 3.13.17 और सक्रिय वर्चुअल एनवायरनमेंट के साथ, SDK इंस्टॉल करें:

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

तीन बढ़ते हुए प्रगति अपडेट के बाद फ़ाइल का पूरा परिणाम मिलने की अपेक्षा करें।
स्क्रिप्ट जाँचती है `is_error` क्योंकि HTTP सफल होने पर भी टूल विफल हो सकता है।
प्रगति इस POST प्रतिक्रिया से संबंधित है; किसी स्थायी प्रोटोकॉल सत्र,
अलग GET स्ट्रीम या सत्र पहचानकर्ता की आवश्यकता नहीं है।

## सूचना क्या है?

हमने “सूचना” कहा—MCP के संदर्भ में इसका क्या अर्थ है?

सूचना एक JSON-RPC संदेश है, जिसमें `id` नहीं होता और जिसका
उत्तर नहीं मिलता। MCP प्रगति, रद्दीकरण और
अन्य एकतरफ़ा घटनाओं के लिए सूचनाओं का उपयोग करता है।

MCP `2026-07-28` में आरंभीकरण हैंडशेक या
`notifications/initialized`नहीं है। SDK प्रत्येक ऑपरेशन पर अनुरोध मेटाडेटा स्वतंत्र रूप से
भेजता है।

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
प्रगति कोई अलग चैनल नहीं है: यह सक्रिय अनुरोध से संबंधित होती है।
निदान के लिए, stdio के साथ stderr या OpenTelemetry जैसी संरचित ऑब्ज़र्वेबिलिटी का उपयोग करें,
अप्रचलित प्रोटोकॉल Logging सुविधा का नहीं।

## MCP में सूचनाएँ लागू करना

MCP में सूचनाएँ लागू करने के लिए, आपको रीयल-टाइम अपडेट संभालने हेतु सर्वर और क्लाइंट, दोनों पक्षों को सेट अप करना होगा। इससे आपका अनुप्रयोग लंबे समय तक चलने वाले कार्यों के दौरान उपयोगकर्ताओं को तुरंत प्रतिक्रिया दे सकेगा।

### सर्वर पक्ष: सूचनाएँ भेजना

आइए सर्वर पक्ष से शुरू करें। MCP में, आप ऐसे टूल परिभाषित करते हैं जो अनुरोधों को संसाधित करते समय सूचनाएँ भेज सकते हैं। सर्वर संदर्भ ऑब्जेक्ट का उपयोग करता है (आमतौर पर `ctx`) क्लाइंट को संदेश भेजने के लिए।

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

यह `process_files` टूल फ़ाइलों को संसाधित करते समय प्रगति की रिपोर्ट करता है।
`ctx.report_progress(...)` भेजता है `notifications/progress`; यह
अप्रचलित लॉगिंग कॉलबैक का उपयोग नहीं करता।

प्रगति के लिए HTTP प्रतिक्रिया स्ट्रीमिंग चालू रखें, और टूल को कॉल करते समय
`progress_callback` दें। रिपॉज़िटरी में शामिल सर्वर इस प्रकार चलता है:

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

इस .NET उदाहरण में, `ProcessFiles` टूल को `[McpServerTool]` विशेषता से चिह्नित किया गया है और यह प्रत्येक फ़ाइल को संसाधित करते समय क्लाइंट को तीन प्रगति सूचनाएँ भेजता है। SDK स्वचालित रूप से `IProgress<ProgressNotificationValue>` पैरामीटर इंजेक्ट करता है (यह टूल के इनपुट स्कीमा में दिखाई नहीं देता)और प्रत्येक `progress.Report(...)` कॉल क्लाइंट को एक `notifications/progress` संदेश भेजती है।

अपने .NET MCP सर्वर में सूचनाएँ सक्षम करने के लिए, सुनिश्चित करें कि आप Streamable HTTP ट्रांसपोर्ट का उपयोग कर रहे हैं, जो इस `ModelContextProtocol.AspNetCore` पैकेज में उपलब्ध है:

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

### क्लाइंट पक्ष: सूचनाएँ प्राप्त करना

क्लाइंट को सूचनाओं के आते ही उन्हें संसाधित और प्रदर्शित करने के लिए एक संदेश हैंडलर लागू करना होगा।

#### Python

में [अभ्यास वाला क्लाइंट](#exercise-consume-request-scoped-progress),
`show_progress` कॉल की प्रगति संभालता है। स्पष्ट वायर डिस्कवरी से
सर्वर की क्षमताएँ इंस्टॉल होती हैं, इससे पहले कि `call_tool`; SDK अपडेट को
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
हैंडलर को `CallToolAsync`में पास करता है। SDK अनुरोध में प्रगति टोकन जोड़ता है
और मेल खाने वाले `notifications/progress` संदेशों को उस हैंडलर तक पहुँचाता है।
कॉलबैक शेड्यूलिंग से आउटपुट दिखाई देने का समय प्रभावित हो सकता है। अन्य सूचना
प्रकारों के लिए, आप इनके साथ एक हैंडलर पंजीकृत कर सकते हैं `client.RegisterNotificationHandler(...)`.

Streamable HTTP के लिए, प्रतिक्रिया स्ट्रीमिंग चालू रखें और अनुरोध पर प्रगति
कॉलबैक दें। Stdio भी सूचनाओं का समर्थन करता है।

## प्रगति सूचनाएँ और परिदृश्य

इस अनुभाग में MCP में प्रगति सूचनाओं की अवधारणा, उनके महत्व और Streamable HTTP का उपयोग करके उन्हें लागू करने का तरीका समझाया गया है। अपनी समझ को पक्का करने के लिए आपको एक व्यावहारिक असाइनमेंट भी मिलेगा।

प्रगति सूचनाएँ लंबे समय तक चलने वाले कार्यों के दौरान सर्वर से क्लाइंट को भेजे गए रीयल-टाइम संदेश होते हैं। पूरी प्रक्रिया समाप्त होने की प्रतीक्षा करने के बजाय, सर्वर क्लाइंट को वर्तमान स्थिति के बारे में अपडेट देता रहता है। इससे पारदर्शिता और उपयोगकर्ता अनुभव बेहतर होता है तथा डिबगिंग आसान हो जाती है।

**उदाहरण:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### प्रगति सूचनाएँ कैसे लागू करें

MCP में प्रगति सूचनाएँ इस तरह लागू की जा सकती हैं:

- **सर्वर पर:** उपयोग करें `ctx.report_progress(progress, total, message)` के रूप में
  हर आइटम को संसाधित करते समय, अंतिम परिणाम लौटाने से पहले।
- **क्लाइंट पर:** एक संदेश हैंडलर लागू करें, जो सूचनाओं के आते ही उन्हें सुने और प्रदर्शित करे। यह हैंडलर सूचनाओं और अंतिम परिणाम के बीच अंतर करता है।

इस [अभ्यास](#exercise-consume-request-scoped-progress) में एक पूर्ण
Python क्लाइंट और उसके सर्वर के लिंक शामिल हैं।

## सुरक्षा संबंधी विचार

किसी भी सर्वर को लागू करते समय सुरक्षा सर्वोच्च प्राथमिकता होनी चाहिए, विशेष रूप से MCP में Streamable HTTP जैसे HTTP-आधारित ट्रांसपोर्ट का उपयोग करते समय।

HTTP-आधारित ट्रांसपोर्ट के साथ MCP सर्वर लागू करते समय, सुरक्षा अत्यंत महत्वपूर्ण हो जाती है और इसके लिए अनेक आक्रमण सतहों तथा सुरक्षा तंत्रों पर सावधानीपूर्वक ध्यान देना आवश्यक है।

### अवलोकन

HTTP पर MCP सर्वर उपलब्ध कराते समय सुरक्षा महत्वपूर्ण है। Streamable HTTP नई आक्रमण सतहें प्रस्तुत करता है और इसके लिए सावधानीपूर्वक कॉन्फ़िगरेशन आवश्यक है।

यहाँ सुरक्षा से जुड़े कुछ प्रमुख विचार दिए गए हैं:

- **होस्ट और Origin का सत्यापन**: HTTP होस्ट और किसी भी `Origin`
  हेडर का सत्यापन करें, जैसा कि DNS रीबाइंडिंग से बचाव में मदद के लिए ट्रांसपोर्ट की आवश्यकता हो।
  Origin की जाँच प्रमाणीकरण नहीं है; गैर-ब्राउज़र क्लाइंट हेडर को छोड़ सकते हैं।
- **लूपबैक बाइंडिंग**: स्थानीय विकास के लिए, लूपबैक पते से बाइंड करें
  जैसे `127.0.0.1` किसी सार्वजनिक इंटरफ़ेस के बजाय।
- **प्रमाणीकरण**: प्रमाणीकरण लागू करें (उदाहरणार्थ, API कुंजियाँ, OAuth) प्रोडक्शन डिप्लॉयमेंट के लिए।
- **CORS**: Cross-Origin Resource Sharing को कॉन्फ़िगर करें (CORS) पहुँच सीमित करने के लिए नीतियाँ।
- **HTTPS**: ट्रैफ़िक एन्क्रिप्ट करने के लिए प्रोडक्शन में HTTPS का उपयोग करें।

### सर्वोत्तम प्रथाएँ

इसके अलावा, अपने MCP स्ट्रीमिंग सर्वर में सुरक्षा लागू करते समय अपनाने योग्य कुछ सर्वोत्तम प्रथाएँ यहाँ दी गई हैं:

- सत्यापन किए बिना आने वाले अनुरोधों पर कभी भरोसा न करें।
- क्रेडेंशियल या संवेदनशील इनपुट लॉग किए बिना पहुँच और त्रुटियों की निगरानी करें।
- सुरक्षा कमज़ोरियों के पैच के लिए निर्भरताओं को नियमित रूप से अपडेट करें।

### चुनौतियाँ

MCP स्ट्रीमिंग सर्वरों में सुरक्षा लागू करते समय आपको कुछ चुनौतियों का सामना करना पड़ेगा:

- सुरक्षा और विकास की सहजता के बीच संतुलन बनाना
- विभिन्न क्लाइंट परिवेशों के साथ संगतता सुनिश्चित करना

## SSE से Streamable HTTP पर अपग्रेड करना

लेगेसी HTTP+SSE ट्रांसपोर्ट का उपयोग करने वाले अनुप्रयोगों के लिए, Streamable
HTTP में माइग्रेट करें। Server-Sent Events (SSE) Streamable HTTP में अब भी एक प्रतिक्रिया प्रारूप बने रहते हैं।

### अपग्रेड क्यों करें?

दूरस्थ MCP सर्वरों के लिए आधुनिक Streamable HTTP का उपयोग करें। SSE अब भी
POST प्रतिक्रिया में प्रगति को एन्कोड कर सकता है; यह पदावनत, स्वतंत्र
HTTP+SSE ट्रांसपोर्ट या प्रोटोकॉल सत्र बनाए रखने का कारण नहीं है।

### माइग्रेशन के चरण

HTTP+SSE से Streamable HTTP पर माइग्रेट करने का तरीका यहाँ दिया गया है:

- **सर्वर अपडेट करें** चेक-इन किए गए समाधान में दिखाए गए स्टेटलेस HTTP ऐप पर।
- **क्लाइंट को पिन करें** को `2026-07-28` और वास्तविक क्षमताओं का स्पष्ट रूप से पता लगाएँ।
- **प्रगति कॉलबैक जोड़ें** हर लंबे समय तक चलने वाले टूल कॉल में।
- **वायर कॉन्ट्रैक्ट का परीक्षण करें**: अनुरोध मेटाडेटा, रूटिंग हेडर, पूर्ण परिणाम,
  असमर्थित संस्करण की त्रुटियाँ, और Host/Origin जाँचें।

### अनुकूलता बनाए रखना

ये नमूने चुपचाप डाउनग्रेड करने के बजाय लेगेसी नेगोशिएशन को अस्वीकार करते हैं।
क्लाइंट और सर्वर को साथ-साथ माइग्रेट करें। यदि अलग से किसी उत्पादन अनुकूलता
एंडपॉइंट की आवश्यकता हो, तो उसे अलग रखें और उसकी सेवा-समाप्ति का दस्तावेज़ बनाएँ; यह
वर्तमान विनिर्देश वाले इन नमूनों का हिस्सा नहीं है।

### चुनौतियाँ

माइग्रेशन के दौरान निम्नलिखित चुनौतियों का समाधान करना सुनिश्चित करें:

- सुनिश्चित करना कि सभी क्लाइंट अपडेट हों
- सूचनाएँ पहुँचाने के तरीकों में अंतर संभालना

### असाइनमेंट: अपना स्ट्रीमिंग MCP ऐप बनाएँ

**परिदृश्य:**
एक MCP सर्वर और क्लाइंट बनाएँ, जहाँ सर्वर वस्तुओं की सूची (जैसे, फ़ाइलें या दस्तावेज़) को संसाधित करे और हर संसाधित वस्तु के लिए एक सूचना भेजे। क्लाइंट को प्रत्येक सूचना आते ही प्रदर्शित करनी चाहिए।

**चरण:**

1. एक ऐसा सर्वर टूल लागू करें जो सूची को संसाधित करे और हर वस्तु के लिए सूचनाएँ भेजे।
2. अपडेट प्रदर्शित करने के लिए प्रति-कॉल प्रगति कॉलबैक वाला क्लाइंट लागू करें।
3. सर्वर और क्लाइंट दोनों चलाकर अपने कार्यान्वयन का परीक्षण करें और सूचनाओं को देखें।

[समाधान](./solution/README.md)

## सारांश

Streamable HTTP स्वतंत्र अनुरोध भेजता है और अनुरोध के चलते समय प्रगति
सूचनाएँ लौटा सकता है। लोकल लूपबैक उदाहरणों को दूरस्थ रूप से तैनात करने से
पहले अतिरिक्त सुरक्षा नियंत्रणों की आवश्यकता होती है।

## अपनी समझ जाँचें

अनुरोध-विशिष्ट प्रगति सूचनाएँ कहाँ पहुँचती हैं? उस अनुरोध की प्रतिक्रिया स्ट्रीम में
जिसने उन्हें उत्पन्न किया, उसकी अंतिम प्रतिक्रिया से पहले।

## आगे पढ़ें और अब आगे क्या?

MCP स्ट्रीमिंग के साथ अपनी यात्रा जारी रखने और अपना ज्ञान बढ़ाने के लिए, यह अनुभाग अधिक उन्नत अनुप्रयोग बनाने हेतु अतिरिक्त संसाधन और सुझाए गए अगले चरण प्रदान करता है।

### आगे पढ़ें

- [.NET में HTTP प्रतिक्रिया स्ट्रीम पढ़ें — Microsoft](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Server-Sent Events — Microsoft (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [ASP.NET Core में CORS — Microsoft](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: स्ट्रीमिंग अनुरोध](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### अब आगे क्या?

- रियल-टाइम विश्लेषण, चैट या सहयोगात्मक संपादन के लिए स्ट्रीमिंग का उपयोग करने वाले अधिक उन्नत MCP टूल बनाने का प्रयास करें।
- MCP स्ट्रीमिंग को फ्रंटएंड फ़्रेमवर्क के साथ एकीकृत करने का अन्वेषण करें (React, Vue आदि) लाइव UI अपडेट के लिए।
- अगला: [MCP Inspector से डीबग करना](../13-mcp-inspector/README.md).
- वैकल्पिक: [Microsoft Foundry Toolkit का उपयोग करें](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->