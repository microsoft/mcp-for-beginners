# మోడల్ కాంటెక్స్ట్ ప్రోటోకాల్‌తో స్ట్రీమబుల్ HTTP (MCP)

ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP స్పెసిఫికేషన్ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**స్థాయి:** ప్రారంభ స్థాయి. **అంచనా సమయం:** సెటప్ సమయం మినహా 45–90 నిమిషాలు.
**ముందస్తు అవసరం:** [stdio ట్రాన్స్‌పోర్ట్](../05-stdio-server/README.md) మరియు
HTTPపై ప్రాథమిక అవగాహన.

**పాఠ్య ప్రయాణం:** [మునుపటిది: stdio ట్రాన్స్‌పోర్ట్](../05-stdio-server/README.md) |
[తదుపరిది: MCP Inspector](../13-mcp-inspector/README.md).

ఈ పాఠం Streamable HTTPతో స్ట్రీమింగ్‌ను పరిచయం చేస్తుంది. స్థానిక ఉదాహరణలు ఉపయోగించేది
loopbackలోని HTTP; రిమోట్ డిప్లాయ్‌మెంట్‌కు HTTPS, తగిన ఆథరైజేషన్
మరియు నెట్‌వర్క్ నియంత్రణలు అవసరం. మీరు ట్రాన్స్‌పోర్ట్‌లు, ప్రోగ్రెస్ నోటిఫికేషన్‌లు, అలాగే
పాత HTTP+SSE ట్రాన్స్‌పోర్ట్ నుంచి మైగ్రేషన్‌ను పరిశీలిస్తారు.

## మీరు నేర్చుకునేవి

- డిప్లాయ్‌మెంట్ కోసం stdio మరియు Streamable HTTP మధ్య ఎంపిక చేయడం.
- అభ్యర్థనకు పరిమితమైన ప్రోగ్రెస్ నోటిఫికేషన్‌లను వివరించడం.
- స్థానిక HTTP ఉదాహరణను అమలు చేసి, రిమోట్ డిప్లాయ్‌మెంట్‌కు అవసరమైన నియంత్రణలను గుర్తించడం.

> [!NOTE]
> రిపోజిటరీలోని సొల్యూషన్‌లు లక్ష్యంగా పెట్టుకున్నది **MCP స్పెసిఫికేషన్ `2026-07-28`**.
> ప్రస్తుత Streamable HTTP అభ్యర్థనలు స్వయం-సంపూర్ణమైనవి
> POST అభ్యర్థనలు, వాటిలో `MCP-Protocol-Version` మరియు `Mcp-Method` హెడర్‌లు, అలాగే
> `Mcp-Name` అవసరమైన చోట. చూడండి
> [MCPలో ఏమి మారింది: 2026-07-28 స్పెసిఫికేషన్](../../01-CoreConcepts/mcp-2026-07-28.md)
> కొత్త అమలులో ఈ ఉదాహరణలను ఉపయోగించే ముందు.

## MCPలో ట్రాన్స్‌పోర్ట్ విధానాలు మరియు స్ట్రీమింగ్

ఈ విభాగం MCPలో అందుబాటులో ఉన్న వివిధ ట్రాన్స్‌పోర్ట్ విధానాలను, క్లయింట్లు మరియు సర్వర్‌ల మధ్య నిజ-సమయ కమ్యూనికేషన్‌కు స్ట్రీమింగ్ సామర్థ్యాలను అందించడంలో వాటి పాత్రను పరిశీలిస్తుంది.

### ట్రాన్స్‌పోర్ట్ విధానం అంటే ఏమిటి?

క్లయింట్ మరియు సర్వర్ మధ్య డేటా ఎలా మార్పిడి అవుతుందో ట్రాన్స్‌పోర్ట్ విధానం నిర్వచిస్తుంది. వివిధ వాతావరణాలు, అవసరాలకు సరిపోయేలా MCP అనేక ట్రాన్స్‌పోర్ట్ రకాలకు మద్దతు ఇస్తుంది:

- **stdio**: ప్రామాణిక ఇన్‌పుట్/అవుట్‌పుట్; స్థానిక మరియు CLI ఆధారిత టూల్స్‌కు అనుకూలం. సరళమైనదే, కానీ వెబ్ లేదా క్లౌడ్‌కు అనుకూలం కాదు.
- **HTTP+SSE**: పాత రిమోట్ ట్రాన్స్‌పోర్ట్; MCPలో ఇది `2025-03-26`
    తొలగింపు దిశగా ఉంది, దాని స్థానంలో Streamable HTTP వచ్చింది. కొత్త అమలుల్లో దీనిని ఉపయోగించవద్దు.
- **Streamable HTTP**: నోటిఫికేషన్‌లకు మద్దతు ఇచ్చే, మెరుగైన స్కేలబిలిటీ కలిగిన ఆధునిక HTTP-ఆధారిత స్ట్రీమింగ్ ట్రాన్స్‌పోర్ట్. చాలా ప్రొడక్షన్ మరియు క్లౌడ్ సందర్భాలకు సిఫార్సు చేయబడుతుంది.

### పోలిక పట్టిక

ఈ ట్రాన్స్‌పోర్ట్ విధానాల మధ్య తేడాలను అర్థం చేసుకోవడానికి కింది పోలిక పట్టికను చూడండి:

| ట్రాన్స్‌పోర్ట్ | స్థితి | నోటిఫికేషన్‌లు | సాధారణ ఉపయోగం |
|---|---|---|---|
| stdio | ప్రస్తుత | అవును | స్థానిక subprocessలు |
| HTTP+SSE | తొలగింపు దిశగా ఉంది | అవును | పాత రిమోట్ అమలులు |
| Streamable HTTP | ప్రస్తుత | అవును | రిమోట్ మరియు క్లౌడ్ సర్వర్‌లు |

> **చిట్కా:** సరైన ట్రాన్స్‌పోర్ట్‌ను ఎంచుకోవడం పనితీరు, స్కేలబిలిటీ, వినియోగదారు అనుభవంపై ప్రభావం చూపుతుంది. **Streamable HTTP** ఆధునిక, స్కేలబుల్, క్లౌడ్‌కు సిద్ధమైన అప్లికేషన్‌లకు సిఫార్సు చేయబడుతుంది.

ప్రామాణిక ట్రాన్స్‌పోర్ట్‌లు stdio మరియు Streamable HTTP. HTTP+SSE కనిపించేది
పాత ఉదాహరణల్లో మాత్రమే.

## స్ట్రీమింగ్: భావనలు మరియు ప్రేరణ

సమర్థవంతమైన నిజ-సమయ కమ్యూనికేషన్ వ్యవస్థలను అమలు చేయడానికి, స్ట్రీమింగ్ వెనుక ఉన్న ప్రాథమిక భావనలు మరియు కారణాలను అర్థం చేసుకోవడం అవసరం.

**స్ట్రీమింగ్** నెట్‌వర్క్ ప్రోగ్రామింగ్‌లోని ఒక పద్ధతి. మొత్తం ప్రతిస్పందన సిద్ధమయ్యేవరకు వేచి ఉండకుండా, డేటాను చిన్న, నిర్వహించదగిన భాగాలుగా లేదా సంఘటనల క్రమంగా పంపడానికి, స్వీకరించడానికి ఇది అనుమతిస్తుంది. ఇది ముఖ్యంగా వీటికి ఉపయోగకరం:

- పెద్ద ఫైళ్లు లేదా డేటాసెట్‌లు.
- నిజ-సమయ నవీకరణలు (ఉదా., చాట్, ప్రోగ్రెస్ బార్‌లు).
- వినియోగదారుకు సమాచారం అందిస్తూ ఉండాలనుకునే, ఎక్కువ సమయం పట్టే గణనలు.

స్ట్రీమింగ్ గురించి ప్రాథమికంగా తెలుసుకోవాల్సిన విషయాలు ఇవి:

- డేటా అంతా ఒకేసారి కాకుండా క్రమంగా అందుతుంది.
- డేటా వచ్చిన వెంటనే క్లయింట్ దాన్ని ప్రాసెస్ చేయగలదు.
- అనుభవంలో ఆలస్యాన్ని తగ్గించి, వినియోగదారు అనుభవాన్ని మెరుగుపరుస్తుంది.

### స్ట్రీమింగ్‌ను ఎందుకు ఉపయోగించాలి?

స్ట్రీమింగ్‌ను ఉపయోగించడానికి కారణాలు ఇవి:

- వినియోగదారులకు చివర్లో మాత్రమే కాకుండా, వెంటనే స్పందన లభిస్తుంది
- నిజ-సమయ అప్లికేషన్‌లు మరియు ప్రతిస్పందించే UIలను సాధ్యం చేస్తుంది
- నెట్‌వర్క్ మరియు కంప్యూట్ వనరులను మరింత సమర్థవంతంగా ఉపయోగిస్తుంది

### ఉదాహరణ: ప్రస్తుత MCP మరియు సాధారణ HTTP స్ట్రీమింగ్

Python ఉదాహరణ ప్రస్తుత MCPను ఉపయోగిస్తుంది. కింది సంక్షిప్త Java WebFlux పోలిక
సాధారణ HTTPకు సంబంధించినది, **MCP అమలు కాదు**: దాని GET ఎండ్‌పాయింట్
డిస్కవరీ, టూల్స్ లేదా అభ్యర్థన మెటాడేటాను అమలు చేయదు. ప్రస్తుత MCPకు సంబంధించిన పూర్తి
Java అమలుల కోసం, ఉపయోగించండి [సర్వర్ మరియు క్లయింట్ గైడ్](solution/java/README.md),
ఇది ఒక `calculate` టూల్ కాల్ દરમિયાન ప్రోగ్రెస్‌ను నివేదిస్తుంది.

#### Python

**സర్వర్ (Python, అధికారిక MCP HTTP యాప్‌ను ఉపయోగించి):**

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

**క్లయింట్ (Python, అధికారిక MCP క్లయింట్‌ను ఉపయోగించి):**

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

పూర్తి టూల్ ఫలితాన్ని తిరిగి ఇవ్వడానికి ముందు సర్వర్ మూడు ప్రోగ్రెస్ నోటిఫికేషన్‌లను నివేదిస్తుంది.
SDK POST ప్రతిస్పందన స్ట్రీమ్‌ను నిర్వహించి, ప్రోగ్రెస్‌ను సంబంధిత కాల్‌తో అనుసంధానిస్తుంది.
దీనికి `requests` లేదా FastAPI డిపెండెన్సీ అవసరం లేదు.

#### Java

**సర్వర్ (Java, Spring Boot మరియు Server-Sent Eventsను ఉపయోగించి):**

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

**క్లయింట్ (Java, Spring WebFlux WebClientను ఉపయోగించి):**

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
- `ServerSentEvent` ఈవెంట్ రకాలతో నిర్మిత ఈవెంట్ స్ట్రీమింగ్‌ను అందిస్తుంది
- `WebClient` తో `bodyToFlux()` reactive స్ట్రీమింగ్ వినియోగాన్ని ప్రారంభిస్తుంది
- `delayElements()` ఈవెంట్‌ల మధ్య ప్రాసెసింగ్ సమయాన్ని అనుకరిస్తుంది
- ఈవెంట్‌లకు రకాలు ఉండవచ్చు (`info`, `result`) మెరుగైన క్లయింట్ నిర్వహణ కోసం

### పోలిక: సంప్రదాయ స్ట్రీమింగ్ వర్సెస్ MCP స్ట్రీమింగ్

"సంప్రదాయ" పద్ధతిలో స్ట్రీమింగ్ ఎలా పనిచేస్తుందో, MCPలో ఎలా పనిచేస్తుందో మధ్య తేడాలను ఇలా చూపవచ్చు:

| లక్షణం                | సంప్రదాయ HTTP స్ట్రీమింగ్         | MCP స్ట్రీమింగ్ (నోటిఫికేషన్‌లు)      |
|------------------------|-------------------------------|-------------------------------------|
| ప్రధాన ప్రతిస్పందన          | భాగాలుగా పంపబడుతుంది                       | చివరలో ఒకేసారి                      |
| ప్రోగ్రెస్ నవీకరణలు       | డేటా భాగాలుగా పంపబడతాయి           | నోటిఫికేషన్‌లుగా పంపబడతాయి               |
| క్లయింట్ అవసరాలు    | స్ట్రీమ్‌ను ప్రాసెస్ చేయాలి           | ప్రతి కాల్‌కు SDK ప్రోగ్రెస్ callback      |
| ఉపయోగ సందర్భం               | పెద్ద ఫైళ్లు, AI టోకెన్ స్ట్రీమ్‌లు | అభ్యర్థనకు పరిమితమైన ప్రోగ్రెస్             |

### సిఫార్సులు

Java `/calculate`
పోలిక వంటి సాధారణ HTTP ఎండ్‌పాయింట్‌ను, క్లయింట్ ఒప్పందం ఆధారంగా MCPతో పోల్చి ఎంచుకోండి. సాధారణ ఎండ్‌పాయింట్ అనుకూలమవవచ్చు
సరళమైన డేటా స్ట్రీమ్‌లకు; MCP ప్రోగ్రెస్ నోటిఫికేషన్‌లు, తుది ఫలితాన్ని వేరుగా ఉంచుతూ, ఎక్కువ సమయం పట్టే
టూల్ కాల్‌ల స్థితిని నివేదించడంలో సహాయపడతాయి.

## MCPలో స్ట్రీమింగ్

MCPలో తుది టూల్ ప్రతిస్పందన పూర్తి JSON-RPC ఫలితంగానే ఉంటుంది.
అభ్యర్థన నడుస్తున్నప్పుడు, దాని ప్రతిస్పందన స్ట్రీమ్‌లో
`notifications/progress` ఆ అభ్యర్థన ప్రోగ్రెస్ టోకెన్‌తో అనుసంధానమైన సందేశాలు ఉండవచ్చు.

### ఇది ఎలా పనిచేస్తుంది

ప్రధాన ఫలితం ఇప్పటికీ ఒకే ప్రతిస్పందనగా పంపబడుతుంది. అయితే, ప్రాసెసింగ్ సమయంలో నోటిఫికేషన్‌లను వేర్వేరు సందేశాలుగా పంపి, క్లయింట్‌ను నిజ సమయంలో నవీకరించవచ్చు. క్లయింట్ ఈ నోటిఫికేషన్‌లను నిర్వహించి చూపగలగాలి.

### అభ్యాసం: అభ్యర్థనకు పరిమితమైన ప్రోగ్రెస్‌ను స్వీకరించండి

ప్రారంభించండి [స్థానిక Python సర్వర్](./solution/python/README.md)ఈ క్లయింట్
రిపోజిటరీలోని `process_files` టూల్‌ను ఉపయోగిస్తుంది; ప్రస్తుత స్పెసిఫికేషన్‌కు బాహ్య
హోస్ట్ మద్దతు ఇస్తుందని ఊహించదు. డేటా loopback వెలుపలకు వెళ్లదు.

CPython 3.13.17తో, virtual environment సక్రియం చేసి, SDKను ఇన్‌స్టాల్ చేయండి:

```sh
python -m pip install "mcp==2.3.0"
```

దీనిని ఇలా సేవ్ చేయండి `progress_client.py` మరియు అమలు చేయండి `python progress_client.py`:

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

పెరుగుతూ వెళ్లే మూడు ప్రోగ్రెస్ నవీకరణలు, ఆపై పూర్తి ఫైల్ ఫలితం వస్తాయని ఆశించండి.
స్క్రిప్ట్ తనిఖీ చేసేది `is_error` ఎందుకంటే HTTP విజయవంతమైనా టూల్ విఫలం కావచ్చు.
ప్రోగ్రెస్ ఈ POST ప్రతిస్పందనకు చెందుతుంది; శాశ్వత ప్రోటోకాల్ సెషన్,
ప్రత్యేక GET స్ట్రీమ్ లేదా సెషన్ ఐడెంటిఫయర్ అవసరం లేదు.

## నోటిఫికేషన్ అంటే ఏమిటి?

మనం "నోటిఫికేషన్" అన్నాం; MCP సందర్భంలో దాని అర్థం ఏమిటి?

నోటిఫికేషన్ అనేది `id` లేని JSON-RPC సందేశం; దీనికి
ప్రతిస్పందన అందదు. MCP ప్రోగ్రెస్, రద్దు,
ఇతర ఏకదిశా ఈవెంట్‌ల కోసం నోటిఫికేషన్‌లను ఉపయోగిస్తుంది.

MCP `2026-07-28` కు ప్రారంభ హ్యాండ్‌షేక్ లేదా
`notifications/initialized`లేదు. ప్రతి ఆపరేషన్‌లో SDK అభ్యర్థన మెటాడేటాను విడిగా పంపుతుంది.
ప్రతి ఆపరేషన్‌లో.

JSON సందేశంగా నోటిఫికేషన్ ఇలా ఉంటుంది:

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

ప్రారంభించే అభ్యర్థన మెటాడేటాలో క్లయింట్ ప్రోగ్రెస్ టోకెన్‌ను అందిస్తుంది.
టోకెన్‌లను చేతితో రూపొందించకుండా SDK ప్రోగ్రెస్ callbackలను ఉపయోగించండి.
ప్రోగ్రెస్ అనేది out-of-band ఛానెల్ కాదు: అది క్రియాశీల అభ్యర్థనకు చెందుతుంది.
డయాగ్నస్టిక్స్ కోసం, పాతబడిన ప్రోటోకాల్ Logging ఫీచర్‌ను కాకుండా, stdioతో stderrను లేదా
OpenTelemetry వంటి నిర్మిత పరిశీలన సాధనాలను ఉపయోగించండి.

## MCPలో నోటిఫికేషన్‌లను అమలు చేయడం

MCPలో నోటిఫికేషన్‌లను అమలు చేయడానికి, నిజ-సమయ నవీకరణలను నిర్వహించేలా సర్వర్ మరియు క్లయింట్ రెండింటినీ సెటప్ చేయాలి. దీంతో ఎక్కువసేపు నడిచే కార్యకలాపాల సమయంలో మీ అప్లికేషన్ వినియోగదారులకు తక్షణ స్పందన అందించగలదు.

### సర్వర్ వైపు: నోటిఫికేషన్‌లు పంపడం

ముందుగా సర్వర్ వైపు చూద్దాం. MCPలో, అభ్యర్థనలను ప్రాసెస్ చేస్తున్నప్పుడు నోటిఫికేషన్‌లు పంపగల టూల్స్‌ను నిర్వచిస్తారు. సర్వర్ context objectను (సాధారణంగా `ctx`) క్లయింట్‌కు సందేశాలు పంపడానికి ఉపయోగిస్తుంది.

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

ఈ `process_files` టూల్ ఫైళ్లను ప్రాసెస్ చేస్తున్నప్పుడు ప్రోగ్రెస్‌ను నివేదిస్తుంది.
`ctx.report_progress(...)` పంపుతుంది `notifications/progress`; ఇది
పాత logging callbackను ఉపయోగించదు.

ప్రోగ్రెస్ కోసం HTTP response స్ట్రీమింగ్‌ను ప్రారంభంగానే ఉంచి, టూల్‌ను పిలిచేటప్పుడు
`progress_callback` ను అందించండి. రిపోజిటరీలోని సర్వర్ ఇలా నడుస్తుంది:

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

ఈ .NET ఉదాహరణలో, `ProcessFiles` టూల్‌కు ఈ `[McpServerTool]` అట్రిబ్యూట్‌ను జోడించి, ప్రతి ఫైల్‌ను ప్రాసెస్ చేస్తున్నప్పుడు క్లయింట్‌కు మూడు ప్రోగ్రెస్ నోటిఫికేషన్‌లు పంపుతుంది. SDK ఈ `IProgress<ProgressNotificationValue>` పారామీటర్‌ను స్వయంచాలకంగా జోడిస్తుంది (ఇది టూల్ ఇన్‌పుట్ స్కీమాలో కనిపించదు), మరియు ప్రతి `progress.Report(...)` కాల్ క్లయింట్‌కు ఒక `notifications/progress` సందేశాన్ని పంపుతుంది.

.NET MCP సర్వర్‌లో నోటిఫికేషన్‌లను ప్రారంభించడానికి, ఈ `ModelContextProtocol.AspNetCore` ప్యాకేజీ నుంచి Streamable HTTP ట్రాన్స్‌పోర్ట్‌ను ఉపయోగిస్తున్నారని నిర్ధారించుకోండి:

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

నోటిఫికేషన్‌లు వచ్చిన వెంటనే వాటిని ప్రాసెస్ చేసి చూపించడానికి క్లయింట్ ఒక message handlerను అమలు చేయాలి.

#### Python

లోని [అభ్యాస క్లయింట్](#exercise-consume-request-scoped-progress),
`show_progress` కాల్ ప్రోగ్రెస్‌ను నిర్వహిస్తుంది. స్పష్టమైన wire discovery ద్వారా
చేసే ముందు సర్వర్ సామర్థ్యాలు ఇన్‌స్టాల్ అవుతాయి `call_tool`; SDK నవీకరణలను
ప్రారంభించిన అభ్యర్థనతో అనుసంధానిస్తుంది.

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
handlerను `CallToolAsync`కు పంపుతుంది. SDK అభ్యర్థనకు ప్రోగ్రెస్ టోకెన్‌ను జతచేస్తుంది
మరియు సరిపోలే `notifications/progress` సందేశాలను ఆ handlerకు పంపిస్తుంది.
Callback షెడ్యూలింగ్ వల్ల అవుట్‌పుట్ కనిపించే సమయం మారవచ్చు. ఇతర నోటిఫికేషన్
రకాల కోసం, దీనితో handlerను నమోదు చేసుకోవచ్చు `client.RegisterNotificationHandler(...)`.

Streamable HTTP కోసం, response స్ట్రీమింగ్‌ను ప్రారంభంగానే ఉంచి, అభ్యర్థనపై ప్రోగ్రెస్
callbackను అందించండి. stdio కూడా నోటిఫికేషన్‌లకు మద్దతు ఇస్తుంది.

## ప్రోగ్రెస్ నోటిఫికేషన్‌లు మరియు సందర్భాలు

ఈ విభాగం MCPలో ప్రోగ్రెస్ నోటిఫికేషన్‌ల భావన, అవి ఎందుకు ముఖ్యమైనవి, Streamable HTTPను ఉపయోగించి వాటిని ఎలా అమలు చేయాలో వివరిస్తుంది. మీ అవగాహనను బలపరిచే ప్రాయోగిక అసైన్‌మెంట్ కూడా ఇందులో ఉంది.

ప్రోగ్రెస్ నోటిఫికేషన్‌లు అంటే ఎక్కువసేపు నడిచే కార్యకలాపాల సమయంలో సర్వర్ నుంచి క్లయింట్‌కు పంపే నిజ-సమయ సందేశాలు. మొత్తం ప్రక్రియ పూర్తయ్యేవరకు వేచి ఉండకుండా, సర్వర్ ప్రస్తుత స్థితి గురించి క్లయింట్‌కు ఎప్పటికప్పుడు తెలియజేస్తుంది. ఇది పారదర్శకతను, వినియోగదారు అనుభవాన్ని మెరుగుపరచడంతో పాటు, డీబగ్గింగ్‌ను సులభం చేస్తుంది.

**ఉదాహరణ:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### ప్రోగ్రెస్ నోటిఫికేషన్‌లను ఎలా అమలు చేయాలి

MCPలో ప్రోగ్రెస్ నోటిఫికేషన్‌లను ఇలా అమలు చేయవచ్చు:

- **సర్వర్‌లో:** ఉపయోగించండి `ctx.report_progress(progress, total, message)` గా
  ప్రతి అంశాన్ని ప్రాసెస్ చేసినప్పుడు, తుది ఫలితాన్ని తిరిగి ఇవ్వడానికి ముందు.
- **క్లయింట్‌లో:** నోటిఫికేషన్‌లు వచ్చిన వెంటనే వినే, చూపించే message handlerను అమలు చేయండి. ఈ handler నోటిఫికేషన్‌లను తుది ఫలితం నుంచి వేరు చేస్తుంది.

ఈ [అభ్యాసంలో](#exercise-consume-request-scoped-progress) పూర్తి
Python క్లయింట్, దాని సర్వర్‌కు లింక్ కూడా ఉన్నాయి.

## భద్రతా అంశాలు

ఏ సర్వర్‌ను అమలు చేసినా భద్రతకు అత్యంత ప్రాధాన్యత ఇవ్వాలి; ముఖ్యంగా MCPలో Streamable HTTP వంటి HTTP-ఆధారిత ట్రాన్స్‌పోర్ట్‌లను ఉపయోగిస్తున్నప్పుడు.

HTTP-ఆధారిత ట్రాన్స్‌పోర్ట్‌లతో MCP సర్వర్‌లను అమలు చేసేటప్పుడు, అనేక దాడి మార్గాలు మరియు రక్షణ విధానాలపై జాగ్రత్తగా దృష్టి పెట్టాల్సి ఉండటంతో భద్రత అత్యంత కీలకమవుతుంది.

### సారాంశం

HTTPపై MCP సర్వర్‌లను అందుబాటులో ఉంచినప్పుడు భద్రత అత్యంత కీలకం. Streamable HTTP కొత్త దాడి ఉపరితలాలను పరిచయం చేస్తుంది; దీనికి జాగ్రత్తగా కాన్ఫిగరేషన్ అవసరం.

భద్రతకు సంబంధించిన కొన్ని ముఖ్యమైన అంశాలు ఇవి:

- **Host మరియు Origin ధృవీకరణ**: HTTP hostను, అలాగే అవసరమైన `Origin`
  హెడర్‌ను ధృవీకరించి DNS rebinding నుంచి రక్షించడంలో సహాయపడండి.
  Origin తనిఖీలు ఆథెంటికేషన్ కావు; బ్రౌజర్ కాని క్లయింట్లు ఈ హెడర్‌ను వదిలేయవచ్చు.
- **Loopback బైండింగ్**: స్థానిక అభివృద్ధి కోసం, loopback చిరునామాకు బైండ్ చేయండి
  ఉదాహరణకు `127.0.0.1` పబ్లిక్ ఇంటర్‌ఫేస్‌కు బదులుగా.
- **ఆథెంటికేషన్**: ఆథెంటికేషన్‌ను అమలు చేయండి (උదా., API కీలు, OAuth) ప్రొడక్షన్ డిప్లాయ్‌మెంట్‌ల కోసం.
- **CORS**: Cross-Origin Resource Sharingను కాన్ఫిగర్ చేయండి (CORS) యాక్సెస్‌ను పరిమితం చేసే విధానాలు.
- **HTTPS**: ట్రాఫిక్‌ను ఎన్‌క్రిప్ట్ చేయడానికి ప్రొడక్షన్‌లో HTTPSను ఉపయోగించండి.

### ఉత్తమ పద్ధతులు

అదనంగా, మీ MCP స్ట్రీమింగ్ సర్వర్‌లో భద్రతను అమలు చేస్తున్నప్పుడు అనుసరించాల్సిన కొన్ని ఉత్తమ పద్ధతులు ఇవి:

- ధృవీకరించకుండా వచ్చే అభ్యర్థనలను ఎప్పుడూ నమ్మవద్దు.
- ఆధార వివరాలు లేదా సున్నితమైన ఇన్‌పుట్‌లను లాగ్ చేయకుండా యాక్సెస్, లోపాలను పర్యవేక్షించండి.
- భద్రతా లోపాలను సరిచేయడానికి డిపెండెన్సీలను క్రమం తప్పకుండా నవీకరించండి.

### సవాళ్లు

MCP స్ట్రీమింగ్ సర్వర్‌లలో భద్రతను అమలు చేస్తున్నప్పుడు మీరు కొన్ని సవాళ్లను ఎదుర్కొంటారు:

- భద్రత మరియు అభివృద్ధి సౌలభ్యం మధ్య సమతుల్యం సాధించడం
- వివిధ క్లయింట్ వాతావరణాలతో అనుకూలతను నిర్ధారించడం

## SSE నుంచి Streamable HTTPకు అప్‌గ్రేడ్ చేయడం

లెగసీ HTTP+SSE ట్రాన్స్‌పోర్ట్‌ను ఉపయోగించే అప్లికేషన్ల కోసం, Streamable
HTTP. Server-Sent Events (SSE) Streamable HTTPలో ప్రతిస్పందన ఫార్మాట్‌గా కొనసాగుతాయి.

### ఎందుకు అప్‌గ్రేడ్ చేయాలి?

రిమోట్ MCP సర్వర్ల కోసం ఆధునిక Streamable HTTPను ఉపయోగించండి. SSE ఇప్పటికీ
POST ప్రతిస్పందనలో ప్రోగ్రెస్‌ను ఎన్‌కోడ్ చేయగలదు; కానీ అది నిలిపివేసిన స్వతంత్ర
HTTP+SSE ట్రాన్స్‌పోర్ట్‌ను లేదా ప్రోటోకాల్ సెషన్‌ను కొనసాగించడానికి కారణం కాదు.

### మైగ్రేషన్ దశలు

HTTP+SSE నుంచి Streamable HTTPకు ఎలా మైగ్రేట్ చేయాలో ఇక్కడ ఉంది:

- **సర్వర్‌ను అప్‌డేట్ చేయండి** చెక్-ఇన్ చేసిన సొల్యూషన్‌లో చూపిన stateless HTTP యాప్‌కు మార్చండి.
- **క్లయింట్‌ను** వెర్షన్‌కు అనుగుణంగా `2026-07-28` సెట్ చేసి, వాస్తవ సామర్థ్యాలను స్పష్టంగా గుర్తించండి.
- **ప్రోగ్రెస్ కాల్‌బ్యాక్‌ను జోడించండి** ప్రతి ఎక్కువ సమయం పట్టే టూల్ కాల్‌కు.
- **వైర్ కాంట్రాక్ట్‌ను పరీక్షించండి**: రిక్వెస్ట్ మెటాడేటా, రూటింగ్ హెడర్‌లు, పూర్తి ఫలితాలు,
  మద్దతు లేని వెర్షన్ ఎర్రర్‌లు, Host/Origin తనిఖీలను.

### అనుకూలతను నిర్వహించడం

ఈ నమూనాలు లెగసీ నెగోషియేషన్‌ను నిశ్శబ్దంగా పాత విధానానికి తగ్గించకుండా తిరస్కరిస్తాయి.
క్లయింట్లు, సర్వర్‌లను ఒకేసారి మైగ్రేట్ చేయండి. ప్రత్యేకమైన ప్రొడక్షన్ అనుకూలత
ఎండ్‌పాయింట్ అవసరమైతే, దాన్ని వేరుచేసి, దాని రిటైర్మెంట్‌ను డాక్యుమెంట్ చేయండి; అది
ప్రస్తుత స్పెసిఫికేషన్ నమూనాల్లో భాగం కాదు.

### సవాళ్లు

మైగ్రేషన్ సమయంలో ఈ క్రింది సవాళ్లను పరిష్కరించండి:

- అన్ని క్లయింట్లను అప్‌డేట్ చేయడం
- నోటిఫికేషన్‌ల డెలివరీలోని తేడాలను నిర్వహించడం

### అసైన్‌మెంట్: మీ స్వంత స్ట్రీమింగ్ MCP యాప్‌ను రూపొందించండి

**సందర్భం:**
సర్వర్ అంశాల జాబితాను ప్రాసెస్ చేసి, ప్రాసెస్ చేసిన ప్రతి అంశానికి నోటిఫికేషన్ పంపే MCP సర్వర్, క్లయింట్‌ను రూపొందించండి (ఉదాహరణకు, ఫైళ్లు లేదా పత్రాలు) ప్రాసెస్ చేస్తుంది. ప్రతి నోటిఫికేషన్ వచ్చిన వెంటనే క్లయింట్ దాన్ని ప్రదర్శించాలి.

**దశలు:**

1. జాబితాను ప్రాసెస్ చేసి, ప్రతి అంశానికి నోటిఫికేషన్‌లు పంపే సర్వర్ టూల్‌ను అమలు చేయండి.
2. అప్‌డేట్‌లను ప్రదర్శించడానికి, ప్రతి కాల్‌కు ప్రత్యేకమైన ప్రోగ్రెస్ కాల్‌బ్యాక్ ఉన్న క్లయింట్‌ను అమలు చేయండి.
3. సర్వర్, క్లయింట్ రెండింటినీ నడిపి, నోటిఫికేషన్‌లను గమనించడం ద్వారా మీ అమలును పరీక్షించండి.

[సొల్యూషన్](./solution/README.md)

## సారాంశం

Streamable HTTP స్వతంత్ర రిక్వెస్ట్‌లను పంపుతుంది; రిక్వెస్ట్ నడుస్తున్నప్పుడు ప్రోగ్రెస్
నోటిఫికేషన్‌లను తిరిగి పంపగలదు. లోకల్ లూప్‌బ్యాక్ ఉదాహరణలను రిమోట్‌గా అమలు చేయడానికి ముందు
అదనపు భద్రతా నియంత్రణలు అవసరం.

## మీ అవగాహనను పరీక్షించుకోండి

రిక్వెస్ట్-స్కోప్‌కు సంబంధించిన ప్రోగ్రెస్ నోటిఫికేషన్‌లు ఎక్కడ వస్తాయి? వాటిని సృష్టించిన రిక్వెస్ట్‌కు సంబంధించిన ప్రతిస్పందన స్ట్రీమ్‌లో,
తుది ప్రతిస్పందనకు ముందు.

## మరింత చదవండి & తదుపరి ఏమిటి?

MCP స్ట్రీమింగ్‌లో మీ ప్రయాణాన్ని కొనసాగించి, మీ జ్ఞానాన్ని విస్తరించుకోవడానికి, మరింత అధునాతన అప్లికేషన్‌లను రూపొందించేందుకు ఈ విభాగంలో అదనపు వనరులు, సూచించిన తదుపరి దశలు ఉన్నాయి.

### మరింత చదవండి

- [Microsoft: .NETలో HTTP ప్రతిస్పందన స్ట్రీమ్‌లను చదవండి](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: Server-Sent Events (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: ASP.NET Coreలో CORS](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: స్ట్రీమింగ్ రిక్వెస్ట్‌లు](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### తర్వాత ఏమిటి?

- రియల్-టైమ్ అనలిటిక్స్, చాట్ లేదా సహకార ఎడిటింగ్ కోసం స్ట్రీమింగ్‌ను ఉపయోగించే మరింత అధునాతన MCP టూల్‌లను రూపొందించి చూడండి.
- ఫ్రంట్‌ఎండ్ ఫ్రేమ్‌వర్క్‌లతో MCP స్ట్రీమింగ్‌ను సమీకృతం చేసే మార్గాలను అన్వేషించండి (React, Vue మొదలైనవి) లైవ్ UI అప్‌డేట్‌ల కోసం.
- తదుపరి: [MCP Inspectorతో డీబగ్గింగ్](../13-mcp-inspector/README.md).
- ఐచ్ఛికం: [Microsoft Foundry Toolkitను ఉపయోగించండి](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->