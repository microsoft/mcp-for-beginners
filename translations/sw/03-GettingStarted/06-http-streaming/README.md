# HTTP Inayotiririka yenye Model Context Protocol (MCP)

Somo hili linalenga [vipimo vya MCP vya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Kiwango:** Mwanzo. **Makadirio ya muda:** dakika 45–90, bila kujumuisha usanidi.
**Sharti la awali:** [Usafirishaji wa stdio](../05-stdio-server/README.md) na
ufahamu wa msingi wa HTTP.

**Mfuatano wa masomo:** [Iliyotangulia: usafirishaji wa stdio](../05-stdio-server/README.md) |
[Inayofuata: MCP Inspector](../13-mcp-inspector/README.md).

Somo hili linatanguliza utiririshaji kwa kutumia Streamable HTTP. Mifano ya ndani hutumia
HTTP kwenye loopback; uwekaji wa mbali unahitaji HTTPS na uidhinishaji unaofaa
pamoja na vidhibiti vya mtandao. Utachunguza usafirishaji, arifa za maendeleo na
uhamishaji kutoka usafirishaji wa zamani wa HTTP+SSE.

## Utajifunza nini

- Chagua kati ya stdio na Streamable HTTP kwa ajili ya uwekaji.
- Eleza arifa za maendeleo zinazohusishwa na ombi.
- Tekeleza mfano wa HTTP wa ndani na utambue vidhibiti vinavyohitajika kwa uwekaji wa mbali.

> [!NOTE]
> Mifano ya suluhu iliyojumuishwa kwenye hazina inalenga **Vipimo vya MCP `2026-07-28`**.
> Maombi ya sasa ya Streamable HTTP yanajitosheleza
> maombi ya POST yenye `MCP-Protocol-Version` na `Mcp-Method` vichwa, pamoja na
> `Mcp-Name` inapohitajika. Tazama
> [Kilichobadilika katika MCP: Vipimo vya 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md)
> kabla ya kutumia mifano hii katika utekelezaji mpya.

## Mbinu za Usafirishaji na Utiririshaji katika MCP

Sehemu hii inachunguza mbinu mbalimbali za usafirishaji zinazopatikana katika MCP na jukumu lake katika kuwezesha utiririshaji kwa mawasiliano ya wakati halisi kati ya wateja na seva.

### Mbinu ya Usafirishaji ni Nini?

Mbinu ya usafirishaji hufafanua jinsi data inavyobadilishana kati ya mteja na seva. MCP hutumia aina nyingi za usafirishaji ili kukidhi mazingira na mahitaji tofauti:

- **stdio**: Ingizo sanifu/na matokeo, yanafaa kwa zana za ndani na za CLI. Ni rahisi lakini hayafai kwa wavuti au wingu.
- **HTTP+SSE**: Usafirishaji wa zamani wa mbali, ulioacha kutumika katika MCP `2025-03-26`
    na nafasi yake kuchukuliwa na Streamable HTTP. Usiutumie katika utekelezaji mpya.
- **Streamable HTTP**: Usafirishaji wa kisasa wa utiririshaji unaotumia HTTP, unaotumia arifa na kutoa uwezo bora wa kupanuka. Unapendekezwa kwa hali nyingi za uzalishaji na wingu.

### Jedwali la Ulinganisho

Tazama jedwali la ulinganisho hapa chini ili kuelewa tofauti kati ya mbinu hizi za usafirishaji:

| Usafirishaji | Hali | Arifa | Matumizi ya kawaida |
|---|---|---|---|
| stdio | Ya sasa | Ndiyo | Michakato midogo ya ndani |
| HTTP+SSE | Imeacha kutumika | Ndiyo | Utekelezaji wa zamani wa mbali |
| Streamable HTTP | Ya sasa | Ndiyo | Seva za mbali na za wingu |

> **Kidokezo:** Kuchagua usafirishaji unaofaa huathiri utendaji, uwezo wa kupanuka na matumizi ya mtumiaji. **Streamable HTTP** inapendekezwa kwa programu za kisasa, zinazoweza kupanuka na zilizo tayari kwa wingu.

Usafirishaji sanifu ni stdio na Streamable HTTP. HTTP+SSE huonekana katika
mifano ya zamani pekee.

## Utiririshaji: Dhana na Sababu

Kuelewa dhana na sababu za msingi za utiririshaji ni muhimu ili kutekeleza mifumo bora ya mawasiliano ya wakati halisi.

**Utiririshaji** ni mbinu katika upangaji programu za mtandao inayowezesha data kutumwa na kupokewa kwa vipande vidogo vinavyoweza kudhibitiwa au kama mfuatano wa matukio, badala ya kusubiri jibu lote liwe tayari. Hili ni muhimu hasa kwa:

- Faili au seti kubwa za data.
- Masasisho ya wakati halisi (kwa mfano, gumzo, pau za maendeleo).
- Mahesabu yanayochukua muda mrefu ambapo ungependa kumjulisha mtumiaji kinachoendelea.

Haya ndiyo mambo muhimu unayopaswa kujua kuhusu utiririshaji kwa muhtasari:

- Data hutolewa hatua kwa hatua, si yote kwa wakati mmoja.
- Mteja anaweza kuchakata data inapowasili.
- Hupunguza muda wa kusubiri unaohisiwa na kuboresha matumizi ya mtumiaji.

### Kwa nini utumie utiririshaji?

Sababu za kutumia utiririshaji ni hizi:

- Watumiaji hupata mrejesho mara moja, si mwishoni tu
- Huwezesha programu za wakati halisi na violesura vinavyoitikia
- Matumizi bora zaidi ya rasilimali za mtandao na kompyuta

### Mfano: utiririshaji wa sasa wa MCP na HTTP ya jumla

Mfano wa Python hutumia MCP ya sasa. Ulinganisho mfupi wa Java WebFlux
hapa chini ni HTTP ya jumla, **si utekelezaji wa MCP**: mwisho wake wa GET
hautekelezi ugunduzi, zana au metadata ya ombi. Kwa utekelezaji kamili wa sasa wa
MCP katika Java, tumia mwongozo wa [seva na mteja](solution/java/README.md),
ambao huripoti maendeleo wakati wa `calculate` uitaji wa zana.

#### Python

**Seva (Python, kwa kutumia programu rasmi ya MCP HTTP):**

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

**Mteja (Python, kwa kutumia mteja rasmi wa MCP):**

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

Seva hutuma arifa tatu za maendeleo kabla ya kurejesha matokeo kamili ya zana.
SDK hudhibiti mtiririko wa majibu ya POST na kuhusisha maendeleo
na utaratibu wa kuitisha wa callback. Hakuna utegemezi wa `requests` au FastAPI unaohitajika.

#### Java

**Seva (Java, kwa kutumia Spring Boot na Server-Sent Events):**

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

**Mteja (Java, kwa kutumia WebClient ya Spring WebFlux):**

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

**Maelezo ya Utekelezaji wa Java:**

- Hutumia rafu tendaji ya Spring Boot pamoja na `Flux` kwa utiririshaji
- `ServerSentEvent` hutoa utiririshaji wa matukio wenye muundo na aina za matukio
- `WebClient` kwa `bodyToFlux()` huwezesha utumiaji tendaji wa utiririshaji
- `delayElements()` huiga muda wa uchakataji kati ya matukio
- Matukio yanaweza kuwa na aina kama (`info`, `result`) ili kurahisisha ushughulikiaji wa mteja

### Ulinganisho: Utiririshaji wa Kawaida dhidi ya Utiririshaji wa MCP

Tofauti kati ya utiririshaji wa kawaida na ule wa MCP inaweza kuonyeshwa kama ifuatavyo:

| Kipengele                | Utiririshaji wa Kawaida wa HTTP         | Utiririshaji wa MCP (Arifa)      |
|------------------------|-------------------------------|-------------------------------------|
| Jibu kuu          | Limegawanywa vipande                       | Moja, mwishoni                      |
| Masasisho ya maendeleo       | Hutumwa kama vipande vya data           | Hutumwa kama arifa               |
| Mahitaji ya mteja    | Lazima uchakate mtiririko           | Callback ya maendeleo ya SDK kwa kila ombi      |
| Matumizi               | Faili kubwa, mitiririko ya tokeni za AI | Maendeleo yanayohusishwa na ombi             |

### Mapendekezo

Chagua kati ya mwisho wa HTTP wa jumla, kama ule wa `/calculate`
ulinganisho wa Java, na MCP kulingana na mkataba wa mteja. Mwisho wa jumla unaweza kufaa kwa
mitiririko rahisi ya data; arifa za maendeleo za MCP husaidia kuripoti hali ya
uitaji wa zana unaochukua muda mrefu huku matokeo ya mwisho yakibaki tofauti.

## Utiririshaji katika MCP

Katika MCP, jibu la mwisho la zana hubaki kuwa matokeo kamili ya JSON-RPC.
Ombi linapokuwa linaendelea, mtiririko wake wa majibu unaweza kubeba
`notifications/progress` ujumbe unaohusishwa na tokeni ya maendeleo ya ombi hilo.

### Jinsi inavyofanya kazi

Matokeo makuu bado hutumwa kama jibu moja. Hata hivyo, arifa zinaweza kutumwa kama ujumbe tofauti wakati wa uchakataji na hivyo kusasisha mteja kwa wakati halisi. Mteja lazima aweze kushughulikia na kuonyesha arifa hizi.

### Zoezi: tumia maendeleo yanayohusishwa na ombi

Anzisha [seva ya ndani ya Python](./solution/python/README.md). Mteja huyu
hutumia zana `process_files` iliyojumuishwa kwenye hazina badala ya kudhani kuwa huduma ya nje
iliyopangishwa inasaidia vipimo vya sasa. Hakuna data inayotoka kwenye loopback.

Ukiwa na CPython 3.13.17 na mazingira pepe yakiwa yamewashwa, sakinisha SDK:

```sh
python -m pip install "mcp==2.3.0"
```

Hifadhi hii kama `progress_client.py` na uiendeshe `python progress_client.py`:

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

Tarajia masasisho matatu ya maendeleo yanayoongezeka, yakifuatiwa na matokeo kamili ya faili.
Hati hukagua `is_error` kwa sababu zana inaweza kushindwa hata kama HTTP imefaulu.
Maendeleo ni sehemu ya jibu hili la POST; hakuna kipindi endelevu cha itifaki,
mtiririko wa GET wa kujitegemea au kitambulisho cha kipindi kinachohitajika.

## Arifa ni Nini?

Tumesema “Arifa”; hilo linamaanisha nini katika muktadha wa MCP?

Arifa ni ujumbe wa JSON-RPC ambao hauna `id` na hau
pokei jibu. MCP hutumia arifa kwa maendeleo, kughairi na
matukio mengine ya njia moja.

MCP `2026-07-28` haina mabadilishano ya awali ya uanzishaji wala
`notifications/initialized`. SDK hutuma metadata ya ombi kando
katika kila operesheni.

Arifa ya ujumbe wa JSON huonekana hivi:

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

Mteja huweka tokeni ya maendeleo kwenye metadata ya ombi linaloanzisha.
Tumia callback za maendeleo za SDK badala ya kuunda tokeni wewe mwenyewe.
Maendeleo si chaneli ya nje ya mtiririko: ni sehemu ya ombi linaloendelea.
Kwa uchunguzi, tumia stderr pamoja na stdio au ufuatiliaji wenye muundo kama
OpenTelemetry, si kipengele cha zamani cha Logging cha itifaki.

## Utekelezaji wa Arifa katika MCP

Ili kutekeleza arifa katika MCP, unahitaji kusanidi pande zote mbili za seva na mteja ili kushughulikia masasisho ya wakati halisi. Hili huwezesha programu yako kutoa mrejesho wa mara moja kwa watumiaji wakati wa operesheni zinazochukua muda mrefu.

### Upande wa seva: Kutuma Arifa

Tuanze na upande wa seva. Katika MCP, unafafanua zana zinazoweza kutuma arifa wakati wa kuchakata maombi. Seva hutumia kitu cha muktadha (kwa kawaida `ctx`) kutuma ujumbe kwa mteja.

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

Zana ya `process_files` huripoti maendeleo wakati wa kuchakata faili.
`ctx.report_progress(...)` hutuma `notifications/progress`; haitumii callback ya kumbukumbu ya matukio
iliyoacha kutumika.

Washa utiririshaji wa majibu ya HTTP ili kuwezesha maendeleo, na toa
`progress_callback` unapoiita zana. Seva iliyojumuishwa kwenye hazina huendeshwa hivi:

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

Katika mfano huu wa .NET, zana ya `ProcessFiles` imewekewa alama ya sifa ya `[McpServerTool]` na hutuma arifa tatu za maendeleo kwa mteja inapochakata kila faili. SDK huingiza kigezo cha `IProgress<ProgressNotificationValue>` moja kwa moja (hakionekani katika skima ya ingizo ya zana), na kila simu ya `progress.Report(...)` hutuma ujumbe wa `notifications/progress` kwa mteja.

Ili kuwezesha arifa katika seva yako ya MCP ya .NET, hakikisha unatumia usafirishaji wa Streamable HTTP kutoka kwenye kifurushi cha `ModelContextProtocol.AspNetCore` :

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

### Upande wa mteja: Kupokea Arifa

Mteja lazima atekeleze kishughulikiaji cha ujumbe ili kuchakata na kuonyesha arifa zinapowasili.

#### Python

Katika [mteja wa zoezi](#exercise-consume-request-scoped-progress),
`show_progress` hushughulikia maendeleo ya uitaji. Ugunduzi wa waya ulio wazi husakinisha
uwezo wa seva kabla ya `call_tool`; SDK huhusisha masasisho na
ombi linaloanzisha.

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

Katika mfano huu wa .NET, mteja hupitisha kishughulikiaji cha `IProgress<ProgressNotificationValue>`
kwa `CallToolAsync`. SDK huambatisha tokeni ya maendeleo kwenye ombi
na kuelekeza ujumbe wa `notifications/progress` unaolingana kwa kishughulikiaji hicho.
Upangaji wa callback unaweza kuathiri wakati matokeo yanapoonekana. Kwa aina nyingine za arifa,
unaweza kusajili kishughulikiaji kwa kutumia `client.RegisterNotificationHandler(...)`.

Kwa Streamable HTTP, acha utiririshaji wa majibu ukiwa umewashwa na utoe callback ya maendeleo
kwenye ombi. Stdio pia hutumia arifa.

## Arifa za Maendeleo na Matukio

Sehemu hii inaeleza dhana ya arifa za maendeleo katika MCP, umuhimu wake na jinsi ya kuzitekeleza kwa kutumia Streamable HTTP. Pia utapata zoezi la vitendo la kukazia uelewa wako.

Arifa za maendeleo ni ujumbe wa wakati halisi unaotumwa kutoka seva kwenda kwa mteja wakati wa operesheni zinazochukua muda mrefu. Badala ya kusubiri mchakato mzima ukamilike, seva humjulisha mteja hali ya sasa. Hili huboresha uwazi na matumizi ya mtumiaji, na kurahisisha utatuzi wa hitilafu.

**Mfano:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### Jinsi ya Kutekeleza Arifa za Maendeleo

Hivi ndivyo unavyoweza kutekeleza arifa za maendeleo katika MCP:

- **Kwenye seva:** Tumia `ctx.report_progress(progress, total, message)` wakati
  kila kipengee kinapochakatwa, kabla ya kurejesha matokeo ya mwisho.
- **Kwenye mteja:** Tekeleza kishughulikiaji cha ujumbe kinachosikiliza na kuonyesha arifa zinapowasili. Kishughulikiaji hiki hutofautisha arifa na matokeo ya mwisho.

Zoezi la [vitendo](#exercise-consume-request-scoped-progress) linajumuisha
mteja kamili wa Python na viungo vya kuelekea kwenye seva yake.

## Mazingatio ya Usalama

Usalama unapaswa kuwa kipaumbele cha juu wakati wa kutekeleza seva yoyote, hasa unapotumia usafirishaji unaotegemea HTTP kama Streamable HTTP katika MCP.

Unapotekeleza seva za MCP kwa usafirishaji unaotegemea HTTP, usalama huwa jambo muhimu sana linalohitaji uangalifu kuhusu njia nyingi za mashambulizi na mbinu za ulinzi.

### Muhtasari

Usalama ni muhimu unapoweka seva za MCP wazi kupitia HTTP. Streamable HTTP huleta maeneo mapya ya kushambuliwa na inahitaji usanidi makini.

Haya ni baadhi ya mambo muhimu ya kuzingatia kuhusu usalama:

- **Uthibitishaji wa Host na Origin**: Thibitisha host ya HTTP na kichwa chochote cha `Origin`
  kama inavyotakiwa na usafirishaji ili kusaidia kujilinda dhidi ya uelekezaji upya wa DNS.
  Ukaguzi wa Origin si uthibitishaji wa utambulisho; wateja wasio vivinjari wanaweza kuacha kichwa hicho.
- **Kufunga kwenye loopback**: Kwa uendelezaji wa ndani, funga kwenye anwani ya loopback
  kama vile `127.0.0.1` badala ya kiolesura cha umma.
- **Uthibitishaji wa utambulisho**: Tekeleza uthibitishaji wa utambulisho (kwa mfano, funguo za API, OAuth) kwa uwekaji wa uzalishaji.
- **CORS**: Sanidi Ushirikishanaji wa Rasilimali za Asili Tofauti (CORS) ili kuzuia ufikiaji.
- **HTTPS**: Tumia HTTPS katika uzalishaji ili kusimba trafiki kwa njia fiche.

### Mbinu Bora

Zaidi ya hayo, hizi ni baadhi ya mbinu bora za kufuata unapotekeleza usalama katika seva yako ya utiririshaji ya MCP:

- Usiamini kamwe maombi yanayoingia bila kuyathibitisha.
- Fuatilia ufikiaji na hitilafu bila kurekodi vitambulisho au ingizo nyeti.
- Sasisha utegemezi mara kwa mara ili kurekebisha udhaifu wa usalama.

### Changamoto

Ut kukumbana na changamoto kadhaa unapotekeleza usalama katika seva za utiririshaji za MCP:

- Kusawazisha usalama na urahisi wa uendelezaji
- Kuhakikisha ulinganifu na mazingira mbalimbali ya wateja

## Kuhama kutoka SSE kwenda Streamable HTTP

Kwa programu zinazotumia usafirishaji wa zamani wa HTTP+SSE, hamia kwenye Streamable
HTTP. Matukio Yanayotumwa na Seva (SSE) hubaki kuwa umbizo la majibu ndani ya Streamable HTTP.

### Kwa Nini Uboreshe?

Tumia Streamable HTTP ya kisasa kwa seva za MCP za mbali. SSE bado inaweza kusimba
arifa za maendeleo katika jibu la POST; hilo si sababu ya kuendelea kutumia usafirishaji wa HTTP+SSE wa pekee ulioacha kutumika
au kipindi cha itifaki.

### Hatua za Uhamishaji

Hivi ndivyo unavyoweza kuhamia kutoka HTTP+SSE hadi Streamable HTTP:

- **Sasisha seva** itumiwe programu ya HTTP isiyo na hali inayoonyeshwa katika suluhisho lililowekwa kwenye hazina.
- **Weka toleo la mteja** kuwa `2026-07-28` na ugundue uwezo halisi kwa uwazi.
- **Ambatisha kitendaji cha kuripoti maendeleo** kwa kila mwito wa zana unaochukua muda mrefu.
- **Jaribu mkataba wa mawasiliano**: metadata ya ombi, vichwa vya uelekezaji, matokeo kamili,
  hitilafu za toleo lisilotumika, na Host/ukaguzi wa Origin.

### Kudumisha Utangamano

Mifano hii hukataa mazungumzo ya zamani badala ya kushusha kiwango kimyakimya.
Hamisheni wateja na seva kwa pamoja. Ikiwa kituo tofauti cha uoanifu cha uzalishaji
kinahitajika, kitenganishe na uandike mipango ya kukiondoa; si sehemu
ya mifano hii inayofuata vipimo vya sasa.

### Changamoto

Hakikisha unashughulikia changamoto zifuatazo wakati wa uhamishaji:

- Kuhakikisha wateja wote wamesasishwa
- Kushughulikia tofauti katika uwasilishaji wa arifa

### Zoezi: Jenga Programu Yako Mwenyewe ya MCP ya Utiririshaji

**Hali:**
Jenga seva na mteja wa MCP ambapo seva huchakata orodha ya vipengee (kwa mfano, faili au hati) na kutuma arifa kwa kila kipengee kilichochakatwa. Mteja anapaswa kuonyesha kila arifa inapoingia.

**Hatua:**

1. Tekeleza zana ya seva inayochakata orodha na kutuma arifa kwa kila kipengee.
2. Tekeleza mteja mwenye kitendaji cha kuripoti maendeleo kwa kila mwito ili kuonyesha masasisho.
3. Jaribu utekelezaji wako kwa kuendesha seva na mteja, kisha uangalie arifa.

[Suluhisho](./solution/README.md)

## Muhtasari

Streamable HTTP hutuma maombi yanayojitosheleza na inaweza kurudisha arifa za maendeleo
wakati ombi linaendelea. Mifano ya loopback ya ndani inahitaji
vidhibiti vya ziada vya usalama kabla ya kutumwa kwa matumizi ya mbali.

## Jipime Uelewa Wako

Arifa za maendeleo zinazohusu ombi maalum hupokelewa wapi? Kwenye mtiririko wa majibu
wa ombi lililozizalisha, kabla ya jibu lake la mwisho.

## Usomaji Zaidi na Hatua Zinazofuata?

Ili kuendelea na safari yako ya utiririshaji wa MCP na kupanua maarifa yako, sehemu hii inatoa nyenzo za ziada na hatua zinazofuata zinazopendekezwa kwa ajili ya kujenga programu za hali ya juu zaidi.

### Usomaji Zaidi

- [Microsoft: Soma mitiririko ya majibu ya HTTP katika .NET](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: Matukio Yanayotumwa na Seva (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: CORS katika ASP.NET Core](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: Maombi ya Utiririshaji](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### Hatua Zinazofuata?

- Jaribu kujenga zana za MCP za hali ya juu zaidi zinazotumia utiririshaji kwa uchanganuzi wa wakati halisi, gumzo au uhariri shirikishi.
- Chunguza kuunganisha utiririshaji wa MCP na mifumo ya frontend (React, Vue, n.k.) kwa masasisho ya UI ya moja kwa moja.
- Inayofuata: [Utatuzi wa hitilafu kwa MCP Inspector](../13-mcp-inspector/README.md).
- Hiari: [Tumia Microsoft Foundry Toolkit](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->