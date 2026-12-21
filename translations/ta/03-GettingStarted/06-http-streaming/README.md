# Model Context Protocol உடன் Streamable HTTP (MCP)

இந்தப் பாடம் இலக்காகக் கொண்டது [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**நிலை:** தொடக்கநிலை. **திட்டமிடப்பட்ட நேரம்:** அமைப்பைத் தவிர்த்து 45–90 நிமிடங்கள்.
**முன்தேவைகள்:** [stdio போக்குவரத்து](../05-stdio-server/README.md) மற்றும்
HTTP பற்றிய அடிப்படை அறிமுகம்.

**பயணப் பாதை:** [முந்தையது: stdio போக்குவரத்து](../05-stdio-server/README.md) |
[அடுத்தது: MCP Inspector](../13-mcp-inspector/README.md).

இந்தப் பாடம் Streamable HTTP மூலம் ஸ்ட்ரீமிங்கை அறிமுகப்படுத்துகிறது. உள்ளூர் எடுத்துக்காட்டுகள் பயன்படுத்துவது
loopback-இல் HTTP; தொலைநிலைப் பயன்பாட்டுக்கு HTTPS மற்றும் பொருத்தமான அங்கீகாரமும்
நெட்வொர்க் கட்டுப்பாடுகளும் தேவை. போக்குவரத்துகள், முன்னேற்ற அறிவிப்புகள் மற்றும்
பழைய HTTP+SSE போக்குவரத்திலிருந்து இடம்பெயர்தல் ஆகியவற்றை ஆராய்வீர்கள்.

## நீங்கள் கற்றுக்கொள்வது

- பயன்பாட்டுக்காக stdio மற்றும் Streamable HTTP ஆகியவற்றுக்கு இடையே தேர்வு செய்யுங்கள்.
- கோரிக்கை வரம்புக்குட்பட்ட முன்னேற்ற அறிவிப்புகளை விளக்குங்கள்.
- உள்ளூர் HTTP எடுத்துக்காட்டை இயக்கி, தொலைநிலைப் பயன்பாட்டுக்குத் தேவையான கட்டுப்பாடுகளைக் கண்டறியுங்கள்.

> [!NOTE]
> சேர்க்கப்பட்டுள்ள தீர்வுகள் இலக்காகக் கொண்டவை **MCP Specification `2026-07-28`**.
> தற்போதைய Streamable HTTP கோரிக்கைகள் தன்னிறைவானவை
> POST கோரிக்கைகள்; அவற்றில் `MCP-Protocol-Version` மற்றும் `Mcp-Method` தலைப்புகள் உள்ளன; மேலும்
> `Mcp-Name` தேவைப்படும் இடங்களில். இதைப் பார்க்கவும்
> [MCP-இல் என்ன மாறியுள்ளது: 2026-07-28 Specification](../../01-CoreConcepts/mcp-2026-07-28.md)
> இந்த எடுத்துக்காட்டுகளைப் புதிய செயலாக்கத்தில் பயன்படுத்துவதற்கு முன்.

## MCP-இல் போக்குவரத்து வழிமுறைகளும் ஸ்ட்ரீமிங்கும்

இந்தப் பிரிவு, கிளையன்ட்களுக்கும் சேவையகங்களுக்கும் இடையிலான நிகழ்நேரத் தொடர்பில் ஸ்ட்ரீமிங் திறன்களைச் செயல்படுத்த உதவும் வெவ்வேறு போக்குவரத்து வழிமுறைகளையும் அவற்றின் பங்கையும் ஆராய்கிறது.

### போக்குவரத்து வழிமுறை என்றால் என்ன?

கிளையன்டுக்கும் சேவையகத்துக்கும் இடையே தரவு எவ்வாறு பரிமாறப்படுகிறது என்பதைப் போக்குவரத்து வழிமுறை வரையறுக்கிறது. வெவ்வேறு சூழல்களுக்கும் தேவைகளுக்கும் ஏற்றவாறு MCP பல போக்குவரத்து வகைகளை ஆதரிக்கிறது:

- **stdio**: தரநிலை உள்ளீடு/வெளியீடு; உள்ளூர் மற்றும் CLI அடிப்படையிலான கருவிகளுக்கு ஏற்றது. எளிமையானது, ஆனால் வலை அல்லது கிளவுடுக்கு ஏற்றதல்ல.
- **HTTP+SSE**: பழைய தொலைநிலைப் போக்குவரத்து; MCP-இல் நீக்கப்படுவதாக அறிவிக்கப்பட்டது `2025-03-26`
    மேலும் Streamable HTTP-ஆல் மாற்றப்பட்டது. புதிய செயலாக்கங்களுக்கு இதைப் பயன்படுத்த வேண்டாம்.
- **Streamable HTTP**: அறிவிப்புகளையும் மேம்பட்ட அளவிடுதிறனையும் ஆதரிக்கும் நவீன HTTP அடிப்படையிலான ஸ்ட்ரீமிங் போக்குவரத்து. பெரும்பாலான உற்பத்தி மற்றும் கிளவுட் சூழல்களுக்கு இது பரிந்துரைக்கப்படுகிறது.

### ஒப்பீட்டு அட்டவணை

இந்தப் போக்குவரத்து வழிமுறைகளுக்கு இடையிலான வேறுபாடுகளைப் புரிந்துகொள்ள கீழுள்ள ஒப்பீட்டு அட்டவணையைப் பாருங்கள்:

| போக்குவரத்து | நிலை | அறிவிப்புகள் | வழக்கமான பயன்பாடு |
|---|---|---|---|
| stdio | தற்போதையது | ஆம் | உள்ளூர் துணைச் செயல்முறைகள் |
| HTTP+SSE | நீக்கப்படுவதாக அறிவிக்கப்பட்டது | ஆம் | பழைய தொலைநிலைச் செயலாக்கங்கள் |
| Streamable HTTP | தற்போதையது | ஆம் | தொலைநிலை மற்றும் கிளவுட் சேவையகங்கள் |

> **குறிப்பு:** சரியான போக்குவரத்தைத் தேர்ந்தெடுப்பது செயல்திறன், அளவிடுதிறன் மற்றும் பயனர் அனுபவத்தைப் பாதிக்கிறது. **Streamable HTTP** நவீன, அளவிடக்கூடிய, கிளவுடுக்குத் தயாரான பயன்பாடுகளுக்குப் பரிந்துரைக்கப்படுகிறது.

தரநிலைப் போக்குவரத்துகள் stdio மற்றும் Streamable HTTP ஆகும். HTTP+SSE இடம்பெறுவது
பழைய எடுத்துக்காட்டுகளில் மட்டுமே.

## ஸ்ட்ரீமிங்: கருத்துகளும் நோக்கமும்

பயனுள்ள நிகழ்நேரத் தொடர்பு அமைப்புகளைச் செயல்படுத்த, ஸ்ட்ரீமிங்கின் அடிப்படைக் கருத்துகளையும் நோக்கங்களையும் புரிந்துகொள்வது அவசியம்.

**ஸ்ட்ரீமிங்** என்பது நெட்வொர்க் நிரலாக்கத்தில், முழுப் பதிலும் தயாராகும் வரை காத்திருக்காமல், தரவைச் சிறிய, கையாளக்கூடிய பகுதிகளாகவோ அல்லது நிகழ்வுகளின் தொடராகவோ அனுப்பவும் பெறவும் உதவும் நுட்பமாகும். இது குறிப்பாகப் பயன்படுவது:

- பெரிய கோப்புகள் அல்லது தரவுத்தொகுப்புகள்.
- நிகழ்நேரப் புதுப்பிப்புகள் (எ.கா., அரட்டை, முன்னேற்றப் பட்டைகள்).
- பயனருக்குத் தொடர்ந்து தகவல் அளிக்க விரும்பும் நீண்டநேரக் கணக்கீடுகள்.

உயர்நிலையில் ஸ்ட்ரீமிங் பற்றி நீங்கள் அறிந்திருக்க வேண்டியவை:

- தரவு அனைத்தும் ஒரே நேரத்தில் அல்லாமல் படிப்படியாக வழங்கப்படுகிறது.
- தரவு வந்துகொண்டிருக்கும்போதே கிளையன்ட் அதைச் செயலாக்கலாம்.
- உணரப்படும் தாமதத்தைக் குறைத்து பயனர் அனுபவத்தை மேம்படுத்துகிறது.

### ஸ்ட்ரீமிங்கை ஏன் பயன்படுத்த வேண்டும்?

ஸ்ட்ரீமிங்கைப் பயன்படுத்துவதற்கான காரணங்கள் பின்வருமாறு:

- இறுதியில் மட்டும் அல்லாமல், பயனர்கள் உடனடியாகப் பின்னூட்டம் பெறுகிறார்கள்
- நிகழ்நேரப் பயன்பாடுகளையும் பதிலளிக்கக்கூடிய UI-களையும் சாத்தியமாக்குகிறது
- நெட்வொர்க் மற்றும் கணினி வளங்களை மேலும் திறமையாகப் பயன்படுத்துகிறது

### எடுத்துக்காட்டு: தற்போதைய MCP மற்றும் பொதுவான HTTP ஸ்ட்ரீமிங்

Python எடுத்துக்காட்டு தற்போதைய MCP-ஐப் பயன்படுத்துகிறது. கீழுள்ள சுருக்கமான Java WebFlux ஒப்பீடு
பொதுவான HTTP ஆகும்; **MCP செயலாக்கம் அல்ல**: அதன் GET முடிவுப்புள்ளி
கண்டறிதல், கருவிகள் அல்லது கோரிக்கை மெட்டாடேட்டாவைச் செயல்படுத்தாது. முழுமையான தற்போதைய
Java MCP செயலாக்கங்களுக்கு, இதைப் பயன்படுத்தவும் [சேவையக மற்றும் கிளையன்ட் வழிகாட்டி](solution/java/README.md),
இது ஒரு கருவி அழைப்பின்போது முன்னேற்றத்தைப் புகாரளிக்கிறது `calculate` .

#### Python

**சேவையகம் (Python; அதிகாரப்பூர்வ MCP HTTP செயலியைப் பயன்படுத்துகிறது):**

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

**கிளையன்ட் (Python; அதிகாரப்பூர்வ MCP கிளையன்டைப் பயன்படுத்துகிறது):**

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

ஒரு முழுமையான கருவி முடிவைத் திருப்புவதற்கு முன், சேவையகம் மூன்று முன்னேற்ற அறிவிப்புகளைப் புகாரளிக்கிறது.
SDK, POST பதில் ஸ்ட்ரீமை நிர்வகித்து, முன்னேற்றத்தை அதற்குரிய
அழைப்பின் callback-உடன் இணைக்கிறது. இதற்கு `requests` அல்லது FastAPI சார்பு தேவையில்லை.

#### Java

**சேவையகம் (Java; Spring Boot மற்றும் Server-Sent Events-ஐப் பயன்படுத்துகிறது):**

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

**கிளையன்ட் (Java; Spring WebFlux WebClient-ஐப் பயன்படுத்துகிறது):**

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

**Java செயலாக்கக் குறிப்புகள்:**

- Spring Boot-இன் reactive stack-ஐப் பயன்படுத்துகிறது; ஸ்ட்ரீமிங்கிற்கு `Flux` உடன்
- `ServerSentEvent` நிகழ்வு வகைகளுடன் கட்டமைக்கப்பட்ட நிகழ்வு ஸ்ட்ரீமிங்கை வழங்குகிறது
- `WebClient` உடன் `bodyToFlux()` reactive ஸ்ட்ரீமிங் நுகர்வைச் செயல்படுத்துகிறது
- `delayElements()` நிகழ்வுகளுக்கு இடையே செயலாக்க நேரத்தை உருவகப்படுத்துகிறது
- நிகழ்வுகளுக்கு வகைகள் இருக்கலாம் (`info`, `result`) கிளையன்ட் அவற்றைச் சிறப்பாகக் கையாள

### ஒப்பீடு: பாரம்பரிய ஸ்ட்ரீமிங் மற்றும் MCP ஸ்ட்ரீமிங்

“பாரம்பரிய” முறையிலும் MCP-இலும் ஸ்ட்ரீமிங் எவ்வாறு செயல்படுகிறது என்பதிலுள்ள வேறுபாடுகளை இவ்வாறு சித்தரிக்கலாம்:

| அம்சம்                | பாரம்பரிய HTTP ஸ்ட்ரீமிங்         | MCP ஸ்ட்ரீமிங் (அறிவிப்புகள்)      |
|------------------------|-------------------------------|-------------------------------------|
| முக்கிய பதில்          | துண்டுகளாக அனுப்பப்படும்                       | இறுதியில் ஒரே பதில்                      |
| முன்னேற்றப் புதுப்பிப்புகள்       | தரவுத் துண்டுகளாக அனுப்பப்படும்           | அறிவிப்புகளாக அனுப்பப்படும்               |
| கிளையன்ட் தேவைகள்    | ஸ்ட்ரீமைச் செயலாக்க வேண்டும்           | ஒவ்வொரு கோரிக்கைக்கும் SDK முன்னேற்ற callback      |
| பயன்பாடு               | பெரிய கோப்புகள், AI token ஸ்ட்ரீம்கள் | கோரிக்கை வரம்புக்குட்பட்ட முன்னேற்றம்             |

### பரிந்துரைகள்

Java `/calculate`
ஒப்பீட்டைப் போன்ற பொதுவான HTTP முடிவுப்புள்ளியையும் MCP-யையும் கிளையன்ட் ஒப்பந்தத்தின் அடிப்படையில் தேர்ந்தெடுக்கவும். பொதுவான முடிவுப்புள்ளி
எளிய தரவு ஸ்ட்ரீம்களுக்குப் பொருந்தலாம்; MCP முன்னேற்ற அறிவிப்புகள்
இறுதி முடிவைத் தனியாக வைத்துக்கொண்டு நீண்டநேரக் கருவி அழைப்புகளின் நிலையைப் புகாரளிக்க உதவுகின்றன.

## MCP-இல் ஸ்ட்ரீமிங்

MCP-இல், இறுதிக் கருவிப் பதில் முழுமையான JSON-RPC முடிவாகவே இருக்கும்.
கோரிக்கை செயல்பாட்டில் இருக்கும்போது, அதன் பதில் ஸ்ட்ரீம் அதனுடன் தொடர்புடைய
`notifications/progress` கோரிக்கையின் முன்னேற்றக் குறியீட்டுக்கான செய்திகளை எடுத்துச் செல்லலாம்.

### இது எவ்வாறு செயல்படுகிறது

முக்கிய முடிவு இன்னும் ஒரே பதிலாகவே அனுப்பப்படுகிறது. இருப்பினும், செயலாக்கத்தின்போது அறிவிப்புகளைத் தனிச் செய்திகளாக அனுப்பி, கிளையன்டை நிகழ்நேரத்தில் புதுப்பிக்கலாம். இந்த அறிவிப்புகளைக் கையாளவும் காட்டவும் கிளையன்ட் தயாராக இருக்க வேண்டும்.

### பயிற்சி: கோரிக்கை வரம்புக்குட்பட்ட முன்னேற்றத்தைப் பெறுதல்

தொடங்கவும் [உள்ளூர் Python சேவையகம்](./solution/python/README.md)இந்தக் கிளையன்ட்
சேர்க்கப்பட்டுள்ள `process_files` கருவியைப் பயன்படுத்துகிறது; வெளிப்புறமாக வழங்கப்படும்
சேவை தற்போதைய specification-ஐ ஆதரிக்கிறது என்று கருதுவதில்லை. தரவு loopback-ஐ விட்டு வெளியேறாது.

CPython 3.13.17 மற்றும் செயல்படுத்தப்பட்ட மெய்நிகர் சூழலுடன், SDK-ஐ நிறுவவும்:

```sh
python -m pip install "mcp==2.3.0"
```

இதனை இவ்வாறு சேமிக்கவும் `progress_client.py` இயக்கவும் `python progress_client.py`:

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

மூன்று அதிகரிக்கும் முன்னேற்றப் புதுப்பிப்புகளையும் அதைத் தொடர்ந்து முழுமையான கோப்பின் முடிவையும் எதிர்பார்க்கவும்.
இந்த script சரிபார்ப்பது `is_error` ஏனெனில் HTTP வெற்றியடைந்தாலும் கருவி தோல்வியடையலாம்.
முன்னேற்றம் இந்த POST பதிலுக்குச் சொந்தமானது; நீடித்த protocol session,
தனித்த GET ஸ்ட்ரீம் அல்லது session identifier எதுவும் தேவையில்லை.

## அறிவிப்பு என்றால் என்ன?

“அறிவிப்பு” என்று கூறினோம்; MCP சூழலில் அதற்கு என்ன பொருள்?

அறிவிப்பு என்பது JSON-RPC செய்தி; அதில் `id` இருப்பதில்லை, மேலும்
அதற்குப் பதிலும் கிடைக்காது. முன்னேற்றம், ரத்துசெய்தல் மற்றும்
பிற ஒருவழி நிகழ்வுகளுக்காக MCP அறிவிப்புகளைப் பயன்படுத்துகிறது.

MCP `2026-07-28` தொடக்க handshake அல்லது
`notifications/initialized`எதையும் கொண்டிருக்கவில்லை. ஒவ்வொரு செயல்பாட்டிலும் SDK கோரிக்கை மெட்டாடேட்டாவைத் தனித்தனியாக அனுப்புகிறது
.

JSON செய்தியாக அறிவிப்பு இவ்வாறு இருக்கும்:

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

தொடக்கக் கோரிக்கையின் மெட்டாடேட்டாவில் முன்னேற்றக் குறியீட்டை கிளையன்ட் வழங்குகிறது.
குறியீடுகளை நீங்களே உருவாக்குவதற்குப் பதிலாக SDK முன்னேற்ற callback-களைப் பயன்படுத்துங்கள்.
முன்னேற்றம் என்பது வெளிப்புறத் தொடர்பு வழி அல்ல; அது செயலில் உள்ள கோரிக்கைக்குச் சொந்தமானது.
கண்டறிதலுக்காக, stdio உடன் stderr-ஐயோ அல்லது
OpenTelemetry போன்ற கட்டமைக்கப்பட்ட கண்காணிப்பையோ பயன்படுத்துங்கள்; நீக்கப்பட்ட protocol Logging அம்சத்தை அல்ல.

## MCP-இல் அறிவிப்புகளைச் செயல்படுத்துதல்

MCP-இல் அறிவிப்புகளைச் செயல்படுத்த, நிகழ்நேரப் புதுப்பிப்புகளைக் கையாள சேவையகம் மற்றும் கிளையன்ட் ஆகிய இரு பக்கங்களையும் அமைக்க வேண்டும். இதனால் நீண்டநேரச் செயல்பாடுகளின்போது பயனர்களுக்கு உடனடிப் பின்னூட்டத்தை உங்கள் பயன்பாடு வழங்க முடியும்.

### சேவையகப் பக்கம்: அறிவிப்புகளை அனுப்புதல்

சேவையகப் பக்கத்திலிருந்து தொடங்குவோம். MCP-இல், கோரிக்கைகளைச் செயலாக்கும்போது அறிவிப்புகளை அனுப்பக்கூடிய கருவிகளை நீங்கள் வரையறுக்கிறீர்கள். சேவையகம் context object-ஐப் பயன்படுத்துகிறது (பொதுவாக `ctx`) கிளையன்டுக்கு செய்திகளை அனுப்ப.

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

இந்த `process_files` கருவி கோப்புகளைச் செயலாக்கும்போது முன்னேற்றத்தைப் புகாரளிக்கிறது.
`ctx.report_progress(...)` அனுப்புகிறது `notifications/progress`; இது
நீக்கப்பட்ட logging callback-ஐப் பயன்படுத்தாது.

முன்னேற்றத்திற்காக HTTP பதில் ஸ்ட்ரீமிங்கை இயக்கத்தில் வைத்திருந்து, கருவியை அழைக்கும்போது
`progress_callback` வழங்கவும். சேர்க்கப்பட்டுள்ள சேவையகம் இவ்வாறு இயங்குகிறது:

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

இந்த .NET எடுத்துக்காட்டில், `ProcessFiles` கருவி `[McpServerTool]` பண்பால் குறிக்கப்பட்டுள்ளது; ஒவ்வொரு கோப்பையும் செயலாக்கும்போது கிளையன்டுக்கு மூன்று முன்னேற்ற அறிவிப்புகளை அனுப்புகிறது. SDK தானாகவே `IProgress<ProgressNotificationValue>` அளவுருவைச் சேர்க்கிறது (அது கருவியின் உள்ளீட்டுத் திட்டத்தில் இடம்பெறாது), மேலும் ஒவ்வொரு `progress.Report(...)` அழைப்பும் கிளையன்டுக்கு `notifications/progress` செய்தியை அனுப்புகிறது.

.NET MCP சேவையகத்தில் அறிவிப்புகளை இயக்க, பின்வரும் `ModelContextProtocol.AspNetCore` தொகுப்பிலிருந்து Streamable HTTP போக்குவரத்தைப் பயன்படுத்துவதை உறுதிசெய்யவும்:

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

### கிளையன்ட் பக்கம்: அறிவிப்புகளைப் பெறுதல்

அறிவிப்புகள் வரும்போது அவற்றைச் செயலாக்கவும் காட்டவும், கிளையன்ட் ஒரு செய்திக் கையாளியைச் செயல்படுத்த வேண்டும்.

#### Python

இல் உள்ள [பயிற்சிக் கிளையன்ட்](#exercise-consume-request-scoped-progress),
`show_progress` அழைப்பின் முன்னேற்றத்தைக் கையாள்கிறது. வெளிப்படையான wire discovery,
சேவையகத்தின் திறன்களை நிறுவுகிறது; இதற்கு முன் `call_tool`; SDK புதுப்பிப்புகளை
தொடக்கக் கோரிக்கையுடன் இணைக்கிறது.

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

இந்த .NET எடுத்துக்காட்டில், கிளையன்ட் ஒரு `IProgress<ProgressNotificationValue>`
கையாளியை `CallToolAsync`க்கு வழங்குகிறது. SDK கோரிக்கையுடன் முன்னேற்றக் குறியீட்டை இணைக்கிறது
மேலும் பொருந்தும் `notifications/progress` செய்திகளை அந்தக் கையாளிக்கு அனுப்புகிறது.
callback திட்டமிடல், வெளியீடு தோன்றும் நேரத்தைப் பாதிக்கலாம். பிற அறிவிப்பு
வகைகளுக்கு, நீங்கள் ஒரு கையாளியைப் பதிவு செய்யலாம் `client.RegisterNotificationHandler(...)`.

Streamable HTTP-க்கு, பதில் ஸ்ட்ரீமிங்கை இயக்கத்தில் வைத்திருந்து கோரிக்கையில் முன்னேற்ற
callback-ஐ வழங்கவும். stdio-வும் அறிவிப்புகளை ஆதரிக்கிறது.

## முன்னேற்ற அறிவிப்புகளும் பயன்பாட்டுச் சூழல்களும்

இந்தப் பிரிவு MCP-இல் முன்னேற்ற அறிவிப்புகளின் கருத்து, அவற்றின் முக்கியத்துவம், Streamable HTTP மூலம் அவற்றைச் செயல்படுத்தும் முறை ஆகியவற்றை விளக்குகிறது. உங்கள் புரிதலை வலுப்படுத்தும் நடைமுறைப் பயிற்சியையும் இதில் காணலாம்.

முன்னேற்ற அறிவிப்புகள் என்பது நீண்டநேரச் செயல்பாடுகளின்போது சேவையகத்திலிருந்து கிளையன்டுக்கு அனுப்பப்படும் நிகழ்நேரச் செய்திகள். முழுச் செயல்முறையும் முடியும் வரை காத்திருப்பதற்குப் பதிலாக, தற்போதைய நிலையைப் பற்றி சேவையகம் கிளையன்டுக்குத் தொடர்ந்து தெரிவிக்கிறது. இது வெளிப்படைத்தன்மையையும் பயனர் அனுபவத்தையும் மேம்படுத்தி, பிழைத்திருத்தத்தையும் எளிதாக்குகிறது.

**எடுத்துக்காட்டு:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### முன்னேற்ற அறிவிப்புகளைச் செயல்படுத்துவது எப்படி

MCP-இல் முன்னேற்ற அறிவிப்புகளை இவ்வாறு செயல்படுத்தலாம்:

- **சேவையகத்தில்:** பயன்படுத்தவும் `ctx.report_progress(progress, total, message)` என
  இறுதி முடிவைத் திருப்புவதற்கு முன் ஒவ்வொரு உருப்படியும் செயலாக்கப்படும்போது.
- **கிளையன்டில்:** அறிவிப்புகள் வரும்போது அவற்றைக் கேட்டு காட்டும் செய்திக் கையாளியைச் செயல்படுத்தவும். இந்தக் கையாளி அறிவிப்புகளையும் இறுதி முடிவையும் வேறுபடுத்திக் கண்டறியும்.

இந்த [பயிற்சியில்](#exercise-consume-request-scoped-progress) முழுமையான
Python கிளையன்டும் அதன் சேவையகத்துக்கான இணைப்பும் உள்ளன.

## பாதுகாப்புக் கருத்துகள்

எந்தச் சேவையகத்தையும் செயல்படுத்தும்போது பாதுகாப்புக்கு முதன்மை அளிக்க வேண்டும்; குறிப்பாக MCP-இல் Streamable HTTP போன்ற HTTP அடிப்படையிலான போக்குவரத்தைப் பயன்படுத்தும்போது.

HTTP அடிப்படையிலான போக்குவரத்துகளுடன் MCP சேவையகங்களைச் செயல்படுத்தும்போது, பல்வேறு தாக்குதல் வழிகளையும் பாதுகாப்பு முறைகளையும் கவனமாகக் கையாள வேண்டியதால் பாதுகாப்பு மிக முக்கியமானதாகிறது.

### மேலோட்டம்

HTTP வழியாக MCP சேவையகங்களை வெளிப்படுத்தும்போது பாதுகாப்பு மிக முக்கியம். Streamable HTTP புதிய தாக்குதல் மேற்பரப்புகளை உருவாக்குவதால் கவனமான உள்ளமைவு தேவைப்படுகிறது.

பாதுகாப்பு தொடர்பான சில முக்கியக் கருத்துகள்:

- **Host மற்றும் Origin சரிபார்ப்பு**: DNS rebinding-இலிருந்து பாதுகாக்க உதவ, HTTP host மற்றும் போக்குவரத்துக்குத் தேவையான `Origin`
  தலைப்பையும் சரிபார்க்கவும்.
  Origin சரிபார்ப்பு என்பது அங்கீகாரம் அல்ல; உலாவி அல்லாத கிளையன்ட்கள் இந்தத் தலைப்பைத் தவிர்க்கலாம்.
- **Loopback பிணைப்பு**: உள்ளூர் உருவாக்கத்திற்காக, loopback முகவரியுடன் பிணைக்கவும்
  எடுத்துக்காட்டாக `127.0.0.1` பொது இடைமுகத்திற்குப் பதிலாக.
- **அங்கீகாரம்**: அங்கீகாரத்தைச் செயல்படுத்தவும் (எ.கா., API விசைகள், OAuth) உற்பத்திப் பயன்பாடுகளுக்கு.
- **CORS**: Cross-Origin Resource Sharing-ஐ உள்ளமைக்கவும் (CORS) அணுகலைக் கட்டுப்படுத்தும் கொள்கைகள்.
- **HTTPS**: போக்குவரத்தை மறையாக்க, உற்பத்தியில் HTTPS-ஐப் பயன்படுத்தவும்.

### சிறந்த நடைமுறைகள்

மேலும், உங்கள் MCP ஸ்ட்ரீமிங் சேவையகத்தில் பாதுகாப்பைச் செயல்படுத்தும்போது பின்பற்ற வேண்டிய சில சிறந்த நடைமுறைகள்:

- சரிபார்க்காமல் வரும் கோரிக்கைகளை ஒருபோதும் நம்பாதீர்கள்.
- சான்றுகள் அல்லது முக்கியமான உள்ளீடுகளைப் பதிவுசெய்யாமல் அணுகலையும் பிழைகளையும் கண்காணிக்கவும்.
- பாதுகாப்பு பாதிப்புகளைச் சரிசெய்ய சார்புகளைத் தவறாமல் புதுப்பிக்கவும்.

### சவால்கள்

MCP ஸ்ட்ரீமிங் சேவையகங்களில் பாதுகாப்பைச் செயல்படுத்தும்போது சில சவால்களை எதிர்கொள்வீர்கள்:

- பாதுகாப்பையும் எளிய உருவாக்கத்தையும் சமநிலைப்படுத்துதல்
- பல்வேறு கிளையன்ட் சூழல்களுடன் இணக்கத்தன்மையை உறுதிப்படுத்துதல்

## SSE-இலிருந்து Streamable HTTP-க்கு மேம்படுத்துதல்

மரபுவழி HTTP+SSE போக்குவரத்தைப் பயன்படுத்தும் பயன்பாடுகளுக்கு, Streamable-க்கு இடம்பெயருங்கள்
HTTP. Server-Sent Events (SSE) Streamable HTTP-இல் பதில் வடிவமாகத் தொடர்கிறது.

### ஏன் மேம்படுத்த வேண்டும்?

தொலைநிலை MCP சேவையகங்களுக்கு நவீன Streamable HTTP-ஐப் பயன்படுத்துங்கள். SSE மூலம்
POST பதிலில் முன்னேற்றத்தை இன்னும் குறியாக்கம் செய்யலாம்; ஆனால் அதற்காக நீக்கப்படவுள்ள
தனித்த HTTP+SSE போக்குவரத்தையோ நெறிமுறை அமர்வையோ தக்கவைக்க வேண்டியதில்லை.

### இடம்பெயர்வு படிகள்

HTTP+SSE-இலிருந்து Streamable HTTP-க்கு இடம்பெயர்வது இதோ:

- **சேவையகத்தைப் புதுப்பிக்கவும்** சரிபார்க்கப்பட்ட தீர்வில் காட்டப்பட்டுள்ள நிலையற்ற HTTP பயன்பாட்டிற்கு.
- **வாடிக்கையாளரை** க்கு `2026-07-28` நிலைநிறுத்தி, உண்மையான திறன்களை வெளிப்படையாகக் கண்டறியவும்.
- **முன்னேற்ற அழைப்புச் செயலியை இணைக்கவும்** நீண்ட நேரம் எடுக்கும் ஒவ்வொரு கருவி அழைப்பிற்கும்.
- **வயர் ஒப்பந்தத்தைச் சோதிக்கவும்**: கோரிக்கை மெட்டாடேட்டா, வழிமாற்றுத் தலைப்புகள், முழுமையான முடிவுகள்,
  ஆதரிக்கப்படாத பதிப்பு பிழைகள் மற்றும் Host/Origin சரிபார்ப்புகள்.

### இணக்கத்தன்மையைப் பராமரித்தல்

இந்த மாதிரிகள், பழைய பேச்சுவார்த்தையை அமைதியாகத் தாழ்த்திப் பயன்படுத்துவதற்குப் பதிலாக நிராகரிக்கின்றன.
வாடிக்கையாளர்களையும் சேவையகங்களையும் ஒன்றாக இடம்பெயர்க்கவும். தனியான தயாரிப்பு இணக்கத்தன்மை
முனையம் தேவைப்பட்டால், அதைத் தனிமைப்படுத்தி, அதன் ஓய்வுநீக்கத்தை ஆவணப்படுத்துங்கள்; அது
இந்தத் தற்போதைய விவரக்குறிப்பு மாதிரிகளின் ஒரு பகுதி அல்ல.

### சவால்கள்

இடம்பெயரும்போது பின்வரும் சவால்களைச் சமாளிப்பதை உறுதிசெய்யவும்:

- எல்லா வாடிக்கையாளர்களும் புதுப்பிக்கப்பட்டிருப்பதை உறுதிசெய்தல்
- அறிவிப்புகள் வழங்கப்படும் விதத்தில் உள்ள வேறுபாடுகளைக் கையாளுதல்

### பணி: உங்கள் சொந்த Streaming MCP பயன்பாட்டை உருவாக்குங்கள்

**சூழல்:**
சேவையகம் உருப்படிகளின் பட்டியலைச் செயலாக்கி, செயலாக்கப்படும் ஒவ்வொரு உருப்படிக்கும் ஓர் அறிவிப்பை அனுப்பும் MCP சேவையகத்தையும் வாடிக்கையாளரையும் (எ.கா., கோப்புகள் அல்லது ஆவணங்கள்) உருவாக்குங்கள். ஒவ்வொரு அறிவிப்பும் வந்தவுடன் வாடிக்கையாளர் அதைக் காட்ட வேண்டும்.

**படிகள்:**

1. பட்டியலைச் செயலாக்கி, ஒவ்வொரு உருப்படிக்கும் அறிவிப்புகளை அனுப்பும் சேவையகக் கருவியைச் செயல்படுத்துங்கள்.
2. புதுப்பிப்புகளைக் காட்ட, ஒவ்வொரு அழைப்புக்கும் தனியான முன்னேற்ற அழைப்புச் செயலியைக் கொண்ட வாடிக்கையாளரைச் செயல்படுத்துங்கள்.
3. சேவையகத்தையும் வாடிக்கையாளரையும் இயக்கி, அறிவிப்புகளைக் கவனிப்பதன் மூலம் உங்கள் செயலாக்கத்தைச் சோதியுங்கள்.

[தீர்வு](./solution/README.md)

## சுருக்கம்

Streamable HTTP தன்னிறைவான கோரிக்கைகளை அனுப்புகிறது; கோரிக்கை இயங்கிக்கொண்டிருக்கும்போது முன்னேற்ற
அறிவிப்புகளையும் திருப்பி அனுப்ப முடியும். உள்ளக loopback எடுத்துக்காட்டுகளைத் தொலைநிலையில்
பயன்படுத்துவதற்கு முன்பு கூடுதல் பாதுகாப்புக் கட்டுப்பாடுகள் தேவை.

## உங்கள் புரிதலைச் சரிபார்க்கவும்

கோரிக்கை சார்ந்த முன்னேற்ற அறிவிப்புகள் எங்கு வருகின்றன? அவற்றை உருவாக்கிய கோரிக்கைக்கான பதில்
ஓட்டத்தில், அதன் இறுதிப் பதிலுக்கு முன்பு.

## மேலும் படிக்கவும்; அடுத்து என்ன?

MCP streaming பயணத்தைத் தொடரவும் உங்கள் அறிவை விரிவுபடுத்தவும், மேம்பட்ட பயன்பாடுகளை உருவாக்குவதற்கான கூடுதல் வளங்களையும் பரிந்துரைக்கப்பட்ட அடுத்த படிகளையும் இந்தப் பகுதி வழங்குகிறது.

### மேலும் படிக்கவும்

- [Microsoft: .NET-இல் HTTP பதில் ஓட்டங்களைப் படித்தல்](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: Server-Sent Events (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: ASP.NET Core-இல் CORS](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: ஓட்டக் கோரிக்கைகள்](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### அடுத்து என்ன?

- நிகழ்நேர பகுப்பாய்வு, அரட்டை அல்லது கூட்டுத் திருத்தத்திற்கு streaming-ஐப் பயன்படுத்தும் மேம்பட்ட MCP கருவிகளை உருவாக்கிப் பாருங்கள்.
- முன்புறக் கட்டமைப்புகளுடன் MCP streaming-ஐ ஒருங்கிணைப்பதை ஆராயுங்கள் (React, Vue போன்றவை) நேரலை UI புதுப்பிப்புகளுக்கு.
- அடுத்து: [MCP Inspector மூலம் பிழைத்திருத்தம்](../13-mcp-inspector/README.md).
- விருப்பத்தேர்வு: [Microsoft Foundry Toolkit-ஐப் பயன்படுத்துங்கள்](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->