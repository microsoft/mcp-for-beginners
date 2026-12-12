# Model Context Protocol-നോടുകൂടിയ Streamable HTTP (MCP)

ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**നില:** തുടക്കക്കാർക്ക്. **ആസൂത്രിത സമയം:** സജ്ജീകരണ സമയം ഒഴികെ 45–90 മിനിറ്റ്.
**മുൻവ്യവസ്ഥ:** [stdio ട്രാൻസ്‌പോർട്ട്](../05-stdio-server/README.md) കൂടാതെ
HTTP-യെക്കുറിച്ചുള്ള അടിസ്ഥാന പരിചയം.

**പഠനയാത്ര:** [മുമ്പത്തെത്: stdio ട്രാൻസ്‌പോർട്ട്](../05-stdio-server/README.md) |
[അടുത്തത്: MCP Inspector](../13-mcp-inspector/README.md).

Streamable HTTP ഉപയോഗിച്ചുള്ള സ്ട്രീമിംഗ് ഈ പാഠം പരിചയപ്പെടുത്തുന്നു. പ്രാദേശിക ഉദാഹരണങ്ങൾ ഉപയോഗിക്കുന്നത്
ലൂപ്പ്‌ബാക്കിലെ HTTP ആണ്; വിദൂര വിന്യാസത്തിന് HTTPS-ഉം അനുയോജ്യമായ അനുമതിയും
നെറ്റ്‌വർക്ക് നിയന്ത്രണങ്ങളും ആവശ്യമാണ്. ട്രാൻസ്‌പോർട്ടുകൾ, പുരോഗതി അറിയിപ്പുകൾ,
പഴയ HTTP+SSE ട്രാൻസ്‌പോർട്ടിൽ നിന്നുള്ള മൈഗ്രേഷൻ എന്നിവ നിങ്ങൾ പരിശോധിക്കും.

## നിങ്ങൾ പഠിക്കുന്നത്

- ഒരു വിന്യാസത്തിന് stdio-യും Streamable HTTP-യും തമ്മിൽ തിരഞ്ഞെടുക്കുക.
- അഭ്യർത്ഥനയുടെ പരിധിയിലുള്ള പുരോഗതി അറിയിപ്പുകൾ വിശദീകരിക്കുക.
- പ്രാദേശിക HTTP ഉദാഹരണം പ്രവർത്തിപ്പിച്ച് വിദൂര വിന്യാസത്തിന് ആവശ്യമായ നിയന്ത്രണങ്ങൾ തിരിച്ചറിയുക.

> [!NOTE]
> റിപ്പോസിറ്ററിയിൽ ഉൾപ്പെടുത്തിയിരിക്കുന്ന പരിഹാരങ്ങൾ ലക്ഷ്യമിടുന്നത് **MCP Specification `2026-07-28`**.
> നിലവിലെ Streamable HTTP അഭ്യർത്ഥനകൾ സ്വയംപര്യാപ്തമാണ്
> അഭ്യർത്ഥനകൾ `MCP-Protocol-Version` ഉം `Mcp-Method` ഹെഡറുകളും, കൂടാതെ
> `Mcp-Name` ആവശ്യമുള്ളിടത്ത്. കാണുക
> [MCP-യിലെ മാറ്റങ്ങൾ: 2026-07-28-ലെ Specification](../../01-CoreConcepts/mcp-2026-07-28.md)
> പുതിയൊരു നടപ്പാക്കലിൽ ഈ ഉദാഹരണങ്ങൾ ഉപയോഗിക്കുന്നതിന് മുമ്പ്.

## MCP-യിലെ ട്രാൻസ്‌പോർട്ട് സംവിധാനങ്ങളും സ്ട്രീമിംഗും

ക്ലയന്റുകൾക്കും സെർവറുകൾക്കും ഇടയിലെ തത്സമയ ആശയവിനിമയത്തിൽ സ്ട്രീമിംഗ് സാധ്യമാക്കുന്നതിൽ ലഭ്യമായ വ്യത്യസ്ത ട്രാൻസ്‌പോർട്ട് സംവിധാനങ്ങളും അവയുടെ പങ്കും ഈ വിഭാഗം പരിശോധിക്കുന്നു.

### എന്താണ് ട്രാൻസ്‌പോർട്ട് സംവിധാനം?

ക്ലയന്റിനും സെർവറിനുമിടയിൽ ഡാറ്റ കൈമാറുന്ന രീതി ട്രാൻസ്‌പോർട്ട് സംവിധാനം നിർവചിക്കുന്നു. വ്യത്യസ്ത പരിതസ്ഥിതികൾക്കും ആവശ്യങ്ങൾക്കും അനുയോജ്യമായ ഒന്നിലധികം ട്രാൻസ്‌പോർട്ട് തരങ്ങളെ MCP പിന്തുണയ്ക്കുന്നു:

- **stdio**: സ്റ്റാൻഡേർഡ് ഇൻപുട്ട്/ഔട്ട്പുട്ട്; പ്രാദേശികവും CLI-അധിഷ്ഠിതവുമായ ടൂളുകൾക്ക് അനുയോജ്യം. ലളിതമാണെങ്കിലും വെബിനോ ക്ലൗഡിനോ അനുയോജ്യമല്ല.
- **HTTP+SSE**: MCP-യിൽ ഒഴിവാക്കാൻ ശുപാർശ ചെയ്ത പഴയ വിദൂര ട്രാൻസ്‌പോർട്ട്; `2025-03-26`
    ഇതിന് പകരം Streamable HTTP വന്നു. പുതിയ നടപ്പാക്കലുകൾക്കായി ഇത് ഉപയോഗിക്കരുത്.
- **Streamable HTTP**: അറിയിപ്പുകളും മെച്ചപ്പെട്ട സ്കെയിലബിലിറ്റിയും പിന്തുണയ്ക്കുന്ന ആധുനിക HTTP-അധിഷ്ഠിത സ്ട്രീമിംഗ് ട്രാൻസ്‌പോർട്ട്. മിക്ക പ്രൊഡക്ഷൻ, ക്ലൗഡ് സാഹചര്യങ്ങൾക്കും ശുപാർശ ചെയ്യുന്നു.

### താരതമ്യ പട്ടിക

ഈ ട്രാൻസ്‌പോർട്ട് സംവിധാനങ്ങൾ തമ്മിലുള്ള വ്യത്യാസങ്ങൾ മനസ്സിലാക്കാൻ താഴെയുള്ള താരതമ്യ പട്ടിക നോക്കൂ:

| ട്രാൻസ്‌പോർട്ട് | നില | അറിയിപ്പുകൾ | സാധാരണ ഉപയോഗം |
|---|---|---|---|
| stdio | നിലവിലുള്ളത് | ഉണ്ട് | പ്രാദേശിക ഉപപ്രക്രിയകൾ |
| HTTP+SSE | ഒഴിവാക്കാൻ ശുപാർശ ചെയ്തത് | ഉണ്ട് | പഴയ വിദൂര നടപ്പാക്കലുകൾ |
| Streamable HTTP | നിലവിലുള്ളത് | ഉണ്ട് | വിദൂര, ക്ലൗഡ് സെർവറുകൾ |

> **സൂചന:** ശരിയായ ട്രാൻസ്‌പോർട്ട് തിരഞ്ഞെടുക്കുന്നത് പ്രകടനം, സ്കെയിലബിലിറ്റി, ഉപയോക്തൃ അനുഭവം എന്നിവയെ ബാധിക്കുന്നു. **Streamable HTTP** ആധുനികവും സ്കെയിൽ ചെയ്യാവുന്നതും ക്ലൗഡിന് തയ്യാറായതുമായ ആപ്ലിക്കേഷനുകൾക്ക് ശുപാർശ ചെയ്യുന്നു.

സ്റ്റാൻഡേർഡ് ട്രാൻസ്‌പോർട്ടുകൾ stdio-യും Streamable HTTP-യുമാണ്. HTTP+SSE കാണപ്പെടുന്നത്
പഴയ ഉദാഹരണങ്ങളിൽ മാത്രം.

## സ്ട്രീമിംഗ്: ആശയങ്ങളും പ്രേരണയും

ഫലപ്രദമായ തത്സമയ ആശയവിനിമയ സംവിധാനങ്ങൾ നടപ്പാക്കാൻ സ്ട്രീമിങ്ങിന്റെ അടിസ്ഥാന ആശയങ്ങളും അതിന് പിന്നിലെ കാരണങ്ങളും മനസ്സിലാക്കേണ്ടത് അനിവാര്യമാണ്.

**സ്ട്രീമിംഗ്** നെറ്റ്‌വർക്ക് പ്രോഗ്രാമിങ്ങിലെ ഒരു സാങ്കേതികവിദ്യയാണ്. മുഴുവൻ പ്രതികരണവും തയ്യാറാകുന്നതുവരെ കാത്തിരിക്കാതെ, ഡാറ്റ ചെറുതും കൈകാര്യം ചെയ്യാവുന്നതുമായ ഭാഗങ്ങളായോ സംഭവങ്ങളുടെ ശ്രേണിയായോ അയയ്ക്കാനും സ്വീകരിക്കാനും ഇത് അനുവദിക്കുന്നു. ഇത് പ്രത്യേകിച്ച് പ്രയോജനകരമാണ്:

- വലിയ ഫയലുകൾ അല്ലെങ്കിൽ ഡാറ്റാസെറ്റുകൾ.
- തത്സമയ അപ്‌ഡേറ്റുകൾ (ഉദാ., ചാറ്റ്, പുരോഗതി ബാറുകൾ).
- ഉപയോക്താവിനെ അറിയിച്ചുകൊണ്ടിരിക്കേണ്ട ദീർഘകാല കണക്കുകൂട്ടലുകൾ.

ഉയർന്ന തലത്തിൽ സ്ട്രീമിങ്ങിനെക്കുറിച്ച് അറിയേണ്ടത് ഇതാണ്:

- ഡാറ്റ ഒറ്റയടിക്ക് ലഭിക്കുന്നതിനു പകരം ക്രമേണ ലഭിക്കുന്നു.
- ഡാറ്റ എത്തുമ്പോൾ തന്നെ ക്ലയന്റിന് അത് പ്രോസസ്സ് ചെയ്യാം.
- അനുഭവപ്പെടുന്ന വൈകൽ കുറയ്ക്കുകയും ഉപയോക്തൃ അനുഭവം മെച്ചപ്പെടുത്തുകയും ചെയ്യുന്നു.

### സ്ട്രീമിംഗ് ഉപയോഗിക്കുന്നത് എന്തിന്?

സ്ട്രീമിംഗ് ഉപയോഗിക്കുന്നതിനുള്ള കാരണങ്ങൾ ഇവയാണ്:

- ഉപയോക്താക്കൾക്ക് അവസാനം മാത്രമല്ല, ഉടൻതന്നെ പ്രതികരണം ലഭിക്കുന്നു
- തത്സമയ ആപ്ലിക്കേഷനുകളും പ്രതികരണശേഷിയുള്ള UI-കളും സാധ്യമാക്കുന്നു
- നെറ്റ്‌വർക്ക്, കമ്പ്യൂട്ട് വിഭവങ്ങൾ കൂടുതൽ കാര്യക്ഷമമായി ഉപയോഗിക്കുന്നു

### ഉദാഹരണം: നിലവിലെ MCP-യും പൊതുവായ HTTP സ്ട്രീമിങ്ങും

Python ഉദാഹരണം നിലവിലെ MCP ഉപയോഗിക്കുന്നു. ചുവടെയുള്ള ഹ്രസ്വ Java WebFlux താരതമ്യം
പൊതുവായ HTTP ആണ്, **MCP നടപ്പാക്കലല്ല**: അതിന്റെ GET എൻഡ്‌പോയിന്റ്
ഡിസ്‌കവറി, ടൂളുകൾ, അഭ്യർത്ഥന മെറ്റാഡാറ്റ എന്നിവ നടപ്പാക്കുന്നില്ല. പൂർണ്ണമായ നിലവിലെ
Java MCP നടപ്പാക്കലുകൾക്കായി, ഉപയോഗിക്കുക [സെർവർ, ക്ലയന്റ് ഗൈഡ്](solution/java/README.md),
ഒരു `calculate` ടൂൾ കോൾ സമയത്ത് പുരോഗതി റിപ്പോർട്ട് ചെയ്യുന്നത്.

#### Python

**സെർവർ (ഔദ്യോഗിക MCP HTTP ആപ്പ് ഉപയോഗിക്കുന്ന Python):**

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

**ക്ലയന്റ് (ഔദ്യോഗിക MCP ക്ലയന്റ് ഉപയോഗിക്കുന്ന Python):**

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

ഒരു പൂർണ്ണ ടൂൾ ഫലം നൽകുന്നതിന് മുമ്പ് സെർവർ മൂന്ന് പുരോഗതി അറിയിപ്പുകൾ റിപ്പോർട്ട് ചെയ്യുന്നു.
SDK POST പ്രതികരണ സ്ട്രീം കൈകാര്യം ചെയ്യുകയും പുരോഗതിയെ ബന്ധപ്പെട്ട
കോൾബാക്കുമായി ബന്ധിപ്പിക്കുകയും ചെയ്യുന്നു. ഇതിന് `requests` അല്ലെങ്കിൽ FastAPI ഡിപെൻഡൻസി ആവശ്യമില്ല.

#### Java

**സെർവർ (Spring Boot-ഉം Server-Sent Events-ഉം ഉപയോഗിക്കുന്ന Java):**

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

**ക്ലയന്റ് (Spring WebFlux WebClient ഉപയോഗിക്കുന്ന Java):**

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

**Java നടപ്പാക്കൽ കുറിപ്പുകൾ:**

- Spring Boot-ന്റെ റിയാക്ടീവ് സ്റ്റാക്ക് ഉപയോഗിക്കുന്നു; സ്ട്രീമിങ്ങിനായി `Flux` ഉപയോഗിക്കുന്നു
- `ServerSentEvent` ഇവന്റ് തരങ്ങളോടുകൂടിയ ഘടനാപരമായ ഇവന്റ് സ്ട്രീമിംഗ് നൽകുന്നു
- `WebClient` ഉപയോഗിച്ച് `bodyToFlux()` റിയാക്ടീവ് സ്ട്രീമിംഗ് ഉപഭോഗം സാധ്യമാക്കുന്നു
- `delayElements()` ഇവന്റുകൾക്കിടയിലെ പ്രോസസ്സിംഗ് സമയം അനുകരിക്കുന്നു
- ഇവന്റുകൾക്ക് തരങ്ങൾ ഉണ്ടായിരിക്കാം (`info`, `result`) ക്ലയന്റ് കൈകാര്യം ചെയ്യൽ മെച്ചപ്പെടുത്താൻ

### താരതമ്യം: പരമ്പരാഗത സ്ട്രീമിങ്ങും MCP സ്ട്രീമിങ്ങും

"പരമ്പരാഗത" രീതിയിലും MCP-യിലും സ്ട്രീമിംഗ് പ്രവർത്തിക്കുന്ന വിധത്തിലുള്ള വ്യത്യാസങ്ങൾ ഇങ്ങനെ കാണിക്കാം:

| സവിശേഷത                | പരമ്പരാഗത HTTP സ്ട്രീമിംഗ്         | MCP സ്ട്രീമിംഗ് (അറിയിപ്പുകൾ)      |
|------------------------|-------------------------------|-------------------------------------|
| പ്രധാന പ്രതികരണം          | ഭാഗങ്ങളായി                       | അവസാനത്തിൽ ഒറ്റത്തവണ                      |
| പുരോഗതി അപ്‌ഡേറ്റുകൾ       | ഡാറ്റാ ഭാഗങ്ങളായി അയയ്ക്കുന്നു           | അറിയിപ്പുകളായി അയയ്ക്കുന്നു               |
| ക്ലയന്റ് ആവശ്യകതകൾ    | സ്ട്രീം പ്രോസസ്സ് ചെയ്യണം           | ഓരോ കോളിനുമുള്ള SDK പുരോഗതി കോൾബാക്ക്      |
| ഉപയോഗ സാഹചര്യം               | വലിയ ഫയലുകൾ, AI ടോക്കൺ സ്ട്രീമുകൾ | അഭ്യർത്ഥനയുടെ പരിധിയിലുള്ള പുരോഗതി             |

### ശുപാർശകൾ

Java `/calculate`
താരതമ്യം പോലുള്ള പൊതുവായ HTTP എൻഡ്‌പോയിന്റും MCP-യും ക്ലയന്റിന്റെ കരാറിന്റെ അടിസ്ഥാനത്തിൽ തിരഞ്ഞെടുക്കുക. പൊതുവായ എൻഡ്‌പോയിന്റ്
ലളിതമായ ഡാറ്റാ സ്ട്രീമുകൾക്ക് അനുയോജ്യമായേക്കാം; അന്തിമ ഫലം വേർതിരിച്ചുവെച്ചുകൊണ്ട്
ദീർഘകാല ടൂൾ കോളുകളുടെ നില റിപ്പോർട്ട് ചെയ്യാൻ MCP പുരോഗതി അറിയിപ്പുകൾ സഹായിക്കുന്നു.

## MCP-യിലെ സ്ട്രീമിംഗ്

MCP-യിൽ അന്തിമ ടൂൾ പ്രതികരണം പൂർണ്ണമായ JSON-RPC ഫലമായി തുടരും.
ഒരു അഭ്യർത്ഥന പ്രവർത്തിച്ചുകൊണ്ടിരിക്കുമ്പോൾ, അതിന്റെ പ്രതികരണ സ്ട്രീമിൽ ആ അഭ്യർത്ഥനയുടെ പുരോഗതി ടോക്കണുമായി
`notifications/progress` ബന്ധിപ്പിച്ച സന്ദേശങ്ങൾ ഉണ്ടായിരിക്കാം.

### ഇത് എങ്ങനെ പ്രവർത്തിക്കുന്നു

പ്രധാന ഫലം ഇപ്പോഴും ഒറ്റ പ്രതികരണമായാണ് അയയ്ക്കുന്നത്. എന്നാൽ പ്രോസസ്സിങ്ങിനിടെ അറിയിപ്പുകൾ പ്രത്യേക സന്ദേശങ്ങളായി അയച്ച് ക്ലയന്റിനെ തത്സമയം അപ്‌ഡേറ്റ് ചെയ്യാം. ക്ലയന്റിന് ഈ അറിയിപ്പുകൾ കൈകാര്യം ചെയ്യാനും പ്രദർശിപ്പിക്കാനും കഴിയണം.

### പരിശീലനം: അഭ്യർത്ഥനയുടെ പരിധിയിലുള്ള പുരോഗതി ഉപയോഗിക്കുക

ആരംഭിക്കുക [പ്രാദേശിക Python സെർവർ](./solution/python/README.md). ഈ ക്ലയന്റ്
റിപ്പോസിറ്ററിയിൽ ഉൾപ്പെടുത്തിയിരിക്കുന്ന `process_files` ടൂൾ ഉപയോഗിക്കുന്നു; നിലവിലെ specification-നെ പിന്തുണയ്ക്കുന്നുവെന്ന് കരുതുന്ന ബാഹ്യ
ഹോസ്റ്റ് ചെയ്ത സേവനത്തെ ആശ്രയിക്കുന്നില്ല. ഡാറ്റയൊന്നും ലൂപ്പ്‌ബാക്കിന് പുറത്തേക്ക് പോകുന്നില്ല.

CPython 3.13.17 ഉപയോഗിച്ച് വെർച്വൽ എൻവയോൺമെന്റ് സജീവമാക്കിയ ശേഷം, SDK ഇൻസ്റ്റാൾ ചെയ്യുക:

```sh
python -m pip install "mcp==2.3.0"
```

ഇത് ഇങ്ങനെ സേവ് ചെയ്യുക `progress_client.py` എന്നിട്ട് പ്രവർത്തിപ്പിക്കുക `python progress_client.py`:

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

പൂർണ്ണമായ ഫയൽ ഫലം ലഭിക്കുന്നതിന് മുമ്പ് തുടർച്ചയായി വർധിക്കുന്ന മൂന്ന് പുരോഗതി അപ്‌ഡേറ്റുകൾ പ്രതീക്ഷിക്കുക.
സ്ക്രിപ്റ്റ് പരിശോധിക്കുന്നത് `is_error` കാരണം HTTP വിജയിച്ചാലും ഒരു ടൂൾ പരാജയപ്പെടാം.
പുരോഗതി ഈ POST പ്രതികരണത്തിന്റേതാണ്; സ്ഥിരമായ പ്രോട്ടോക്കോൾ സെഷനോ,
സ്വതന്ത്ര GET സ്ട്രീമോ, സെഷൻ ഐഡന്റിഫയറോ ആവശ്യമില്ല.

## എന്താണ് അറിയിപ്പ്?

"അറിയിപ്പ്" എന്ന് നമ്മൾ പറഞ്ഞു; MCP-യുടെ പശ്ചാത്തലത്തിൽ അതിന്റെ അർത്ഥമെന്താണ്?

അറിയിപ്പ് എന്നത് `id` ഇല്ലാത്തതും
പ്രതികരണം ലഭിക്കാത്തതുമായ JSON-RPC സന്ദേശമാണ്. പുരോഗതി, റദ്ദാക്കൽ,
മറ്റ് ഏകദിശാ ഇവന്റുകൾ എന്നിവയ്ക്കായി MCP അറിയിപ്പുകൾ ഉപയോഗിക്കുന്നു.

MCP-യ്ക്ക് `2026-07-28` പ്രാരംഭ ഹാൻഡ്‌ഷേക്കോ
`notifications/initialized`യോ ഇല്ല. SDK ഓരോ പ്രവർത്തനത്തിലും അഭ്യർത്ഥന മെറ്റാഡാറ്റ പ്രത്യേകം അയയ്ക്കുന്നു
.

JSON സന്ദേശമായി ഒരു അറിയിപ്പ് ഇങ്ങനെയിരിക്കും:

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

ആരംഭിക്കുന്ന അഭ്യർത്ഥനയുടെ മെറ്റാഡാറ്റയിൽ ക്ലയന്റ് പുരോഗതി ടോക്കൺ നൽകുന്നു.
ടോക്കണുകൾ സ്വമേധയാ നിർമ്മിക്കുന്നതിനുപകരം SDK പുരോഗതി കോൾബാക്കുകൾ ഉപയോഗിക്കുക.
പുരോഗതി ബാൻഡിന് പുറത്തുള്ള ചാനലല്ല: അത് സജീവമായ അഭ്യർത്ഥനയുടെ ഭാഗമാണ്.
ഡയഗ്നോസ്റ്റിക്‌സിനായി, stdio-യോടൊപ്പം stderr ഉപയോഗിക്കുക, അല്ലെങ്കിൽ
OpenTelemetry പോലുള്ള ഘടനാപരമായ നിരീക്ഷണ സംവിധാനം ഉപയോഗിക്കുക; ഒഴിവാക്കിയ protocol Logging സവിശേഷതയല്ല.

## MCP-യിൽ അറിയിപ്പുകൾ നടപ്പാക്കൽ

MCP-യിൽ അറിയിപ്പുകൾ നടപ്പാക്കാൻ തത്സമയ അപ്‌ഡേറ്റുകൾ കൈകാര്യം ചെയ്യുന്നതിനായി സെർവർ, ക്ലയന്റ് ഭാഗങ്ങൾ രണ്ടും സജ്ജീകരിക്കണം. ദീർഘനേരം പ്രവർത്തിക്കുന്ന ഓപ്പറേഷനുകളിൽ ഉപയോക്താക്കൾക്ക് ഉടനടി പ്രതികരണം നൽകാൻ ഇത് നിങ്ങളുടെ ആപ്ലിക്കേഷനെ അനുവദിക്കുന്നു.

### സെർവർ ഭാഗം: അറിയിപ്പുകൾ അയയ്ക്കൽ

സെർവർ ഭാഗത്തുനിന്ന് തുടങ്ങാം. MCP-യിൽ, അഭ്യർത്ഥനകൾ പ്രോസസ്സ് ചെയ്യുന്നതിനിടെ അറിയിപ്പുകൾ അയയ്ക്കാവുന്ന ടൂളുകൾ നിർവചിക്കാം. സെർവർ കോൺടെക്സ്റ്റ് ഒബ്ജക്റ്റ് ഉപയോഗിക്കുന്നു (സാധാരണയായി `ctx`) ക്ലയന്റിന് സന്ദേശങ്ങൾ അയയ്ക്കാൻ.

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

ഈ `process_files` ടൂൾ ഫയലുകൾ പ്രോസസ്സ് ചെയ്യുമ്പോൾ പുരോഗതി റിപ്പോർട്ട് ചെയ്യുന്നു.
`ctx.report_progress(...)` അയയ്ക്കുന്നു `notifications/progress`; ഒഴിവാക്കിയ logging callback ഉപയോഗിക്കുന്നില്ല.
.

പുരോഗതിക്കായി HTTP പ്രതികരണ സ്ട്രീമിംഗ് പ്രവർത്തനക്ഷമമായി നിലനിർത്തുകയും, ടൂൾ വിളിക്കുമ്പോൾ ഒരു
`progress_callback` നൽകുകയും ചെയ്യുക. ഉൾപ്പെടുത്തിയിരിക്കുന്ന സെർവർ ഇങ്ങനെ പ്രവർത്തിക്കുന്നു:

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

ഈ .NET ഉദാഹരണത്തിൽ, `ProcessFiles` ടൂളിൽ `[McpServerTool]` അട്രിബ്യൂട്ട് അടയാളപ്പെടുത്തിയിരിക്കുന്നു; ഓരോ ഫയലും പ്രോസസ്സ് ചെയ്യുമ്പോൾ അത് ക്ലയന്റിന് മൂന്ന് പുരോഗതി അറിയിപ്പുകൾ അയയ്ക്കുന്നു. SDK `IProgress<ProgressNotificationValue>` പാരാമീറ്റർ സ്വയമേവ ചേർക്കുന്നു (അത് ടൂളിന്റെ ഇൻപുട്ട് സ്കീമയിൽ ദൃശ്യമാകില്ല), കൂടാതെ ഓരോ `progress.Report(...)` കോളും ക്ലയന്റിന് ഒരു `notifications/progress` സന്ദേശം അയയ്ക്കുന്നു.

.NET MCP സെർവറിൽ അറിയിപ്പുകൾ പ്രവർത്തനക്ഷമമാക്കാൻ, ഇതിൽ നിന്നുള്ള Streamable HTTP ട്രാൻസ്‌പോർട്ട് ഉപയോഗിക്കുന്നുണ്ടെന്ന് ഉറപ്പാക്കുക: `ModelContextProtocol.AspNetCore` പാക്കേജ്:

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

### ക്ലയന്റ് ഭാഗം: അറിയിപ്പുകൾ സ്വീകരിക്കൽ

അറിയിപ്പുകൾ എത്തുമ്പോൾ അവ പ്രോസസ്സ് ചെയ്യാനും പ്രദർശിപ്പിക്കാനും ക്ലയന്റ് ഒരു സന്ദേശ ഹാൻഡ്‌ലർ നടപ്പാക്കണം.

#### Python

ൽ [പരിശീലന ക്ലയന്റ്](#exercise-consume-request-scoped-progress),
`show_progress` കോളിന്റെ പുരോഗതി കൈകാര്യം ചെയ്യുന്നു. വ്യക്തമായ wire discovery വഴി
സെർവറിന്റെ കഴിവുകൾ സജ്ജീകരിക്കുന്നു; തുടർന്ന് `call_tool`; SDK അപ്‌ഡേറ്റുകളെ
തുടക്ക അഭ്യർത്ഥനയുമായി ബന്ധിപ്പിക്കുന്നു.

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

ഈ .NET ഉദാഹരണത്തിൽ, ക്ലയന്റ് ഒരു `IProgress<ProgressNotificationValue>`
ഹാൻഡ്‌ലർ `CallToolAsync`ന് കൈമാറുന്നു. SDK അഭ്യർത്ഥനയിലേക്ക് പുരോഗതി ടോക്കൺ ചേർക്കുകയും
പൊരുത്തപ്പെടുന്ന `notifications/progress` സന്ദേശങ്ങൾ ആ ഹാൻഡ്‌ലറിലേക്ക് വഴിതിരിച്ചുവിടുകയും ചെയ്യുന്നു.
കോൾബാക്ക് ഷെഡ്യൂളിങ് ഔട്ട്പുട്ട് ദൃശ്യമാകുന്ന സമയത്തെ ബാധിക്കാം. മറ്റ് അറിയിപ്പ്
തരങ്ങൾക്കായി, ഒരു ഹാൻഡ്‌ലർ രജിസ്റ്റർ ചെയ്യാം: `client.RegisterNotificationHandler(...)`.

Streamable HTTP-യ്ക്കായി, പ്രതികരണ സ്ട്രീമിംഗ് പ്രവർത്തനക്ഷമമാക്കി നിലനിർത്തുകയും അഭ്യർത്ഥനയിൽ പുരോഗതി
കോൾബാക്ക് നൽകുകയും ചെയ്യുക. stdio-യും അറിയിപ്പുകളെ പിന്തുണയ്ക്കുന്നു.

## പുരോഗതി അറിയിപ്പുകളും സാഹചര്യങ്ങളും

MCP-യിലെ പുരോഗതി അറിയിപ്പുകളുടെ ആശയം, അവയുടെ പ്രാധാന്യം, Streamable HTTP ഉപയോഗിച്ച് അവ നടപ്പാക്കുന്ന വിധം എന്നിവ ഈ വിഭാഗം വിശദീകരിക്കുന്നു. നിങ്ങളുടെ ധാരണ ഉറപ്പാക്കാൻ പ്രായോഗിക അസൈൻമെന്റും ഇതിലുണ്ട്.

ദീർഘകാല ഓപ്പറേഷനുകൾക്കിടെ സെർവറിൽ നിന്ന് ക്ലയന്റിലേക്ക് അയയ്ക്കുന്ന തത്സമയ സന്ദേശങ്ങളാണ് പുരോഗതി അറിയിപ്പുകൾ. മുഴുവൻ പ്രക്രിയയും പൂർത്തിയാകുന്നതുവരെ കാത്തിരിക്കുന്നതിനുപകരം, നിലവിലെ നിലയെക്കുറിച്ച് സെർവർ ക്ലയന്റിനെ അറിയിച്ചുകൊണ്ടിരിക്കും. ഇത് സുതാര്യതയും ഉപയോക്തൃ അനുഭവവും മെച്ചപ്പെടുത്തുകയും ഡീബഗ്ഗിങ് എളുപ്പമാക്കുകയും ചെയ്യുന്നു.

**ഉദാഹരണം:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### പുരോഗതി അറിയിപ്പുകൾ എങ്ങനെ നടപ്പാക്കാം

MCP-യിൽ പുരോഗതി അറിയിപ്പുകൾ നടപ്പാക്കുന്നത് ഇങ്ങനെയാണ്:

- **സെർവറിൽ:** ഉപയോഗിക്കുക `ctx.report_progress(progress, total, message)` ഓരോ ഇനവും പ്രോസസ്സ് ചെയ്യുമ്പോൾ, അന്തിമ ഫലം നൽകുന്നതിന് മുമ്പ്
  .
- **ക്ലയന്റിൽ:** അറിയിപ്പുകൾ എത്തുമ്പോൾ അവ കേൾക്കുകയും പ്രദർശിപ്പിക്കുകയും ചെയ്യുന്ന ഒരു സന്ദേശ ഹാൻഡ്‌ലർ നടപ്പാക്കുക. ഈ ഹാൻഡ്‌ലർ അറിയിപ്പുകളെയും അന്തിമ ഫലത്തെയും വേർതിരിച്ചറിയുന്നു.

ഈ [പരിശീലനത്തിൽ](#exercise-consume-request-scoped-progress) പൂർണ്ണമായ
Python ക്ലയന്റും അതിന്റെ സെർവറിലേക്കുള്ള ലിങ്കും ഉൾപ്പെടുന്നു.

## സുരക്ഷാ പരിഗണനകൾ

ഏതൊരു സെർവറും നടപ്പാക്കുമ്പോൾ സുരക്ഷയ്ക്ക് ഏറ്റവും ഉയർന്ന മുൻഗണന നൽകണം; MCP-യിലെ Streamable HTTP പോലുള്ള HTTP-അധിഷ്ഠിത ട്രാൻസ്‌പോർട്ടുകൾ ഉപയോഗിക്കുമ്പോൾ പ്രത്യേകിച്ചും.

HTTP-അധിഷ്ഠിത ട്രാൻസ്‌പോർട്ടുകളുള്ള MCP സെർവറുകൾ നടപ്പാക്കുമ്പോൾ, ഒന്നിലധികം ആക്രമണ സാധ്യതകളും സംരക്ഷണ സംവിധാനങ്ങളും ശ്രദ്ധാപൂർവം പരിഗണിക്കേണ്ടതിനാൽ സുരക്ഷ പരമപ്രധാനമാണ്.

### അവലോകനം

HTTP വഴി MCP സെർവറുകൾ തുറന്നുകാട്ടുമ്പോൾ സുരക്ഷ നിർണായകമാണ്. Streamable HTTP പുതിയ ആക്രമണ സാധ്യതകൾ സൃഷ്ടിക്കുന്നതിനാൽ ശ്രദ്ധാപൂർവമായ ക്രമീകരണം ആവശ്യമാണ്.

സുരക്ഷയുമായി ബന്ധപ്പെട്ട പ്രധാന പരിഗണനകൾ ഇവയാണ്:

- **Host, Origin പരിശോധന**: HTTP host-ഉം ഏതെങ്കിലും `Origin`
  ഹെഡറും ട്രാൻസ്‌പോർട്ട് ആവശ്യപ്പെടുന്നതുപോലെ പരിശോധിച്ച് DNS rebinding-നെതിരെ സംരക്ഷിക്കുക.
  Origin പരിശോധനകൾ പ്രാമാണീകരണമല്ല; ബ്രൗസർ അല്ലാത്ത ക്ലയന്റുകൾക്ക് ഈ ഹെഡർ ഒഴിവാക്കാനാകും.
- **ലൂപ്പ്‌ബാക്കിൽ ബന്ധിപ്പിക്കൽ**: പ്രാദേശിക വികസനത്തിനായി, ലൂപ്പ്‌ബാക്ക് വിലാസത്തിൽ ബൈൻഡ് ചെയ്യുക
  ഉദാഹരണത്തിന് `127.0.0.1` പൊതു ഇന്റർഫേസിനു പകരം.
- **പ്രാമാണീകരണം**: പ്രാമാണീകരണം നടപ്പാക്കുക (ഉദാ., API കീകൾ, OAuth) പ്രൊഡക്ഷൻ വിന്യാസങ്ങൾക്കായി.
- **CORS**: Cross-Origin Resource Sharing ക്രമീകരിക്കുക (CORS) പ്രവേശനം നിയന്ത്രിക്കുന്ന നയങ്ങൾ.
- **HTTPS**: ട്രാഫിക് എൻക്രിപ്റ്റ് ചെയ്യാൻ പ്രൊഡക്ഷനിൽ HTTPS ഉപയോഗിക്കുക.

### മികച്ച രീതികൾ

കൂടാതെ, MCP സ്ട്രീമിംഗ് സെർവറിൽ സുരക്ഷ നടപ്പാക്കുമ്പോൾ പിന്തുടരേണ്ട ചില മികച്ച രീതികൾ ഇവയാണ്:

- പരിശോധനയില്ലാതെ വരുന്ന അഭ്യർത്ഥനകളെ ഒരിക്കലും വിശ്വസിക്കരുത്.
- ക്രെഡൻഷ്യലുകളോ സംവേദനക്ഷമമായ ഇൻപുട്ടുകളോ ലോഗ് ചെയ്യാതെ ആക്‌സസും പിശകുകളും നിരീക്ഷിക്കുക.
- സുരക്ഷാ ദൗർബല്യങ്ങൾ പരിഹരിക്കുന്നതിന് ഡിപെൻഡൻസികൾ പതിവായി അപ്‌ഡേറ്റ് ചെയ്യുക.

### വെല്ലുവിളികൾ

MCP സ്ട്രീമിംഗ് സെർവറുകളിൽ സുരക്ഷ നടപ്പാക്കുമ്പോൾ ചില വെല്ലുവിളികൾ നേരിടേണ്ടിവരും:

- സുരക്ഷയും വികസനത്തിന്റെ ലാളിത്യവും തമ്മിൽ സന്തുലനം പാലിക്കൽ
- വിവിധ ക്ലയന്റ് പരിതസ്ഥിതികളുമായുള്ള അനുയോജ്യത ഉറപ്പാക്കൽ

## SSE-യിൽ നിന്ന് Streamable HTTP-യിലേക്കുള്ള അപ്‌ഗ്രേഡ്

പഴയ HTTP+SSE ട്രാൻസ്‌പോർട്ട് ഉപയോഗിക്കുന്ന ആപ്ലിക്കേഷനുകൾക്കായി, Streamable
HTTP-ലേക്ക് മാറുക. Server-Sent Events (SSE) Streamable HTTP-യിലെ പ്രതികരണ ഫോർമാറ്റായി തുടരും.

### എന്തിന് അപ്‌ഗ്രേഡ് ചെയ്യണം?

റിമോട്ട് MCP സെർവറുകൾക്കായി ആധുനിക Streamable HTTP ഉപയോഗിക്കുക. POST പ്രതികരണത്തിൽ
പുരോഗതി അറിയിക്കാൻ SSE ഇപ്പോഴും ഉപയോഗിക്കാം; എന്നാൽ അതുകൊണ്ട് ഒഴിവാക്കിയ
പ്രത്യേക HTTP+SSE ട്രാൻസ്‌പോർട്ടോ പ്രോട്ടോക്കോൾ സെഷനോ നിലനിർത്തേണ്ടതില്ല.

### മൈഗ്രേഷൻ ഘട്ടങ്ങൾ

HTTP+SSE-യിൽ നിന്ന് Streamable HTTP-യിലേക്ക് മൈഗ്രേറ്റ് ചെയ്യേണ്ടത് ഇങ്ങനെയാണ്:

- **സെർവർ അപ്‌ഡേറ്റ് ചെയ്യുക** റെപ്പോസിറ്ററിയിൽ ഉൾപ്പെടുത്തിയിരിക്കുന്ന സൊല്യൂഷനിൽ കാണിച്ചിരിക്കുന്ന സ്റ്റേറ്റ്ലെസ് HTTP ആപ്പിലേക്ക്.
- **ക്ലയന്റിനെ പിൻ ചെയ്യുക** പതിപ്പിൽ `2026-07-28` കൂടാതെ യഥാർത്ഥ ശേഷികൾ വ്യക്തമായി കണ്ടെത്തുക.
- **പുരോഗതി callback ചേർക്കുക** ദീർഘനേരം പ്രവർത്തിക്കുന്ന ഓരോ ടൂൾ കോളിലേക്കും.
- **വയർ കരാർ പരിശോധിക്കുക**: അഭ്യർത്ഥന മെറ്റാഡാറ്റ, റൂട്ടിംഗ് ഹെഡറുകൾ, പൂർണ്ണ ഫലങ്ങൾ,
  പിന്തുണയ്ക്കാത്ത പതിപ്പ് പിശകുകൾ, Host/Origin പരിശോധനകൾ എന്നിവ.

### അനുയോജ്യത നിലനിർത്തൽ

ഈ മാതൃകകൾ പഴയ രീതിയിലുള്ള നെഗോഷ്യേഷൻ നിശ്ശബ്ദമായി താഴ്ന്ന പതിപ്പിലേക്ക് മാറ്റുന്നതിനുപകരം നിരസിക്കുന്നു.
ക്ലയന്റുകളും സെർവറുകളും ഒരുമിച്ച് മൈഗ്രേറ്റ് ചെയ്യുക. വേറിട്ടൊരു പ്രൊഡക്ഷൻ അനുയോജ്യത
എൻഡ്‌പോയിന്റ് ആവശ്യമാണെങ്കിൽ, അതിനെ വേർതിരിച്ച് അതിന്റെ പിൻവലിക്കൽ രേഖപ്പെടുത്തുക; അത് ഈ
നിലവിലെ സ്പെസിഫിക്കേഷൻ മാതൃകകളുടെ ഭാഗമല്ല.

### വെല്ലുവിളികൾ

മൈഗ്രേഷൻ സമയത്ത് താഴെപ്പറയുന്ന വെല്ലുവിളികൾ പരിഹരിക്കുന്നുവെന്ന് ഉറപ്പാക്കുക:

- എല്ലാ ക്ലയന്റുകളും അപ്‌ഡേറ്റ് ചെയ്യുന്നുവെന്ന് ഉറപ്പാക്കൽ
- അറിയിപ്പുകൾ കൈമാറുന്നതിലെ വ്യത്യാസങ്ങൾ കൈകാര്യം ചെയ്യൽ

### അസൈൻമെന്റ്: നിങ്ങളുടെ സ്വന്തം സ്ട്രീമിംഗ് MCP ആപ്പ് നിർമ്മിക്കുക

**സാഹചര്യം:**
സെർവർ ഇനങ്ങളുടെ ഒരു പട്ടിക പ്രോസസ്സ് ചെയ്യുകയും പ്രോസസ്സ് ചെയ്യുന്ന ഓരോ ഇനത്തിനും അറിയിപ്പ് (ഉദാ. ഫയലുകൾ അല്ലെങ്കിൽ ഡോക്യുമെന്റുകൾ) അയയ്ക്കുകയും ചെയ്യുന്ന ഒരു MCP സെർവറും ക്ലയന്റും നിർമ്മിക്കുക. അറിയിപ്പുകൾ എത്തുന്നതിനനുസരിച്ച് ക്ലയന്റ് ഓരോന്നും പ്രദർശിപ്പിക്കണം.

**ഘട്ടങ്ങൾ:**

1. ഒരു പട്ടിക പ്രോസസ്സ് ചെയ്യുകയും ഓരോ ഇനത്തിനും അറിയിപ്പുകൾ അയയ്ക്കുകയും ചെയ്യുന്ന സെർവർ ടൂൾ നടപ്പിലാക്കുക.
2. അപ്‌ഡേറ്റുകൾ പ്രദർശിപ്പിക്കാൻ ഓരോ കോളിനും സ്വന്തമായ പുരോഗതി callback ഉള്ള ക്ലയന്റ് നടപ്പിലാക്കുക.
3. സെർവറും ക്ലയന്റും പ്രവർത്തിപ്പിച്ച്, അറിയിപ്പുകൾ നിരീക്ഷിച്ച് നിങ്ങളുടെ നടപ്പാക്കൽ പരിശോധിക്കുക.

[സൊല്യൂഷൻ](./solution/README.md)

## സംഗ്രഹം

Streamable HTTP സ്വയംപൂർണ്ണമായ അഭ്യർത്ഥനകൾ അയയ്ക്കുകയും അഭ്യർത്ഥന പ്രവർത്തിച്ചുകൊണ്ടിരിക്കുമ്പോൾ പുരോഗതി
അറിയിപ്പുകൾ തിരികെ നൽകുകയും ചെയ്യാം. ലോക്കൽ loopback ഉദാഹരണങ്ങൾ റിമോട്ട് വിന്യാസത്തിന് മുമ്പ്
കൂടുതൽ സുരക്ഷാ നിയന്ത്രണങ്ങൾ ആവശ്യപ്പെടുന്നു.

## നിങ്ങളുടെ അറിവ് പരിശോധിക്കുക

അഭ്യർത്ഥന-പരിധിയിലുള്ള പുരോഗതി അറിയിപ്പുകൾ എവിടെയാണ് എത്തുന്നത്? അവ സൃഷ്ടിച്ച അഭ്യർത്ഥനയുടെ
പ്രതികരണ സ്ട്രീമിൽ, അന്തിമ പ്രതികരണത്തിന് മുമ്പ്.

## കൂടുതൽ വായനയും അടുത്ത ഘട്ടങ്ങളും

MCP സ്ട്രീമിംഗിലുള്ള നിങ്ങളുടെ യാത്ര തുടരാനും അറിവ് വികസിപ്പിക്കാനും, കൂടുതൽ നൂതനമായ ആപ്ലിക്കേഷനുകൾ നിർമ്മിക്കുന്നതിനുള്ള അധിക വിഭവങ്ങളും നിർദ്ദേശിച്ച അടുത്ത ഘട്ടങ്ങളും ഈ വിഭാഗം നൽകുന്നു.

### കൂടുതൽ വായന

- [Microsoft: .NET-ൽ HTTP പ്രതികരണ സ്ട്രീമുകൾ വായിക്കുക](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: Server-Sent Events (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: ASP.NET Core-ലെ CORS](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: സ്ട്രീമിംഗ് അഭ്യർത്ഥനകൾ](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### അടുത്തത് എന്ത്?

- തത്സമയ അനലിറ്റിക്സ്, ചാറ്റ്, അല്ലെങ്കിൽ സഹകരണ എഡിറ്റിംഗ് എന്നിവയ്ക്കായി സ്ട്രീമിംഗ് ഉപയോഗിക്കുന്ന കൂടുതൽ നൂതനമായ MCP ടൂളുകൾ നിർമ്മിക്കാൻ ശ്രമിക്കുക.
- ഫ്രണ്ട്‌എൻഡ് ഫ്രെയിംവർക്കുകളുമായി MCP സ്ട്രീമിംഗ് സംയോജിപ്പിക്കുന്നത് പര്യവേക്ഷണം ചെയ്യുക (React, Vue മുതലായവ) തത്സമയ UI അപ്‌ഡേറ്റുകൾക്കായി.
- അടുത്തത്: [MCP Inspector ഉപയോഗിച്ച് ഡീബഗ്ഗിംഗ്](../13-mcp-inspector/README.md).
- ഐച്ഛികം: [Microsoft Foundry Toolkit ഉപയോഗിക്കുക](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->