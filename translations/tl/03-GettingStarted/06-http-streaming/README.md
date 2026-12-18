# Streamable HTTP gamit ang Model Context Protocol (MCP)

Nakatuon ang araling ito sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Antas:** Baguhan. **Tinatayang oras:** 45–90 minuto, hindi kasama ang pagse-set up.
**Kinakailangan:** [Ang stdio transport](../05-stdio-server/README.md) at
pangunahing kaalaman sa HTTP.

**Landas:** [Nakaraan: stdio transport](../05-stdio-server/README.md) |
[Susunod: MCP Inspector](../13-mcp-inspector/README.md).

Ipinapakilala sa araling ito ang streaming gamit ang Streamable HTTP. Ginagamit ng mga lokal na halimbawa ang
HTTP sa loopback; kailangan ng HTTPS at angkop na pahintulot para sa malayuang deployment,
pati na rin ng mga kontrol sa network. Tatalakayin mo ang mga transport, notification ng progreso, at
paglipat mula sa mas lumang HTTP+SSE transport.

## Mga matututuhan mo

- Pumili sa pagitan ng stdio at Streamable HTTP para sa isang deployment.
- Ipaliwanag ang mga notification ng progreso na saklaw ng isang request.
- Magpatakbo ng lokal na halimbawa ng HTTP at tukuyin ang mga kontrol na kailangan para sa malayuang deployment.

> [!NOTE]
> Nakatuon ang mga kasamang solusyon sa **MCP Specification `2026-07-28`**.
> Sarili nang kumpleto ang mga kasalukuyang request ng Streamable HTTP
> mga POST request na may `MCP-Protocol-Version` at `Mcp-Method` mga header, kasama ang
> `Mcp-Name` kung kinakailangan. Tingnan ang
> [Ano ang Nagbago sa MCP: Ang Specification noong 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md)
> bago gamitin ang mga halimbawang ito sa isang bagong implementasyon.

## Mga Mekanismo ng Transport at Streaming sa MCP

Tinutuklas ng seksiyong ito ang iba't ibang mekanismo ng transport na available sa MCP at ang papel ng mga ito sa pagpapagana ng streaming para sa real-time na komunikasyon sa pagitan ng mga client at server.

### Ano ang Mekanismo ng Transport?

Tinutukoy ng mekanismo ng transport kung paano nagpapalitan ng data ang client at server. Sinusuportahan ng MCP ang maraming uri ng transport para umangkop sa iba't ibang kapaligiran at pangangailangan:

- **stdio**: Karaniwang input/at output, na angkop para sa mga lokal na tool at tool na nakabatay sa CLI. Simple ito ngunit hindi angkop para sa web o cloud.
- **HTTP+SSE**: Ang legacy na malayuang transport, hindi na ginagamit sa MCP `2025-03-26`
    at pinalitan ng Streamable HTTP. Huwag itong gamitin sa mga bagong implementasyon.
- **Streamable HTTP**: Modernong streaming transport na nakabatay sa HTTP, sumusuporta sa mga notification at mas mahusay na scalability. Inirerekomenda para sa karamihan ng mga production at cloud na sitwasyon.

### Talahanayan ng Paghahambing

Tingnan ang talahanayan ng paghahambing sa ibaba upang maunawaan ang mga pagkakaiba ng mga mekanismo ng transport na ito:

| Transport | Katayuan | Mga notification | Karaniwang gamit |
|---|---|---|---|
| stdio | Kasalukuyan | Oo | Mga lokal na subprocess |
| HTTP+SSE | Hindi na ginagamit | Oo | Mga legacy na malayuang implementasyon |
| Streamable HTTP | Kasalukuyan | Oo | Mga malayuang server at cloud server |

> **Tip:** Nakaaapekto sa performance, scalability, at karanasan ng user ang pagpili ng tamang transport. **Streamable HTTP** ang inirerekomenda para sa mga moderno, scalable, at handa sa cloud na application.

Ang mga standard na transport ay stdio at Streamable HTTP. Lumilitaw lamang ang HTTP+SSE sa
mga mas lumang halimbawa.

## Streaming: Mga Konsepto at Dahilan

Mahalagang maunawaan ang mga pangunahing konsepto at dahilan sa likod ng streaming upang makapagpatupad ng mga epektibong sistema ng real-time na komunikasyon.

**Ang streaming** ay isang pamamaraan sa network programming na nagpapahintulot na maipadala at matanggap ang data nang paunti-unti, sa maliliit at napapangasiwaang bahagi o bilang sunod-sunod na event, sa halip na maghintay na maging handa ang buong tugon. Lalo itong kapaki-pakinabang para sa:

- Malalaking file o dataset.
- Mga real-time na update (hal., chat, mga progress bar).
- Mga pagkalkulang matagal matapos na nais mong ipaalam sa user ang progreso.

Narito ang mga dapat mong malaman tungkol sa streaming sa pangkalahatan:

- Unti-unting naihahatid ang data, hindi nang sabay-sabay.
- Maaaring iproseso ng client ang data habang dumarating ito.
- Binabawasan nito ang inaakalang pagkaantala at pinapahusay ang karanasan ng user.

### Bakit gagamit ng streaming?

Narito ang mga dahilan sa paggamit ng streaming:

- Agad na nakatatanggap ng feedback ang mga user, hindi lamang sa katapusan
- Nagbibigay-daan ito sa mga real-time na application at tumutugong UI
- Mas mahusay na paggamit ng mga resource sa network at pag-compute

### Halimbawa: kasalukuyang MCP at pangkalahatang HTTP streaming

Gumagamit ang halimbawa sa Python ng kasalukuyang MCP. Ang maikling paghahambing sa Java WebFlux
sa ibaba ay pangkalahatang HTTP, **hindi implementasyon ng MCP**: ang GET endpoint nito
ay hindi nagpapatupad ng discovery, mga tool, o metadata ng request. Para sa kumpletong kasalukuyang
mga implementasyon ng Java MCP, gamitin ang [gabay sa server at client](solution/java/README.md),
na nag-uulat ng progreso habang isinasagawa ang isang `calculate` tawag sa tool.

#### Python

**Server (Python, gamit ang opisyal na MCP HTTP app):**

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

**Client (Python, gamit ang opisyal na MCP client):**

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

Nag-uulat ang server ng tatlong notification ng progreso bago ibalik ang isang kumpletong
resulta ng tool. Pinamamahalaan ng SDK ang stream ng tugon ng POST at iniuugnay ang progreso
sa callback ng tawag. Hindi kailangan ang `requests` o dependency sa FastAPI.

#### Java

**Server (Java, gamit ang Spring Boot at Server-Sent Events):**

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

**Client (Java, gamit ang Spring WebFlux WebClient):**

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

**Mga Tala sa Implementasyon ng Java:**

- Gumagamit ng reactive stack ng Spring Boot kasama ang `Flux` para sa streaming
- `ServerSentEvent` nagbibigay ng nakaayos na streaming ng event gamit ang mga uri ng event
- `WebClient` na may `bodyToFlux()` nagpapagana ng paggamit ng reactive streaming
- `delayElements()` ginagaya ang oras ng pagproseso sa pagitan ng mga event
- Maaaring magkaroon ng mga uri ang mga event (`info`, `result`) para mas mahusay na mapangasiwaan ng client

### Paghahambing: Tradisyonal na Streaming kumpara sa MCP Streaming

Maipapakita ang mga pagkakaiba ng tradisyonal na paraan ng streaming at ng paraan nito sa MCP gaya ng sumusunod:

| Tampok                | Tradisyonal na HTTP Streaming         | MCP Streaming (Mga notification)      |
|------------------------|-------------------------------|-------------------------------------|
| Pangunahing tugon          | Hinahati sa mga bahagi                       | Isa lang, sa katapusan                      |
| Mga update sa progreso       | Ipinapadala bilang mga bahagi ng data           | Ipinapadala bilang mga notification               |
| Mga kinakailangan sa client    | Kailangang iproseso ang stream           | Callback ng progreso ng SDK para sa bawat tawag      |
| Gamit               | Malalaking file, stream ng mga AI token | Progreso na saklaw ng request             |

### Mga rekomendasyon

Pumili ng pangkalahatang HTTP endpoint, gaya ng Java `/calculate`
na paghahambing, o MCP batay sa kontrata ng client. Maaaring angkop ang pangkalahatang endpoint para sa
mga simpleng data stream; nakatutulong ang mga notification ng progreso ng MCP sa pag-uulat ng katayuan ng
matatagal na tawag sa tool habang hiwalay na pinananatili ang huling resulta.

## Streaming sa MCP

Sa MCP, nananatiling kumpletong resulta ng JSON-RPC ang huling tugon ng tool.
Habang isinasagawa ang isang request, maaaring maglaman ang stream ng tugon nito ng
`notifications/progress` mga mensaheng iniuugnay sa token ng progreso ng request na iyon.

### Paano ito gumagana

Ipinapadala pa rin ang pangunahing resulta bilang iisang tugon. Gayunpaman, maaaring magpadala ng magkakahiwalay na mensahe ng mga notification habang nagpoproseso upang ma-update ang client nang real time. Dapat kayang pangasiwaan at ipakita ng client ang mga notification na ito.

### Pagsasanay: gumamit ng progreso na saklaw ng request

Simulan ang [lokal na Python server](./solution/python/README.md). Ginagamit ng client na ito ang
kasamang `process_files` tool sa halip na ipagpalagay na sinusuportahan ng panlabas na
naka-host na serbisyo ang kasalukuyang specification. Walang data na lumalabas sa loopback.

Kapag aktibo na ang virtual environment gamit ang CPython 3.13.17, i-install ang SDK:

```sh
python -m pip install "mcp==2.3.0"
```

I-save ito bilang `progress_client.py` at patakbuhin `python progress_client.py`:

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

Asahan ang tatlong sunod-sunod na tumataas na update ng progreso, na susundan ng kumpletong resulta ng file.
Sinusuri ng script ang `is_error` dahil maaaring pumalya ang isang tool kahit matagumpay ang HTTP.
Bahagi ng tugon ng POST na ito ang progreso; hindi kailangan ang persistent na protocol session,
hiwalay na GET stream, o session identifier.

## Ano ang Notification?

Sinabi nating “Notification”; ano ang ibig sabihin nito sa konteksto ng MCP?

Ang notification ay isang mensaheng JSON-RPC na walang `id` at hindi
tumatanggap ng tugon. Gumagamit ang MCP ng mga notification para sa progreso, pagkansela, at
iba pang event na iisang direksiyon lamang.

Walang `2026-07-28` MCP na initialization handshake o
`notifications/initialized`. Hiwalay na ipinapadala ng SDK ang metadata ng request
sa bawat operasyon.

Ganito ang hitsura ng notification bilang JSON message:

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

Ibinibigay ng client ang progress token sa metadata ng paunang request.
Gumamit ng mga callback ng progreso ng SDK sa halip na manu-manong gumawa ng mga token.
Hindi out-of-band na channel ang progreso: bahagi ito ng aktibong request.
Para sa diagnostics, gamitin ang stderr sa stdio o structured observability gaya ng
OpenTelemetry, hindi ang hindi na ginagamit na feature na protocol Logging.

## Pagpapatupad ng mga Notification sa MCP

Para magpatupad ng mga notification sa MCP, kailangan mong i-set up ang panig ng server at client upang mapangasiwaan ang mga real-time na update. Nagbibigay-daan ito sa application mong magbigay ng agarang feedback sa mga user habang isinasagawa ang matatagal na operasyon.

### Panig ng server: Pagpapadala ng mga Notification

Magsimula tayo sa panig ng server. Sa MCP, tumutukoy ka ng mga tool na maaaring magpadala ng mga notification habang pinoproseso ang mga request. Ginagamit ng server ang context object (karaniwan ay `ctx`) upang magpadala ng mga mensahe sa client.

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

Iniuulat ng `process_files` tool ang progreso habang pinoproseso ang mga file.
`ctx.report_progress(...)` nagpapadala ng `notifications/progress`; hindi nito ginagamit ang
hindi na ginagamit na logging callback.

Panatilihing naka-enable ang streaming ng tugon ng HTTP para sa progreso, at magbigay ng
`progress_callback` kapag tinawag ang tool. Ganito pinapatakbo ang kasamang server:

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

Sa halimbawang ito sa .NET, minamarkahan ang `ProcessFiles` tool gamit ang `[McpServerTool]` attribute at nagpapadala ito ng tatlong notification ng progreso sa client habang pinoproseso ang bawat file. Awtomatikong ini-inject ng SDK ang parameter na `IProgress<ProgressNotificationValue>` ito (hindi ito lumalabas sa schema ng input ng tool), at nagpapadala sa client ng mensaheng `progress.Report(...)` bawat tawag sa `notifications/progress` .

Para mapagana ang mga notification sa .NET MCP server mo, tiyaking ginagamit mo ang Streamable HTTP transport mula sa `ModelContextProtocol.AspNetCore` package:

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

### Panig ng client: Pagtanggap ng mga Notification

Dapat magpatupad ang client ng message handler upang maproseso at maipakita ang mga notification pagdating ng mga ito.

#### Python

Sa [client ng pagsasanay](#exercise-consume-request-scoped-progress),
`show_progress` pinangangasiwaan ang progreso ng tawag. Ini-install ng tahasang wire discovery ang
mga kakayahan ng server bago ang `call_tool`; iniuugnay ng SDK ang mga update sa
paunang request.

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

Sa halimbawang ito sa .NET, nagpapasa ang client ng `IProgress<ProgressNotificationValue>`
handler sa `CallToolAsync`. Naglalakip ang SDK ng progress token sa request
at niruruta ang mga katugmang mensaheng `notifications/progress` sa handler na iyon.
Maaaring makaapekto ang pag-iiskedyul ng callback sa kung kailan lalabas ang output. Para sa iba pang uri ng notification,
maaari kang magrehistro ng handler gamit ang `client.RegisterNotificationHandler(...)`.

Para sa Streamable HTTP, panatilihing naka-enable ang streaming ng tugon at magbigay ng callback ng progreso
sa request. Sinusuportahan din ng Stdio ang mga notification.

## Mga Notification ng Progreso at mga Sitwasyon

Ipinapaliwanag sa seksiyong ito ang konsepto ng mga notification ng progreso sa MCP, kung bakit mahalaga ang mga ito, at kung paano ipatupad ang mga ito gamit ang Streamable HTTP. Makakakita ka rin ng praktikal na takdang-aralin para mapagtibay ang iyong natutuhan.

Ang mga notification ng progreso ay mga real-time na mensaheng ipinapadala ng server sa client habang isinasagawa ang matatagal na operasyon. Sa halip na hintaying matapos ang buong proseso, patuloy na ina-update ng server ang client tungkol sa kasalukuyang katayuan. Pinahuhusay nito ang pagiging malinaw at karanasan ng user, at pinadadali ang pag-debug.

**Halimbawa:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### Paano Magpatupad ng mga Notification ng Progreso

Narito kung paano ka makapagpapatupad ng mga notification ng progreso sa MCP:

- **Sa server:** Gamitin ang `ctx.report_progress(progress, total, message)` habang
  pinoproseso ang bawat item, bago ibalik ang huling resulta.
- **Sa client:** Magpatupad ng message handler na nakikinig at nagpapakita ng mga notification pagdating ng mga ito. Tinutukoy ng handler na ito ang pagkakaiba ng mga notification at ng huling resulta.

Kasama sa [pagsasanay](#exercise-consume-request-scoped-progress) ang isang kumpletong
Python client at mga link papunta sa server nito.

## Mga Pagsasaalang-alang sa Seguridad

Dapat maging pangunahing prayoridad ang seguridad kapag nagpapatupad ng anumang server, lalo na kapag gumagamit ng mga transport na nakabatay sa HTTP gaya ng Streamable HTTP sa MCP.

Kapag nagpapatupad ng mga MCP server gamit ang mga transport na nakabatay sa HTTP, napakahalaga ng seguridad at kailangan ang maingat na pagsasaalang-alang sa iba't ibang vector ng pag-atake at mekanismo ng proteksiyon.

### Pangkalahatang-ideya

Napakahalaga ng seguridad kapag inilalantad ang mga MCP server sa HTTP. Nagpapasok ang Streamable HTTP ng mga bagong attack surface at nangangailangan ng maingat na configuration.

Narito ang ilang mahahalagang pagsasaalang-alang sa seguridad:

- **Pagpapatunay sa Host at Origin**: Patunayan ang HTTP host at anumang `Origin`
  header ayon sa hinihingi ng transport upang makatulong na makaiwas sa DNS rebinding.
  Hindi katumbas ng authentication ang mga pagsusuri sa Origin; maaaring hindi ipadala ng mga client na hindi browser ang header.
- **Pag-bind sa loopback**: Para sa lokal na development, mag-bind sa isang loopback address
  gaya ng `127.0.0.1` sa halip na sa pampublikong interface.
- **Authentication**: Magpatupad ng authentication (hal., mga API key, OAuth) para sa mga production deployment.
- **CORS**: I-configure ang Cross-Origin Resource Sharing (CORS) mga patakaran upang limitahan ang access.
- **HTTPS**: Gumamit ng HTTPS sa production upang i-encrypt ang trapiko.

### Mga Pinakamahusay na Kasanayan

Dagdag pa rito, narito ang ilang pinakamahusay na kasanayang dapat sundin kapag nagpapatupad ng seguridad sa MCP streaming server mo:

- Huwag kailanman magtiwala sa mga papasok na request nang hindi muna bineberipika ang mga ito.
- Subaybayan ang access at mga error nang hindi nagla-log ng mga kredensiyal o sensitibong input.
- Regular na i-update ang mga dependency upang maitama ang mga kahinaan sa seguridad.

### Mga Hamon

Makakaharap ka ng ilang hamon sa pagpapatupad ng seguridad sa mga MCP streaming server:

- Pagbabalanse sa seguridad at kadalian ng development
- Pagtitiyak ng pagiging tugma sa iba't ibang kapaligiran ng client

## Pag-upgrade mula SSE patungo sa Streamable HTTP

Para sa mga application na gumagamit ng legacy na HTTP+SSE transport, lumipat sa Streamable
HTTP. Server-Sent Events (SSE) ay nananatiling format ng tugon sa loob ng Streamable HTTP.

### Bakit Mag-upgrade?

Gumamit ng makabagong Streamable HTTP para sa mga remote MCP server. Maaari pa ring mag-encode ang SSE ng
pag-usad sa isang POST response; hindi ito dahilan para panatilihin ang hindi na ginagamit na
standalone na HTTP+SSE transport o isang protocol session.

### Mga Hakbang sa Paglipat

Narito kung paano lumipat mula HTTP+SSE patungo sa Streamable HTTP:

- **I-update ang server** gamit ang stateless na HTTP app na ipinapakita sa naka-check-in na solusyon.
- **I-pin ang client** sa `2026-07-28` at tahasang tuklasin ang mga aktuwal na kakayahan.
- **Mag-attach ng progress callback** sa bawat matagal na tool call.
- **Subukan ang wire contract**: metadata ng request, mga routing header, kumpletong resulta,
  mga error sa hindi sinusuportahang bersyon, at mga pagsusuri sa Host/at Origin.

### Pagpapanatili ng Compatibility

Tinatanggihan ng mga halimbawang ito ang legacy na negosasyon sa halip na tahimik na mag-downgrade.
Ilipat nang sabay ang mga client at server. Kung kailangan ng hiwalay na production compatibility
endpoint, ihiwalay ito at idokumento kung kailan ito ititigil; hindi ito bahagi
ng mga halimbawang sumusunod sa kasalukuyang espesipikasyon.

### Mga Hamon

Tiyaking matutugunan mo ang mga sumusunod na hamon habang naglilipat:

- Tiyaking na-update ang lahat ng client
- Pangasiwaan ang mga pagkakaiba sa paghahatid ng notification

### Takdang-aralin: Bumuo ng Sarili Mong Streaming MCP App

**Sitwasyon:**
Bumuo ng MCP server at client kung saan pinoproseso ng server ang isang listahan ng mga item (hal., mga file o dokumento) at nagpapadala ng notification para sa bawat naprosesong item. Dapat ipakita ng client ang bawat notification pagdating nito.

**Mga Hakbang:**

1. Magpatupad ng server tool na nagpoproseso ng listahan at nagpapadala ng mga notification para sa bawat item.
2. Magpatupad ng client na may progress callback para sa bawat call upang ipakita ang mga update.
3. Subukan ang iyong implementasyon sa pamamagitan ng pagpapatakbo sa server at client, at obserbahan ang mga notification.

[Solusyon](./solution/README.md)

## Buod

Nagpapadala ang Streamable HTTP ng mga self-contained na request at maaaring magbalik ng mga progress
notification habang pinoproseso ang isang request. Nangangailangan ang mga lokal na loopback na halimbawa ng
karagdagang mga kontrol sa seguridad bago i-deploy nang remote.

## Suriin ang Iyong Pag-unawa

Saan dumarating ang mga progress notification na saklaw ng request? Sa response stream
para sa request na nagbunga ng mga ito, bago ang huling response nito.

## Karagdagang Babasahin at Susunod na Gagawin

Para ipagpatuloy ang iyong pag-aaral tungkol sa MCP streaming at palawakin ang iyong kaalaman, naglalaan ang seksiyong ito ng mga karagdagang mapagkukunan at mungkahing susunod na hakbang sa pagbuo ng mas advanced na mga application.

### Karagdagang Babasahin

- [Microsoft: Basahin ang mga HTTP response stream sa .NET](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: Mga Server-Sent Event (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: CORS sa ASP.NET Core](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: Mga Streaming Request](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### Ano ang Susunod?

- Subukang bumuo ng mas advanced na mga MCP tool na gumagamit ng streaming para sa real-time na analytics, chat, o collaborative editing.
- Siyasatin ang pagsasama ng MCP streaming sa mga frontend framework (React, Vue, atbp.) para sa mga live na update sa UI.
- Susunod: [Pag-debug gamit ang MCP Inspector](../13-mcp-inspector/README.md).
- Opsyonal: [Gamitin ang Microsoft Foundry Toolkit](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->