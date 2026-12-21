# Model Context Protocolతో Streamable HTTP (MCP)

ఈ పాఠం లక్ష్యంగా పెట్టుకునేది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**స్థాయి:** ప్రారంభ స్థాయి. **అంచనా సమయం:** సెటప్ సమయం మినహాయించి 45–90 నిమిషాలు.
**ముందస్తు అవసరం:** [stdio రవాణా విధానం](../05-stdio-server/README.md) మరియు
HTTP గురించి ప్రాథమిక పరిచయం.

**ప్రయాణం:** [మునుపటి: stdio రవాణా విధానం](../05-stdio-server/README.md) |
[తదుపరి: MCP Inspector](../13-mcp-inspector/README.md).

ఈ పాఠం Streamable HTTPతో స్ట్రీమింగ్‌ను పరిచయం చేస్తుంది. ఇక్కడి స్థానిక ఉదాహరణలు
loopbackలో HTTPను ఉపయోగిస్తాయి; రిమోట్ అమలుకు HTTPS, తగిన అధీకరణ
మరియు నెట్‌వర్క్ నియంత్రణలు అవసరం. మీరు రవాణా విధానాలు, పురోగతి నోటిఫికేషన్‌లు,
పాత HTTP+SSE రవాణా విధానం నుంచి మార్పు గురించి తెలుసుకుంటారు.

## మీరు నేర్చుకునేవి

- అమలు కోసం stdio, Streamable HTTPలలో దేనిని ఎంచుకోవాలో తెలుసుకోండి.
- అభ్యర్థన పరిధిలోని పురోగతి నోటిఫికేషన్‌లను వివరించండి.
- స్థానిక HTTP ఉదాహరణను అమలు చేసి, రిమోట్ అమలుకు అవసరమైన నియంత్రణలను గుర్తించండి.

> [!NOTE]
> చేర్చిన పరిష్కారాలు లక్ష్యంగా చేసుకున్నది **MCP Specification `2026-07-28`**.
> ప్రస్తుత Streamable HTTP అభ్యర్థనలు స్వయం-పూర్తి
> POST అభ్యర్థనలు, వాటితో పాటు `MCP-Protocol-Version` మరియు `Mcp-Method` హెడర్‌లు, అలాగే
> `Mcp-Name` అవసరమైన చోట. చూడండి
> [MCPలో ఏమి మారింది: 2026-07-28 Specification](../../01-CoreConcepts/mcp-2026-07-28.md)
> కొత్త అమలులో ఈ ఉదాహరణలను ఉపయోగించే ముందు.

## MCPలో రవాణా విధానాలు మరియు స్ట్రీమింగ్

ఈ విభాగం MCPలో అందుబాటులో ఉన్న వివిధ రవాణా విధానాలను, క్లయింట్లు మరియు సర్వర్‌ల మధ్య నిజ-సమయ సంభాషణకు స్ట్రీమింగ్ సామర్థ్యాలను అందించడంలో వాటి పాత్రను పరిశీలిస్తుంది.

### రవాణా విధానం అంటే ఏమిటి?

క్లయింట్ మరియు సర్వర్ మధ్య డేటా ఎలా మార్పిడి అవుతుందో రవాణా విధానం నిర్వచిస్తుంది. విభిన్న పరిసరాలు, అవసరాలకు అనుగుణంగా MCP అనేక రవాణా రకాలకు మద్దతు ఇస్తుంది:

- **stdio**: ప్రామాణిక ఇన్‌పుట్/అవుట్‌పుట్; స్థానిక మరియు CLI-ఆధారిత సాధనాలకు అనుకూలం. సరళమైనదే, కానీ వెబ్ లేదా క్లౌడ్‌కు తగినది కాదు.
- **HTTP+SSE**: MCPలో నిలిపివేయబడిన పాత రిమోట్ రవాణా విధానం `2025-03-26`
    దాని స్థానంలో Streamable HTTP వచ్చింది. కొత్త అమలుల్లో దీన్ని ఉపయోగించవద్దు.
- **Streamable HTTP**: నోటిఫికేషన్‌లకు, మెరుగైన స్కేలబిలిటీకి మద్దతిచ్చే ఆధునిక HTTP-ఆధారిత స్ట్రీమింగ్ రవాణా విధానం. చాలా ఉత్పత్తి, క్లౌడ్ సందర్భాలకు సిఫార్సు చేయబడుతుంది.

### పోలిక పట్టిక

ఈ రవాణా విధానాల మధ్య తేడాలను అర్థం చేసుకోవడానికి దిగువ పోలిక పట్టికను చూడండి:

| రవాణా విధానం | స్థితి | నోటిఫికేషన్‌లు | సాధారణ వినియోగం |
|---|---|---|---|
| stdio | ప్రస్తుత | అవును | స్థానిక ఉపప్రక్రియలు |
| HTTP+SSE | నిలిపివేయబడింది | అవును | పాత రిమోట్ అమలులు |
| Streamable HTTP | ప్రస్తుత | అవును | రిమోట్ మరియు క్లౌడ్ సర్వర్‌లు |

> **చిట్కా:** సరైన రవాణా విధానాన్ని ఎంచుకోవడం పనితీరు, స్కేలబిలిటీ, వినియోగదారు అనుభవంపై ప్రభావం చూపుతుంది. **Streamable HTTP** ఆధునిక, స్కేలబుల్, క్లౌడ్‌కు సిద్ధమైన అప్లికేషన్‌లకు సిఫార్సు చేయబడుతుంది.

ప్రామాణిక రవాణా విధానాలు stdio, Streamable HTTP. HTTP+SSE పాత ఉదాహరణల్లో
మాత్రమే కనిపిస్తుంది.

## స్ట్రీమింగ్: భావనలు మరియు ప్రేరణ

సమర్థవంతమైన నిజ-సమయ సంభాషణ వ్యవస్థలను అమలు చేయడానికి స్ట్రీమింగ్ వెనుక ఉన్న ప్రాథమిక భావనలు, దాని అవసరాన్ని అర్థం చేసుకోవడం చాలా ముఖ్యం.

**స్ట్రీమింగ్** నెట్‌వర్క్ ప్రోగ్రామింగ్‌లో, మొత్తం ప్రతిస్పందన సిద్ధమయ్యే వరకు వేచి ఉండకుండా, డేటాను చిన్న, నిర్వహించగల భాగాలుగా లేదా సంఘటనల క్రమంగా పంపి స్వీకరించే పద్ధతి. ఇది ముఖ్యంగా వీటికి ఉపయోగకరం:

- పెద్ద ఫైళ్లు లేదా డేటాసెట్‌లు.
- నిజ-సమయ నవీకరణలు (ఉదా., చాట్, పురోగతి సూచికలు).
- వినియోగదారుకు సమాచారం అందిస్తూనే ఉండాలనుకునే దీర్ఘకాలిక గణనలు.

స్ట్రీమింగ్ గురించి ఉన్నత స్థాయిలో తెలుసుకోవాల్సినవి ఇవి:

- డేటా ఒకేసారి కాకుండా క్రమంగా అందుతుంది.
- డేటా వచ్చినప్పుడే క్లయింట్ దాన్ని ప్రాసెస్ చేయగలదు.
- అనుభూతి పరమైన ఆలస్యాన్ని తగ్గించి వినియోగదారు అనుభవాన్ని మెరుగుపరుస్తుంది.

### స్ట్రీమింగ్‌ను ఎందుకు ఉపయోగించాలి?

స్ట్రీమింగ్‌ను ఉపయోగించడానికి కారణాలు ఇవి:

- చివర్లో మాత్రమే కాకుండా, వినియోగదారులకు వెంటనే స్పందన లభిస్తుంది
- నిజ-సమయ అప్లికేషన్‌లు, స్పందించే UIలను సాధ్యం చేస్తుంది
- నెట్‌వర్క్, గణన వనరులను మరింత సమర్థవంతంగా ఉపయోగిస్తుంది

### ఉదాహరణ: ప్రస్తుత MCP మరియు సాధారణ HTTP స్ట్రీమింగ్

Python ఉదాహరణ ప్రస్తుత MCPను ఉపయోగిస్తుంది. కింద ఉన్న చిన్న Java WebFlux పోలిక
సాధారణ HTTPకు సంబంధించినది, **MCP అమలు కాదు**: దాని GET ఎండ్‌పాయింట్
డిస్కవరీ, టూల్‌లు లేదా అభ్యర్థన మెటాడేటాను అమలు చేయదు. ప్రస్తుత Java MCP
పూర్తి అమలుల కోసం, ఈ గైడ్‌ను ఉపయోగించండి: [సర్వర్ మరియు క్లయింట్ గైడ్](solution/java/README.md),
ఇది ఒక `calculate` టూల్ కాల్ సమయంలో పురోగతిని నివేదిస్తుంది.

#### Python

**సర్వర్ (అధికారిక MCP HTTP యాప్‌ను ఉపయోగించే Python):**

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

**క్లయింట్ (అధికారిక MCP క్లయింట్‌ను ఉపయోగించే Python):**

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

సర్వర్ మూడు పురోగతి నోటిఫికేషన్‌లను నివేదించి, ఆ తర్వాత ఒక సంపూర్ణ
టూల్ ఫలితాన్ని తిరిగి ఇస్తుంది. SDK POST ప్రతిస్పందన స్ట్రీమ్‌ను నిర్వహించి, పురోగతిని
కాల్‌కి చెందిన callbackతో అనుసంధానిస్తుంది. దీనికి `requests` లేదా FastAPI ఆధారపడటం అవసరం లేదు.

#### Java

**సర్వర్ (Spring Boot, Server-Sent Events ఉపయోగించే Java):**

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

**క్లయింట్ (Spring WebFlux WebClient ఉపయోగించే Java):**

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

**Java అమలు గమనికలు:**

- Spring Boot యొక్క reactive stackను ఉపయోగిస్తుంది; స్ట్రీమింగ్ కోసం `Flux` ను ఉపయోగిస్తుంది
- `ServerSentEvent` ఈవెంట్ రకాలతో నిర్మాణాత్మక ఈవెంట్ స్ట్రీమింగ్‌ను అందిస్తుంది
- `WebClient` తో `bodyToFlux()` reactive స్ట్రీమింగ్ వినియోగాన్ని సాధ్యం చేస్తుంది
- `delayElements()` ఈవెంట్‌ల మధ్య ప్రాసెసింగ్ సమయాన్ని అనుకరిస్తుంది
- ఈవెంట్‌లకు రకాలు ఉండవచ్చు (`info`, `result`) క్లయింట్ వాటిని మెరుగ్గా నిర్వహించేందుకు

### పోలిక: సంప్రదాయ స్ట్రీమింగ్ మరియు MCP స్ట్రీమింగ్

సంప్రదాయ పద్ధతిలో స్ట్రీమింగ్ ఎలా పనిచేస్తుంది, MCPలో అది ఎలా పనిచేస్తుంది అనే తేడాలను ఇలా చూపవచ్చు:

| లక్షణం                | సంప్రదాయ HTTP స్ట్రీమింగ్         | MCP స్ట్రీమింగ్ (నోటిఫికేషన్‌లు)      |
|------------------------|-------------------------------|-------------------------------------|
| ప్రధాన ప్రతిస్పందన          | భాగాలుగా                       | చివర్లో ఒకటే                      |
| పురోగతి నవీకరణలు       | డేటా భాగాలుగా పంపబడతాయి           | నోటిఫికేషన్‌లుగా పంపబడతాయి               |
| క్లయింట్ అవసరాలు    | స్ట్రీమ్‌ను ప్రాసెస్ చేయాలి           | ప్రతి కాల్‌కు SDK పురోగతి callback      |
| వినియోగ సందర్భం               | పెద్ద ఫైళ్లు, AI టోకెన్ స్ట్రీమ్‌లు | అభ్యర్థన పరిధిలోని పురోగతి             |

### సిఫార్సులు

సాధారణ HTTP ఎండ్‌పాయింట్, ఉదాహరణకు Java `/calculate`
పోలిక, మరియు క్లయింట్ ఒప్పందం ఆధారంగా MCPను ఎంచుకోండి. సరళమైన డేటా
స్ట్రీమ్‌లకు సాధారణ ఎండ్‌పాయింట్ సరిపోవచ్చు; MCP పురోగతి నోటిఫికేషన్‌లు
చివరి ఫలితాన్ని వేరుగా ఉంచుతూనే దీర్ఘకాలిక టూల్ కాల్‌ల స్థితిని నివేదించడంలో సహాయపడతాయి.

## MCPలో స్ట్రీమింగ్

MCPలో, తుది టూల్ ప్రతిస్పందన సంపూర్ణ JSON-RPC ఫలితంగానే ఉంటుంది.
అభ్యర్థన నడుస్తున్నప్పుడు, దాని ప్రతిస్పందన స్ట్రీమ్‌లో ఆ అభ్యర్థన
`notifications/progress` పురోగతి టోకెన్‌తో అనుసంధానమైన సందేశాలు ఉండవచ్చు.

### ఇది ఎలా పనిచేస్తుంది

ప్రధాన ఫలితం ఇప్పటికీ ఒకే ప్రతిస్పందనగా పంపబడుతుంది. అయితే, ప్రాసెసింగ్ సమయంలో నోటిఫికేషన్‌లను వేర్వేరు సందేశాలుగా పంపి క్లయింట్‌ను నిజ సమయంలో నవీకరించవచ్చు. క్లయింట్ ఈ నోటిఫికేషన్‌లను నిర్వహించి చూపగలగాలి.

### అభ్యర్థన పరిధిలోని పురోగతిని స్వీకరించే వ్యాయామం

ప్రారంభించండి [స్థానిక Python సర్వర్](./solution/python/README.md)ఈ క్లయింట్
చేర్చిన `process_files` టూల్‌ను ఉపయోగిస్తుంది; ప్రస్తుత specificationకు బాహ్య
హోస్ట్ చేసిన సేవ మద్దతిస్తుందని ఊహించదు. డేటా loopback వెలుపలికి వెళ్లదు.

CPython 3.13.17, సక్రియ వర్చువల్ ఎన్విరాన్‌మెంట్‌తో SDKను ఇన్‌స్టాల్ చేయండి:

```sh
python -m pip install "mcp==2.3.0"
```

దీన్ని ఇలా సేవ్ చేయండి `progress_client.py` మరియు అమలు చేయండి `python progress_client.py`:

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

పెరుగుతూ వెళ్లే మూడు పురోగతి నవీకరణల తర్వాత పూర్తి ఫైల్ ఫలితం వస్తుందని ఆశించండి.
స్క్రిప్ట్ తనిఖీ చేసేది `is_error` ఎందుకంటే HTTP విజయవంతమైనా టూల్ విఫలం కావచ్చు.
పురోగతి ఈ POST ప్రతిస్పందనకే చెందుతుంది; శాశ్వత ప్రోటోకాల్ సెషన్,
ప్రత్యేక GET స్ట్రీమ్ లేదా సెషన్ గుర్తింపు అవసరం లేదు.

## నోటిఫికేషన్ అంటే ఏమిటి?

“నోటిఫికేషన్” అన్నాం; MCP సందర్భంలో దాని అర్థం ఏమిటి?

నోటిఫికేషన్ అనేది `id` లేని JSON-RPC సందేశం; దానికి
ప్రతిస్పందన అందదు. MCP పురోగతి, రద్దు,
ఇతర ఏకదిశ సంఘటనల కోసం నోటిఫికేషన్‌లను ఉపయోగిస్తుంది.

MCP `2026-07-28` కు ప్రారంభ హ్యాండ్‌షేక్ లేదా
`notifications/initialized`లేదు. SDK ప్రతి ఆపరేషన్‌లో అభ్యర్థన మెటాడేటాను విడిగా పంపుతుంది
.

నోటిఫికేషన్ JSON సందేశంగా ఇలా కనిపిస్తుంది:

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

ప్రారంభ అభ్యర్థన మెటాడేటాలో క్లయింట్ పురోగతి టోకెన్‌ను అందిస్తుంది.
టోకెన్‌లను మాన్యువల్‌గా సృష్టించకుండా SDK పురోగతి callbackలను ఉపయోగించండి.
పురోగతి అనేది అభ్యర్థనకు వెలుపలి ఛానెల్ కాదు: అది క్రియాశీల అభ్యర్థనకే చెందుతుంది.
డయాగ్నస్టిక్స్ కోసం, stdioతో stderr లేదా
OpenTelemetry వంటి నిర్మాణాత్మక పరిశీలన సాధనాలను ఉపయోగించండి; నిలిపివేసిన ప్రోటోకాల్ Logging ఫీచర్‌ను కాదు.

## MCPలో నోటిఫికేషన్‌లను అమలు చేయడం

MCPలో నోటిఫికేషన్‌లను అమలు చేయడానికి, నిజ-సమయ నవీకరణలను నిర్వహించేలా సర్వర్, క్లయింట్ రెండింటినీ సెటప్ చేయాలి. దీని వల్ల దీర్ఘకాలిక ఆపరేషన్‌ల సమయంలో మీ అప్లికేషన్ వినియోగదారులకు తక్షణ స్పందనను అందించగలదు.

### సర్వర్ వైపు: నోటిఫికేషన్‌లను పంపడం

ముందుగా సర్వర్ వైపు చూద్దాం. MCPలో, అభ్యర్థనలను ప్రాసెస్ చేస్తున్నప్పుడు నోటిఫికేషన్‌లను పంపగల టూల్‌లను నిర్వచిస్తారు. క్లయింట్‌కు సందేశాలు పంపడానికి సర్వర్ context ఆబ్జెక్ట్‌ను ఉపయోగిస్తుంది (సాధారణంగా `ctx`) .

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

ఈ `process_files` టూల్ ఫైళ్లను ప్రాసెస్ చేస్తున్నప్పుడు పురోగతిని నివేదిస్తుంది.
`ctx.report_progress(...)` పంపుతుంది `notifications/progress`; ఇది
నిలిపివేసిన logging callbackను ఉపయోగించదు.

పురోగతి కోసం HTTP ప్రతిస్పందన స్ట్రీమింగ్‌ను ప్రారంభించి ఉంచండి; టూల్‌ను కాల్ చేసేటప్పుడు
`progress_callback` అందించండి. చేర్చిన సర్వర్ ఇలా నడుస్తుంది:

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

ఈ .NET ఉదాహరణలో, `ProcessFiles` టూల్‌కు `[McpServerTool]` అట్రిబ్యూట్‌ను గుర్తించి, ప్రతి ఫైల్‌ను ప్రాసెస్ చేస్తున్నప్పుడు క్లయింట్‌కు మూడు పురోగతి నోటిఫికేషన్‌లను పంపుతుంది. SDK `IProgress<ProgressNotificationValue>` పరామితిని స్వయంచాలకంగా ఇంజెక్ట్ చేస్తుంది (అది టూల్ ఇన్‌పుట్ స్కీమాలో కనిపించదు)మరియు ప్రతి `progress.Report(...)` కాల్ క్లయింట్‌కు ఒక `notifications/progress` సందేశాన్ని పంపుతుంది.

.NET MCP సర్వర్‌లో నోటిఫికేషన్‌లను ప్రారంభించడానికి, మీరు `ModelContextProtocol.AspNetCore` ప్యాకేజీ నుంచి Streamable HTTP రవాణా విధానాన్ని ఉపయోగిస్తున్నారని నిర్ధారించుకోండి:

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

### క్లయింట్ వైపు: నోటిఫికేషన్‌లను స్వీకరించడం

నోటిఫికేషన్‌లు వచ్చినప్పుడు వాటిని ప్రాసెస్ చేసి చూపించడానికి క్లయింట్ ఒక సందేశ హ్యాండ్లర్‌ను అమలు చేయాలి.

#### Python

లోని [వ్యాయామ క్లయింట్](#exercise-consume-request-scoped-progress),
`show_progress` కాల్ పురోగతిని నిర్వహిస్తుంది. స్పష్టమైన wire discovery ద్వారా
కు ముందు సర్వర్ సామర్థ్యాలు స్థాపించబడతాయి `call_tool`; SDK నవీకరణలను
ప్రారంభ అభ్యర్థనతో అనుసంధానిస్తుంది.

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

ఈ .NET ఉదాహరణలో, క్లయింట్ ఒక `IProgress<ProgressNotificationValue>`
హ్యాండ్లర్‌ను `CallToolAsync`కు పంపుతుంది. SDK అభ్యర్థనకు పురోగతి టోకెన్‌ను జతచేస్తుంది
మరియు సరిపోలే `notifications/progress` సందేశాలను ఆ హ్యాండ్లర్‌కు పంపిస్తుంది.
Callback షెడ్యూలింగ్ అవుట్‌పుట్ ఎప్పుడు కనిపిస్తుందో ప్రభావితం చేయవచ్చు. ఇతర నోటిఫికేషన్
రకాల కోసం, దీనితో హ్యాండ్లర్‌ను నమోదు చేయవచ్చు `client.RegisterNotificationHandler(...)`.

Streamable HTTPలో, ప్రతిస్పందన స్ట్రీమింగ్‌ను ప్రారంభించి ఉంచి, అభ్యర్థనలో
పురోగతి callbackను అందించండి. stdio కూడా నోటిఫికేషన్‌లకు మద్దతిస్తుంది.

## పురోగతి నోటిఫికేషన్‌లు మరియు సందర్భాలు

ఈ విభాగం MCPలో పురోగతి నోటిఫికేషన్‌ల భావన, వాటి ప్రాముఖ్యత, Streamable HTTPతో వాటిని ఎలా అమలు చేయాలో వివరిస్తుంది. మీ అవగాహనను బలపరిచే ఆచరణాత్మక అసైన్‌మెంట్ కూడా ఇందులో ఉంది.

పురోగతి నోటిఫికేషన్‌లు అనేవి దీర్ఘకాలిక ఆపరేషన్‌ల సమయంలో సర్వర్ నుంచి క్లయింట్‌కు పంపబడే నిజ-సమయ సందేశాలు. మొత్తం ప్రక్రియ పూర్తయ్యే వరకు వేచి ఉండే బదులు, సర్వర్ ప్రస్తుత స్థితి గురించి క్లయింట్‌కు ఎప్పటికప్పుడు తెలియజేస్తుంది. ఇది పారదర్శకతను, వినియోగదారు అనుభవాన్ని మెరుగుపరచి, డీబగ్గింగ్‌ను సులభతరం చేస్తుంది.

**ఉదాహరణ:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### పురోగతి నోటిఫికేషన్‌లను ఎలా అమలు చేయాలి

MCPలో పురోగతి నోటిఫికేషన్‌లను ఇలా అమలు చేయవచ్చు:

- **సర్వర్‌లో:** ఉపయోగించండి `ctx.report_progress(progress, total, message)` గా
  ప్రతి అంశాన్ని ప్రాసెస్ చేసినప్పుడు, తుది ఫలితాన్ని తిరిగి ఇవ్వడానికి ముందు.
- **క్లయింట్‌లో:** నోటిఫికేషన్‌లు వచ్చినప్పుడు వాటిని విని చూపించే సందేశ హ్యాండ్లర్‌ను అమలు చేయండి. ఈ హ్యాండ్లర్ నోటిఫికేషన్‌లను తుది ఫలితం నుంచి వేరు చేస్తుంది.

ఈ [వ్యాయామం](#exercise-consume-request-scoped-progress) పూర్తి
Python క్లయింట్‌ను కలిగి ఉండి, దాని సర్వర్‌కు లింక్ చేస్తుంది.

## భద్రతా అంశాలు

ఏ సర్వర్‌ను అమలు చేసినా భద్రతకు అత్యంత ప్రాధాన్యత ఇవ్వాలి; ముఖ్యంగా MCPలో Streamable HTTP వంటి HTTP-ఆధారిత రవాణా విధానాలను ఉపయోగించినప్పుడు.

HTTP-ఆధారిత రవాణా విధానాలతో MCP సర్వర్‌లను అమలు చేస్తున్నప్పుడు, అనేక దాడి మార్గాలు, రక్షణ పద్ధతులపై జాగ్రత్తగా దృష్టి పెట్టాల్సి ఉంటుంది; అందువల్ల భద్రత అత్యంత కీలకం.

### సారాంశం

HTTP ద్వారా MCP సర్వర్‌లను అందుబాటులో ఉంచినప్పుడు భద్రత కీలకం. Streamable HTTP కొత్త దాడి ఉపరితలాలను సృష్టిస్తుంది; జాగ్రత్తగా కాన్ఫిగర్ చేయాలి.

భద్రతకు సంబంధించిన కొన్ని ముఖ్య అంశాలు ఇవి:

- **Host మరియు Origin ధృవీకరణ**: DNS rebinding నుంచి రక్షించడంలో సహాయపడేందుకు, HTTP hostను మరియు రవాణా విధానం కోరిన `Origin`
  హెడర్‌ను ధృవీకరించండి.
  Origin తనిఖీలు అధీకరణ కావు; బ్రౌజర్ కాని క్లయింట్లు హెడర్‌ను పంపకుండా ఉండవచ్చు.
- **Loopbackకు బైండ్ చేయడం**: స్థానిక అభివృద్ధి కోసం loopback చిరునామాకు బైండ్ చేయండి
  ఉదాహరణకు `127.0.0.1` పబ్లిక్ ఇంటర్‌ఫేస్‌కు బదులుగా.
- **అధీకరణ**: అధీకరణను అమలు చేయండి (ఉదా., API కీలు, OAuth) ఉత్పత్తి అమలుల కోసం.
- **CORS**: Cross-Origin Resource Sharingను కాన్ఫిగర్ చేయండి (CORS) ప్రాప్యతను పరిమితం చేసే విధానాలను.
- **HTTPS**: ట్రాఫిక్‌ను గుప్తీకరించడానికి ఉత్పత్తిలో HTTPSను ఉపయోగించండి.

### ఉత్తమ పద్ధతులు

అలాగే, మీ MCP స్ట్రీమింగ్ సర్వర్‌లో భద్రతను అమలు చేసేటప్పుడు అనుసరించాల్సిన కొన్ని ఉత్తమ పద్ధతులు ఇవి:

- ధృవీకరించని ఇన్‌కమింగ్ అభ్యర్థనలను ఎప్పుడూ నమ్మవద్దు.
- ఆధార వివరాలు లేదా సున్నితమైన ఇన్‌పుట్‌లను లాగ్ చేయకుండా ప్రాప్యత, లోపాలను పర్యవేక్షించండి.
- భద్రతా లోపాలను సరిచేయడానికి ఆధారపడే ప్యాకేజీలను క్రమం తప్పకుండా నవీకరించండి.

### సవాళ్లు

MCP స్ట్రీమింగ్ సర్వర్‌లలో భద్రతను అమలు చేసేటప్పుడు మీరు కొన్ని సవాళ్లను ఎదుర్కొంటారు:

- భద్రత, అభివృద్ధి సౌలభ్యం మధ్య సమతుల్యత సాధించడం
- విభిన్న క్లయింట్ పరిసరాలతో అనుకూలతను నిర్ధారించడం

## SSE నుంచి Streamable HTTPకు అప్‌గ్రేడ్ చేయడం

లెగసీ HTTP+SSE ట్రాన్స్‌పోర్ట్‌ను ఉపయోగించే అప్లికేషన్‌ల కోసం, Streamable
HTTPకు మారండి. Server-Sent Events (SSE) అనేవి Streamable HTTPలో ప్రతిస్పందన ఫార్మాట్‌గా కొనసాగుతాయి.

### ఎందుకు అప్‌గ్రేడ్ చేయాలి?

రిమోట్ MCP సర్వర్‌ల కోసం ఆధునిక Streamable HTTPను ఉపయోగించండి. SSE ద్వారా కూడా
POST ప్రతిస్పందనలో ప్రోగ్రెస్‌ను తెలియజేయవచ్చు; అందుకోసం నిలిపివేయబడిన
ప్రత్యేక HTTP+SSE ట్రాన్స్‌పోర్ట్‌ను లేదా ప్రోటోకాల్ సెషన్‌ను కొనసాగించాల్సిన అవసరం లేదు.

### మైగ్రేషన్ దశలు

HTTP+SSE నుంచి Streamable HTTPకు ఎలా మారాలో ఇక్కడ చూడండి:

- **సర్వర్‌ను నవీకరించండి** చెక్-ఇన్ చేసిన సొల్యూషన్‌లో చూపిన స్టేట్‌లెస్ HTTP యాప్‌కు.
- **క్లయింట్‌ను నిర్దేశించండి** కు `2026-07-28` మరియు వాస్తవ సామర్థ్యాలను స్పష్టంగా గుర్తించండి.
- **ప్రోగ్రెస్ కాల్‌బ్యాక్‌ను జోడించండి** ప్రతి ఎక్కువ సమయం పట్టే టూల్ కాల్‌కు.
- **వైర్ కాంట్రాక్ట్‌ను పరీక్షించండి**: అభ్యర్థన మెటాడేటా, రూటింగ్ హెడర్‌లు, పూర్తి ఫలితాలు,
  మద్దతు లేని వెర్షన్ లోపాలు, Host మరియు/Origin తనిఖీలను.

### అనుకూలతను కొనసాగించడం

ఈ నమూనాలు పాత నెగోషియేషన్‌ను మౌనంగా తగ్గించే బదులు తిరస్కరిస్తాయి.
క్లయింట్‌లు, సర్వర్‌లను కలిపి మైగ్రేట్ చేయండి. ప్రత్యేక ప్రొడక్షన్ అనుకూలత
ఎండ్‌పాయింట్ అవసరమైతే, దాన్ని వేరుచేసి, దాని తొలగింపు ప్రణాళికను నమోదు చేయండి; అది
ఈ ప్రస్తుత స్పెసిఫికేషన్ నమూనాల్లో భాగం కాదు.

### సవాళ్లు

మైగ్రేషన్ సమయంలో ఈ క్రింది సవాళ్లను తప్పక పరిష్కరించండి:

- క్లయింట్‌లన్నీ నవీకరించబడ్డాయని నిర్ధారించడం
- నోటిఫికేషన్‌ల పంపిణీలోని తేడాలను నిర్వహించడం

### అసైన్‌మెంట్: మీ స్వంత స్ట్రీమింగ్ MCP యాప్‌ను రూపొందించండి

**సందర్భం:**
సర్వర్ అంశాల జాబితాను ప్రాసెస్ చేసి, ప్రాసెస్ చేసిన ప్రతి అంశానికి (ఉదా., ఫైళ్లు లేదా పత్రాలు) ఒక నోటిఫికేషన్ పంపే MCP సర్వర్, క్లయింట్‌ను రూపొందించండి. ప్రతి నోటిఫికేషన్ వచ్చిన వెంటనే క్లయింట్ దాన్ని ప్రదర్శించాలి.

**దశలు:**

1. జాబితాను ప్రాసెస్ చేసి, ప్రతి అంశానికి నోటిఫికేషన్‌లు పంపే సర్వర్ టూల్‌ను అమలు చేయండి.
2. అప్‌డేట్‌లను ప్రదర్శించడానికి, ప్రతి కాల్‌కు ప్రత్యేకమైన ప్రోగ్రెస్ కాల్‌బ్యాక్ ఉన్న క్లయింట్‌ను అమలు చేయండి.
3. సర్వర్, క్లయింట్ రెండింటినీ నడిపి, నోటిఫికేషన్‌లను గమనించడం ద్వారా మీ అమలును పరీక్షించండి.

[సొల్యూషన్](./solution/README.md)

## సారాంశం

Streamable HTTP స్వతంత్ర అభ్యర్థనలను పంపుతుంది; అభ్యర్థన కొనసాగుతున్నప్పుడు ప్రోగ్రెస్
నోటిఫికేషన్‌లను కూడా తిరిగి పంపగలదు. స్థానిక లూప్‌బ్యాక్ ఉదాహరణలను రిమోట్‌గా అమలు చేయడానికి ముందు
అదనపు భద్రతా నియంత్రణలు అవసరం.

## మీ అవగాహనను పరీక్షించుకోండి

అభ్యర్థన పరిధిలోని ప్రోగ్రెస్ నోటిఫికేషన్‌లు ఎక్కడికి వస్తాయి? వాటిని సృష్టించిన అభ్యర్థనకు చెందిన ప్రతిస్పందన స్ట్రీమ్‌లో,
దాని తుది ప్రతిస్పందనకు ముందు వస్తాయి.

## మరింత చదవండి మరియు తదుపరి ఏమిటి?

MCP స్ట్రీమింగ్‌తో మీ ప్రయాణాన్ని కొనసాగించి, మీ పరిజ్ఞానాన్ని విస్తరించుకోవడానికి, మరింత అధునాతన అప్లికేషన్‌లను రూపొందించేందుకు ఈ విభాగం అదనపు వనరులను, సూచించిన తదుపరి దశలను అందిస్తుంది.

### మరింత చదవండి

- [Microsoft: .NETలో HTTP ప్రతిస్పందన స్ట్రీమ్‌లను చదవండి](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: Server-Sent Events (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: ASP.NET Coreలో CORS](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: స్ట్రీమింగ్ అభ్యర్థనలు](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### తదుపరి ఏమిటి?

- రియల్-టైమ్ అనలిటిక్స్, చాట్ లేదా సహకార ఎడిటింగ్ కోసం స్ట్రీమింగ్‌ను ఉపయోగించే మరింత అధునాతన MCP టూల్‌లను రూపొందించడానికి ప్రయత్నించండి.
- MCP స్ట్రీమింగ్‌ను ఫ్రంట్‌ఎండ్ ఫ్రేమ్‌వర్క్‌లతో అనుసంధానించడాన్ని అన్వేషించండి (React, Vue మొదలైనవి) లైవ్ UI అప్‌డేట్‌ల కోసం.
- తదుపరి: [MCP Inspectorతో డీబగ్గింగ్](../13-mcp-inspector/README.md).
- ఐచ్ఛికం: [Microsoft Foundry Toolkitను ఉపయోగించండి](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->