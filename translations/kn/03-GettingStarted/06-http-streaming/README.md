# Model Context Protocol ಜೊತೆಗೆ ಸ್ಟ್ರೀಮ್ ಮಾಡಬಹುದಾದ HTTP (MCP)

ಈ ಪಾಠವು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ಮಟ್ಟ:** ಆರಂಭಿಕ. **ಯೋಜಿತ ಸಮಯ:** ಸೆಟಪ್ ಹೊರತುಪಡಿಸಿ 45–90 ನಿಮಿಷಗಳು.
**ಪೂರ್ವಾಪೇಕ್ಷೆ:** [stdio ಸಾರಿಗೆ](../05-stdio-server/README.md) ಮತ್ತು
HTTP ಕುರಿತು ಮೂಲಭೂತ ಪರಿಚಯ.

**ಕ್ರಮ:** [ಹಿಂದಿನದು: stdio ಸಾರಿಗೆ](../05-stdio-server/README.md) |
[ಮುಂದಿನದು: MCP Inspector](../13-mcp-inspector/README.md).

ಈ ಪಾಠವು Streamable HTTP ಮೂಲಕ ಸ್ಟ್ರೀಮಿಂಗ್ ಅನ್ನು ಪರಿಚಯಿಸುತ್ತದೆ. ಸ್ಥಳೀಯ ಉದಾಹರಣೆಗಳು
ಲೂಪ್‌ಬ್ಯಾಕ್‌ನಲ್ಲಿ HTTP ಬಳಸುತ್ತವೆ; ದೂರಸ್ಥ ನಿಯೋಜನೆಗೆ HTTPS ಮತ್ತು ಸೂಕ್ತ ದೃಢೀಕರಣ
ಹಾಗೂ ನೆಟ್‌ವರ್ಕ್ ನಿಯಂತ್ರಣಗಳು ಬೇಕಾಗುತ್ತವೆ. ನೀವು ಸಾರಿಗೆಗಳು, ಪ್ರಗತಿ ಅಧಿಸೂಚನೆಗಳು ಮತ್ತು
ಹಳೆಯ HTTP+SSE ಸಾರಿಗೆಯಿಂದ ವಲಸೆಯನ್ನು ಅನ್ವೇಷಿಸುವಿರಿ.

## ನೀವು ಕಲಿಯುವುದು

- ನಿಯೋಜನೆಗಾಗಿ stdio ಮತ್ತು Streamable HTTP ನಡುವೆ ಆಯ್ಕೆ ಮಾಡುವುದು.
- ವಿನಂತಿಯ ವ್ಯಾಪ್ತಿಯ ಪ್ರಗತಿ ಅಧಿಸೂಚನೆಗಳನ್ನು ವಿವರಿಸುವುದು.
- ಸ್ಥಳೀಯ HTTP ಉದಾಹರಣೆಯನ್ನು ಚಲಾಯಿಸಿ, ದೂರಸ್ಥ ನಿಯೋಜನೆಗೆ ಬೇಕಾದ ನಿಯಂತ್ರಣಗಳನ್ನು ಗುರುತಿಸುವುದು.

> [!NOTE]
> ಭಂಡಾರದಲ್ಲಿ ಸೇರಿಸಲಾದ ಪರಿಹಾರಗಳು ಗುರಿಯಾಗಿರಿಸುವುದು **MCP Specification `2026-07-28`**.
> ಪ್ರಸ್ತುತ Streamable HTTP ವಿನಂತಿಗಳು ಸ್ವಯಂಪೂರ್ಣವಾಗಿರುತ್ತವೆ
> POST ವಿನಂತಿಗಳು ಮತ್ತು `MCP-Protocol-Version` ಮತ್ತು `Mcp-Method` ಹೆಡರ್‌ಗಳು, ಜೊತೆಗೆ
> `Mcp-Name` ಅಗತ್ಯವಿದ್ದಲ್ಲಿ. ನೋಡಿ
> [MCPಯಲ್ಲಿ ಏನು ಬದಲಾಗಿದೆ: 2026-07-28ರ Specification](../../01-CoreConcepts/mcp-2026-07-28.md)
> ಹೊಸ ಅನುಷ್ಠಾನದಲ್ಲಿ ಈ ಉದಾಹರಣೆಗಳನ್ನು ಬಳಸುವ ಮೊದಲು.

## MCPಯಲ್ಲಿ ಸಾರಿಗೆ ವಿಧಾನಗಳು ಮತ್ತು ಸ್ಟ್ರೀಮಿಂಗ್

ಕ್ಲೈಂಟ್‌ಗಳು ಮತ್ತು ಸರ್ವರ್‌ಗಳ ನಡುವಿನ ನೈಜ-ಸಮಯದ ಸಂವಹನಕ್ಕಾಗಿ ಸ್ಟ್ರೀಮಿಂಗ್ ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಒದಗಿಸುವಲ್ಲಿ MCPಯಲ್ಲಿ ಲಭ್ಯವಿರುವ ವಿವಿಧ ಸಾರಿಗೆ ವಿಧಾನಗಳು ಮತ್ತು ಅವುಗಳ ಪಾತ್ರವನ್ನು ಈ ವಿಭಾಗವು ಪರಿಶೀಲಿಸುತ್ತದೆ.

### ಸಾರಿಗೆ ವಿಧಾನ ಎಂದರೇನು?

ಕ್ಲೈಂಟ್ ಮತ್ತು ಸರ್ವರ್ ನಡುವೆ ಡೇಟಾವನ್ನು ಹೇಗೆ ವಿನಿಮಯ ಮಾಡಲಾಗುತ್ತದೆ ಎಂಬುದನ್ನು ಸಾರಿಗೆ ವಿಧಾನವು ನಿರ್ಧರಿಸುತ್ತದೆ. ವಿಭಿನ್ನ ಪರಿಸರಗಳು ಮತ್ತು ಅಗತ್ಯಗಳಿಗೆ ಹೊಂದಿಕೊಳ್ಳಲು MCP ಹಲವು ಸಾರಿಗೆ ಪ್ರಕಾರಗಳನ್ನು ಬೆಂಬಲಿಸುತ್ತದೆ:

- **stdio**: ಪ್ರಮಾಣಿತ ಇನ್‌ಪುಟ್/ಔಟ್‌ಪುಟ್; ಸ್ಥಳೀಯ ಮತ್ತು CLI ಆಧಾರಿತ ಸಾಧನಗಳಿಗೆ ಸೂಕ್ತ. ಸರಳವಾದರೂ ವೆಬ್ ಅಥವಾ ಕ್ಲೌಡ್‌ಗೆ ಸೂಕ್ತವಲ್ಲ.
- **HTTP+SSE**: ಹಳೆಯ ದೂರಸ್ಥ ಸಾರಿಗೆ; MCPಯಲ್ಲಿ ಬಳಕೆಯಿಂದ ಹಿಂಪಡೆಯಲಾಗಿದೆ `2025-03-26`
    ಮತ್ತು ಅದರ ಬದಲಿಗೆ Streamable HTTP ಬಂದಿದೆ. ಹೊಸ ಅನುಷ್ಠಾನಗಳಲ್ಲಿ ಇದನ್ನು ಬಳಸಬೇಡಿ.
- **Streamable HTTP**: ಅಧಿಸೂಚನೆಗಳನ್ನು ಬೆಂಬಲಿಸುವ ಮತ್ತು ಉತ್ತಮ ವಿಸ್ತರಣಾಶೀಲತೆಯನ್ನು ಒದಗಿಸುವ ಆಧುನಿಕ HTTP ಆಧಾರಿತ ಸ್ಟ್ರೀಮಿಂಗ್ ಸಾರಿಗೆ. ಹೆಚ್ಚಿನ ಉತ್ಪಾದನಾ ಮತ್ತು ಕ್ಲೌಡ್ ಬಳಕೆಗಳಿಗೆ ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ.

### ಹೋಲಿಕೆ ಕೋಷ್ಟಕ

ಈ ಸಾರಿಗೆ ವಿಧಾನಗಳ ನಡುವಿನ ವ್ಯತ್ಯಾಸಗಳನ್ನು ತಿಳಿಯಲು ಕೆಳಗಿನ ಹೋಲಿಕೆ ಕೋಷ್ಟಕವನ್ನು ನೋಡಿ:

| ಸಾರಿಗೆ | ಸ್ಥಿತಿ | ಅಧಿಸೂಚನೆಗಳು | ಸಾಮಾನ್ಯ ಬಳಕೆ |
|---|---|---|---|
| stdio | ಪ್ರಸ್ತುತ | ಹೌದು | ಸ್ಥಳೀಯ ಉಪಪ್ರಕ್ರಿಯೆಗಳು |
| HTTP+SSE | ಬಳಕೆಯಿಂದ ಹಿಂಪಡೆಯಲಾಗಿದೆ | ಹೌದು | ಪಾರಂಪರಿಕ ದೂರಸ್ಥ ಅನುಷ್ಠಾನಗಳು |
| Streamable HTTP | ಪ್ರಸ್ತುತ | ಹೌದು | ದೂರಸ್ಥ ಮತ್ತು ಕ್ಲೌಡ್ ಸರ್ವರ್‌ಗಳು |

> **ಸಲಹೆ:** ಸರಿಯಾದ ಸಾರಿಗೆಯನ್ನು ಆಯ್ಕೆ ಮಾಡುವುದು ಕಾರ್ಯಕ್ಷಮತೆ, ವಿಸ್ತರಣಾಶೀಲತೆ ಮತ್ತು ಬಳಕೆದಾರ ಅನುಭವದ ಮೇಲೆ ಪರಿಣಾಮ ಬೀರುತ್ತದೆ. **Streamable HTTP** ಆಧುನಿಕ, ವಿಸ್ತರಣಾಶೀಲ ಮತ್ತು ಕ್ಲೌಡ್‌ಗೆ ಸಿದ್ಧವಾದ ಅಪ್ಲಿಕೇಶನ್‌ಗಳಿಗೆ ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ.

ಪ್ರಮಾಣಿತ ಸಾರಿಗೆಗಳು stdio ಮತ್ತು Streamable HTTP. HTTP+SSE ಕಾಣಿಸಿಕೊಳ್ಳುವುದು
ಹಳೆಯ ಉದಾಹರಣೆಗಳಲ್ಲಿ ಮಾತ್ರ.

## ಸ್ಟ್ರೀಮಿಂಗ್: ಪರಿಕಲ್ಪನೆಗಳು ಮತ್ತು ಪ್ರೇರಣೆ

ಪರಿಣಾಮಕಾರಿ ನೈಜ-ಸಮಯದ ಸಂವಹನ ವ್ಯವಸ್ಥೆಗಳನ್ನು ಅನುಷ್ಠಾನಗೊಳಿಸಲು ಸ್ಟ್ರೀಮಿಂಗ್‌ನ ಮೂಲಭೂತ ಪರಿಕಲ್ಪನೆಗಳು ಮತ್ತು ಅದರ ಹಿಂದಿನ ಪ್ರೇರಣೆಗಳನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವುದು ಅತ್ಯಗತ್ಯ.

**ಸ್ಟ್ರೀಮಿಂಗ್** ನೆಟ್‌ವರ್ಕ್ ಪ್ರೋಗ್ರಾಮಿಂಗ್‌ನಲ್ಲಿನ ಒಂದು ತಂತ್ರ. ಸಂಪೂರ್ಣ ಪ್ರತಿಕ್ರಿಯೆ ಸಿದ್ಧವಾಗುವವರೆಗೆ ಕಾಯುವ ಬದಲು, ಡೇಟಾವನ್ನು ಸಣ್ಣ, ನಿರ್ವಹಿಸಬಹುದಾದ ಭಾಗಗಳಾಗಿ ಅಥವಾ ಘಟನೆಗಳ ಸರಣಿಯಾಗಿ ಕಳುಹಿಸಲು ಮತ್ತು ಸ್ವೀಕರಿಸಲು ಇದು ಅವಕಾಶ ನೀಡುತ್ತದೆ. ಇದು ವಿಶೇಷವಾಗಿ ಉಪಯುಕ್ತವಾಗಿರುವ ಸಂದರ್ಭಗಳು:

- ದೊಡ್ಡ ಫೈಲ್‌ಗಳು ಅಥವಾ ಡೇಟಾಸೆಟ್‌ಗಳು.
- ನೈಜ-ಸಮಯದ ನವೀಕರಣಗಳು (ಉದಾ., ಚಾಟ್, ಪ್ರಗತಿ ಪಟ್ಟಿಗಳು).
- ಬಳಕೆದಾರರಿಗೆ ಮಾಹಿತಿ ನೀಡುತ್ತಾ ಇರಬೇಕಾದ ದೀರ್ಘಕಾಲ ನಡೆಯುವ ಗಣನೆಗಳು.

ಉನ್ನತ ಮಟ್ಟದಲ್ಲಿ ಸ್ಟ್ರೀಮಿಂಗ್ ಕುರಿತು ತಿಳಿಯಬೇಕಾದದ್ದು ಇಲ್ಲಿದೆ:

- ಡೇಟಾವನ್ನು ಒಂದೇ ಬಾರಿಗೆ ಅಲ್ಲ, ಹಂತ ಹಂತವಾಗಿ ತಲುಪಿಸಲಾಗುತ್ತದೆ.
- ಡೇಟಾ ಬಂದಂತೆ ಕ್ಲೈಂಟ್ ಅದನ್ನು ಪ್ರಕ್ರಿಯೆಗೊಳಿಸಬಹುದು.
- ಅನುಭವವಾಗುವ ವಿಳಂಬವನ್ನು ಕಡಿಮೆ ಮಾಡಿ ಬಳಕೆದಾರ ಅನುಭವವನ್ನು ಸುಧಾರಿಸುತ್ತದೆ.

### ಸ್ಟ್ರೀಮಿಂಗ್ ಏಕೆ ಬಳಸಬೇಕು?

ಸ್ಟ್ರೀಮಿಂಗ್ ಬಳಸುವ ಕಾರಣಗಳು ಇವು:

- ಬಳಕೆದಾರರಿಗೆ ಕೊನೆಯಲ್ಲಿ ಮಾತ್ರವಲ್ಲ, ತಕ್ಷಣವೇ ಪ್ರತಿಕ್ರಿಯೆ ಸಿಗುತ್ತದೆ
- ನೈಜ-ಸಮಯದ ಅಪ್ಲಿಕೇಶನ್‌ಗಳು ಮತ್ತು ಪ್ರತಿಕ್ರಿಯಾಶೀಲ UIಗಳನ್ನು ಸಾಧ್ಯವಾಗಿಸುತ್ತದೆ
- ನೆಟ್‌ವರ್ಕ್ ಮತ್ತು ಗಣನಾ ಸಂಪನ್ಮೂಲಗಳ ಹೆಚ್ಚು ಸಮರ್ಥ ಬಳಕೆ

### ಉದಾಹರಣೆ: ಪ್ರಸ್ತುತ MCP ಮತ್ತು ಸಾಮಾನ್ಯ HTTP ಸ್ಟ್ರೀಮಿಂಗ್

Python ಉದಾಹರಣೆಯು ಪ್ರಸ್ತುತ MCP ಅನ್ನು ಬಳಸುತ್ತದೆ. ಕೆಳಗಿನ ಸಂಕ್ಷಿಪ್ತ Java WebFlux ಹೋಲಿಕೆಯು
ಸಾಮಾನ್ಯ HTTP ಆಗಿದೆ, **MCP ಅನುಷ್ಠಾನವಲ್ಲ**: ಅದರ GET ಎಂಡ್‌ಪಾಯಿಂಟ್
ಡಿಸ್ಕವರಿ, ಟೂಲ್‌ಗಳು ಅಥವಾ ವಿನಂತಿಯ ಮೆಟಾಡೇಟಾವನ್ನು ಅನುಷ್ಠಾನಗೊಳಿಸುವುದಿಲ್ಲ. ಸಂಪೂರ್ಣ ಪ್ರಸ್ತುತ
Java MCP ಅನುಷ್ಠಾನಗಳಿಗಾಗಿ, ಇದನ್ನು ಬಳಸಿ [ಸರ್ವರ್ ಮತ್ತು ಕ್ಲೈಂಟ್ ಮಾರ್ಗದರ್ಶಿ](solution/java/README.md),
ಇದು ಒಂದು ಟೂಲ್ ಕರೆ ನಡೆಯುವಾಗ ಪ್ರಗತಿಯನ್ನು ವರದಿ ಮಾಡುತ್ತದೆ `calculate` .

#### Python

**ಸರ್ವರ್ (ಅಧಿಕೃತ MCP HTTP ಅಪ್ಲಿಕೇಶನ್ ಬಳಸುವ Python):**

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

**ಕ್ಲೈಂಟ್ (ಅಧಿಕೃತ MCP ಕ್ಲೈಂಟ್ ಬಳಸುವ Python):**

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

ಒಂದು ಸಂಪೂರ್ಣ ಟೂಲ್ ಫಲಿತಾಂಶವನ್ನು ಹಿಂತಿರುಗಿಸುವ ಮೊದಲು ಸರ್ವರ್ ಮೂರು ಪ್ರಗತಿ ಅಧಿಸೂಚನೆಗಳನ್ನು ವರದಿ ಮಾಡುತ್ತದೆ.
SDK POST ಪ್ರತಿಕ್ರಿಯೆಯ ಸ್ಟ್ರೀಮ್ ಅನ್ನು ನಿರ್ವಹಿಸಿ, ಪ್ರಗತಿಯನ್ನು
ಕರೆಗಾಗಿ ಇರುವ ಕಾಲ್‌ಬ್ಯಾಕ್‌ಗೆ ಜೋಡಿಸುತ್ತದೆ. ಇದಕ್ಕೆ `requests` ಅಥವಾ FastAPI ಅವಲಂಬನೆ ಅಗತ್ಯವಿಲ್ಲ.

#### Java

**ಸರ್ವರ್ (Spring Boot ಮತ್ತು Server-Sent Events ಬಳಸುವ Java):**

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

**ಕ್ಲೈಂಟ್ (Spring WebFlux WebClient ಬಳಸುವ Java):**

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

**Java ಅನುಷ್ಠಾನದ ಟಿಪ್ಪಣಿಗಳು:**

- Spring Bootನ ರಿಯಾಕ್ಟಿವ್ ಸ್ಟ್ಯಾಕ್ ಅನ್ನು `Flux` ಸ್ಟ್ರೀಮಿಂಗ್‌ಗಾಗಿ ಬಳಸುತ್ತದೆ
- `ServerSentEvent` ಈವೆಂಟ್ ಪ್ರಕಾರಗಳೊಂದಿಗೆ ರಚನಾತ್ಮಕ ಈವೆಂಟ್ ಸ್ಟ್ರೀಮಿಂಗ್ ಒದಗಿಸುತ್ತದೆ
- `WebClient` ಇದರೊಂದಿಗೆ `bodyToFlux()` ರಿಯಾಕ್ಟಿವ್ ಸ್ಟ್ರೀಮಿಂಗ್ ಬಳಕೆಯನ್ನು ಸಕ್ರಿಯಗೊಳಿಸುತ್ತದೆ
- `delayElements()` ಈವೆಂಟ್‌ಗಳ ನಡುವೆ ಪ್ರಕ್ರಿಯೆಯ ಸಮಯವನ್ನು ಅನುಕರಿಸುತ್ತದೆ
- ಈವೆಂಟ್‌ಗಳಿಗೆ ಈ ರೀತಿಯ ಪ್ರಕಾರಗಳಿರಬಹುದು (`info`, `result`) ಕ್ಲೈಂಟ್ ಉತ್ತಮವಾಗಿ ನಿರ್ವಹಿಸಲು

### ಹೋಲಿಕೆ: ಸಾಂಪ್ರದಾಯಿಕ ಸ್ಟ್ರೀಮಿಂಗ್ ಮತ್ತು MCP ಸ್ಟ್ರೀಮಿಂಗ್

"ಸಾಂಪ್ರದಾಯಿಕ" ರೀತಿಯಲ್ಲಿ ಸ್ಟ್ರೀಮಿಂಗ್ ಹೇಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ ಮತ್ತು MCPಯಲ್ಲಿ ಅದು ಹೇಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ ಎಂಬ ವ್ಯತ್ಯಾಸಗಳನ್ನು ಹೀಗೆ ತೋರಿಸಬಹುದು:

| ವೈಶಿಷ್ಟ್ಯ                | ಸಾಂಪ್ರದಾಯಿಕ HTTP ಸ್ಟ್ರೀಮಿಂಗ್         | MCP ಸ್ಟ್ರೀಮಿಂಗ್ (ಅಧಿಸೂಚನೆಗಳು)      |
|------------------------|-------------------------------|-------------------------------------|
| ಮುಖ್ಯ ಪ್ರತಿಕ್ರಿಯೆ          | ಭಾಗಗಳಾಗಿ                       | ಕೊನೆಯಲ್ಲಿ ಒಂದೇ ಬಾರಿ                      |
| ಪ್ರಗತಿ ನವೀಕರಣಗಳು       | ಡೇಟಾ ಭಾಗಗಳಾಗಿ ಕಳುಹಿಸಲಾಗುತ್ತದೆ           | ಅಧಿಸೂಚನೆಗಳಾಗಿ ಕಳುಹಿಸಲಾಗುತ್ತದೆ               |
| ಕ್ಲೈಂಟ್‌ನ ಅಗತ್ಯಗಳು    | ಸ್ಟ್ರೀಮ್ ಅನ್ನು ಪ್ರಕ್ರಿಯೆಗೊಳಿಸಬೇಕು           | ಪ್ರತಿ ಕರೆಯ SDK ಪ್ರಗತಿ ಕಾಲ್‌ಬ್ಯಾಕ್      |
| ಬಳಕೆಯ ಸಂದರ್ಭ               | ದೊಡ್ಡ ಫೈಲ್‌ಗಳು, AI ಟೋಕನ್ ಸ್ಟ್ರೀಮ್‌ಗಳು | ವಿನಂತಿಯ ವ್ಯಾಪ್ತಿಯ ಪ್ರಗತಿ             |

### ಶಿಫಾರಸುಗಳು

Java `/calculate`
ಹೋಲಿಕೆಯಂತಹ ಸಾಮಾನ್ಯ HTTP ಎಂಡ್‌ಪಾಯಿಂಟ್ ಮತ್ತು MCP ನಡುವೆ ಕ್ಲೈಂಟ್ ಒಪ್ಪಂದದ ಆಧಾರದ ಮೇಲೆ ಆಯ್ಕೆಮಾಡಿ. ಸಾಮಾನ್ಯ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಸರಳ ಡೇಟಾ ಸ್ಟ್ರೀಮ್‌ಗಳಿಗೆ ಸೂಕ್ತವಾಗಬಹುದು; MCP ಪ್ರಗತಿ ಅಧಿಸೂಚನೆಗಳು
ಅಂತಿಮ ಫಲಿತಾಂಶವನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿರಿಸುತ್ತಾ ದೀರ್ಘಕಾಲ ನಡೆಯುವ ಟೂಲ್ ಕರೆಗಳ ಸ್ಥಿತಿಯನ್ನು ವರದಿ ಮಾಡಲು ಸಹಾಯ ಮಾಡುತ್ತವೆ.
ದೀರ್ಘಕಾಲ ನಡೆಯುವ ಟೂಲ್ ಕರೆಗಳ

## MCPಯಲ್ಲಿ ಸ್ಟ್ರೀಮಿಂಗ್

MCPಯಲ್ಲಿ, ಅಂತಿಮ ಟೂಲ್ ಪ್ರತಿಕ್ರಿಯೆಯು ಸಂಪೂರ್ಣ JSON-RPC ಫಲಿತಾಂಶವಾಗಿಯೇ ಉಳಿಯುತ್ತದೆ.
ವಿನಂತಿ ನಡೆಯುತ್ತಿರುವಾಗ, ಅದರ ಪ್ರತಿಕ್ರಿಯೆ ಸ್ಟ್ರೀಮ್‌ನಲ್ಲಿ ಸಾಗಿಸಬಹುದಾದವು
`notifications/progress` ಆ ವಿನಂತಿಯ ಪ್ರಗತಿ ಟೋಕನ್‌ಗೆ ಸಂಬಂಧಿಸಿದ ಸಂದೇಶಗಳು.

### ಇದು ಹೇಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ

ಮುಖ್ಯ ಫಲಿತಾಂಶವನ್ನು ಇನ್ನೂ ಒಂದೇ ಪ್ರತಿಕ್ರಿಯೆಯಾಗಿ ಕಳುಹಿಸಲಾಗುತ್ತದೆ. ಆದರೆ, ಪ್ರಕ್ರಿಯೆಯ ಸಮಯದಲ್ಲಿ ಪ್ರತ್ಯೇಕ ಸಂದೇಶಗಳಾಗಿ ಅಧಿಸೂಚನೆಗಳನ್ನು ಕಳುಹಿಸಿ ಕ್ಲೈಂಟ್‌ಗೆ ನೈಜ ಸಮಯದಲ್ಲಿ ನವೀಕರಣ ನೀಡಬಹುದು. ಕ್ಲೈಂಟ್ ಈ ಅಧಿಸೂಚನೆಗಳನ್ನು ನಿರ್ವಹಿಸಿ ಪ್ರದರ್ಶಿಸಲು ಸಮರ್ಥವಾಗಿರಬೇಕು.

### ಅಭ್ಯಾಸ: ವಿನಂತಿಯ ವ್ಯಾಪ್ತಿಯ ಪ್ರಗತಿಯನ್ನು ಬಳಸುವುದು

ಚಲಾಯಿಸಿ [ಸ್ಥಳೀಯ Python ಸರ್ವರ್](./solution/python/README.md)ಈ ಕ್ಲೈಂಟ್
ಭಂಡಾರದಲ್ಲಿ ಸೇರಿಸಲಾದ `process_files` ಟೂಲ್ ಅನ್ನು ಬಳಸುತ್ತದೆ; ಪ್ರಸ್ತುತ ನಿರ್ದಿಷ್ಟತೆಯನ್ನು ಬಾಹ್ಯ
ಹೋಸ್ಟ್ ಮಾಡಲಾದ ಸೇವೆ ಬೆಂಬಲಿಸುತ್ತದೆ ಎಂದು ಊಹಿಸುವುದಿಲ್ಲ. ಯಾವುದೇ ಡೇಟಾ ಲೂಪ್‌ಬ್ಯಾಕ್‌ನಿಂದ ಹೊರಹೋಗುವುದಿಲ್ಲ.

CPython 3.13.17 ಮತ್ತು ಸಕ್ರಿಯಗೊಳಿಸಿದ ವರ್ಚುವಲ್ ಪರಿಸರದೊಂದಿಗೆ, SDK ಅನ್ನು ಸ್ಥಾಪಿಸಿ:

```sh
python -m pip install "mcp==2.3.0"
```

ಇದನ್ನು ಹೀಗೆ ಉಳಿಸಿ `progress_client.py` ಮತ್ತು ಚಲಾಯಿಸಿ `python progress_client.py`:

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

ಮೂರು ಹೆಚ್ಚಾಗುವ ಪ್ರಗತಿ ನವೀಕರಣಗಳ ನಂತರ ಸಂಪೂರ್ಣ ಫೈಲ್ ಫಲಿತಾಂಶ ಬರುತ್ತದೆ ಎಂದು ನಿರೀಕ್ಷಿಸಿ.
ಸ್ಕ್ರಿಪ್ಟ್ ಇದನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ `is_error` ಏಕೆಂದರೆ HTTP ಯಶಸ್ವಿಯಾದರೂ ಟೂಲ್ ವಿಫಲವಾಗಬಹುದು.
ಪ್ರಗತಿಯು ಈ POST ಪ್ರತಿಕ್ರಿಯೆಗೆ ಸೇರಿದೆ; ನಿರಂತರ ಪ್ರೋಟೋಕಾಲ್ ಸೆಷನ್,
ಸ್ವತಂತ್ರ GET ಸ್ಟ್ರೀಮ್ ಅಥವಾ ಸೆಷನ್ ಗುರುತಿಸುವಿಕೆಯ ಅಗತ್ಯವಿಲ್ಲ.

## ಅಧಿಸೂಚನೆ ಎಂದರೇನು?

ನಾವು "ಅಧಿಸೂಚನೆ" ಎಂದೆವು. MCP ಸಂದರ್ಭದಲ್ಲಿ ಅದರ ಅರ್ಥವೇನು?

ಅಧಿಸೂಚನೆಯು JSON-RPC ಸಂದೇಶವಾಗಿದ್ದು, ಅದರಲ್ಲಿ `id` ಇರುವುದಿಲ್ಲ ಮತ್ತು ಅದು
ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಸ್ವೀಕರಿಸುವುದಿಲ್ಲ. ಪ್ರಗತಿ, ರದ್ದತಿ ಮತ್ತು
ಇತರ ಏಕಮುಖ ಘಟನೆಗಳಿಗಾಗಿ MCP ಅಧಿಸೂಚನೆಗಳನ್ನು ಬಳಸುತ್ತದೆ.

MCPಯಲ್ಲಿ `2026-07-28` ಆರಂಭಿಕ ಹ್ಯಾಂಡ್‌ಶೇಕ್ ಅಥವಾ
`notifications/initialized`ಇಲ್ಲ. SDK ಪ್ರತಿ ಕಾರ್ಯಾಚರಣೆಯಲ್ಲೂ ವಿನಂತಿಯ ಮೆಟಾಡೇಟಾವನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿ ಕಳುಹಿಸುತ್ತದೆ
ಪ್ರತಿ ಕಾರ್ಯಾಚರಣೆಯಲ್ಲೂ.

JSON ಸಂದೇಶವಾಗಿ ಅಧಿಸೂಚನೆ ಹೀಗಿರುತ್ತದೆ:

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

ಆರಂಭಿಕ ವಿನಂತಿಯ ಮೆಟಾಡೇಟಾದಲ್ಲಿ ಕ್ಲೈಂಟ್ ಪ್ರಗತಿ ಟೋಕನ್ ಅನ್ನು ಒದಗಿಸುತ್ತದೆ.
ಟೋಕನ್‌ಗಳನ್ನು ಕೈಯಾರೆ ನಿರ್ಮಿಸುವ ಬದಲು SDK ಪ್ರಗತಿ ಕಾಲ್‌ಬ್ಯಾಕ್‌ಗಳನ್ನು ಬಳಸಿ.
ಪ್ರಗತಿಯು ಹೊರಗಿನ ಚಾನಲ್ ಅಲ್ಲ: ಅದು ಸಕ್ರಿಯ ವಿನಂತಿಗೆ ಸೇರಿದೆ.
ರೋಗನಿರ್ಣಯಕ್ಕಾಗಿ, stdio ಜೊತೆಗೆ stderr ಬಳಸಿ ಅಥವಾ
ಬಳಕೆಯಿಂದ ಹಿಂಪಡೆದ ಪ್ರೋಟೋಕಾಲ್ Logging ವೈಶಿಷ್ಟ್ಯದ ಬದಲಿಗೆ OpenTelemetryಯಂತಹ ರಚನಾತ್ಮಕ ಗಮನಾವಲೋಕನ ಬಳಸಿ.

## MCPಯಲ್ಲಿ ಅಧಿಸೂಚನೆಗಳನ್ನು ಅನುಷ್ಠಾನಗೊಳಿಸುವುದು

MCPಯಲ್ಲಿ ಅಧಿಸೂಚನೆಗಳನ್ನು ಅನುಷ್ಠಾನಗೊಳಿಸಲು, ನೈಜ-ಸಮಯದ ನವೀಕರಣಗಳನ್ನು ನಿರ್ವಹಿಸುವಂತೆ ಸರ್ವರ್ ಮತ್ತು ಕ್ಲೈಂಟ್ ಎರಡೂ ಕಡೆಗಳನ್ನು ಹೊಂದಿಸಬೇಕು. ಇದರಿಂದ ದೀರ್ಘಕಾಲ ನಡೆಯುವ ಕಾರ್ಯಾಚರಣೆಗಳ ಸಮಯದಲ್ಲಿ ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್ ಬಳಕೆದಾರರಿಗೆ ತಕ್ಷಣದ ಪ್ರತಿಕ್ರಿಯೆ ನೀಡಲು ಸಾಧ್ಯವಾಗುತ್ತದೆ.

### ಸರ್ವರ್ ಬದಿ: ಅಧಿಸೂಚನೆಗಳನ್ನು ಕಳುಹಿಸುವುದು

ಮೊದಲು ಸರ್ವರ್ ಬದಿಯಿಂದ ಪ್ರಾರಂಭಿಸೋಣ. MCPಯಲ್ಲಿ, ವಿನಂತಿಗಳನ್ನು ಪ್ರಕ್ರಿಯೆಗೊಳಿಸುವಾಗ ಅಧಿಸೂಚನೆಗಳನ್ನು ಕಳುಹಿಸಬಲ್ಲ ಟೂಲ್‌ಗಳನ್ನು ನೀವು ವ್ಯಾಖ್ಯಾನಿಸುತ್ತೀರಿ. ಕ್ಲೈಂಟ್‌ಗೆ ಸಂದೇಶಗಳನ್ನು ಕಳುಹಿಸಲು ಸರ್ವರ್ ಸಂದರ್ಭ ಆಬ್ಜೆಕ್ಟ್ ಅನ್ನು ಬಳಸುತ್ತದೆ (ಸಾಮಾನ್ಯವಾಗಿ `ctx`) ಸಂದೇಶಗಳನ್ನು ಕ್ಲೈಂಟ್‌ಗೆ ಕಳುಹಿಸಲು.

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

ಈ `process_files` ಟೂಲ್ ಫೈಲ್‌ಗಳನ್ನು ಪ್ರಕ್ರಿಯೆಗೊಳಿಸುವಾಗ ಪ್ರಗತಿಯನ್ನು ವರದಿ ಮಾಡುತ್ತದೆ.
`ctx.report_progress(...)` ಕಳುಹಿಸುತ್ತದೆ `notifications/progress`; ಇದು
ಬಳಕೆಯಿಂದ ಹಿಂಪಡೆದ ಲಾಗಿಂಗ್ ಕಾಲ್‌ಬ್ಯಾಕ್ ಅನ್ನು ಬಳಸುವುದಿಲ್ಲ.

ಪ್ರಗತಿಗಾಗಿ HTTP ಪ್ರತಿಕ್ರಿಯೆ ಸ್ಟ್ರೀಮಿಂಗ್ ಅನ್ನು ಸಕ್ರಿಯವಾಗಿರಿಸಿ ಮತ್ತು
`progress_callback` ಟೂಲ್ ಕರೆ ಮಾಡುವಾಗ ಒದಗಿಸಿ. ಭಂಡಾರದಲ್ಲಿ ಸೇರಿಸಲಾದ ಸರ್ವರ್ ಹೀಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ:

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

ಈ .NET ಉದಾಹರಣೆಯಲ್ಲಿ, `ProcessFiles` ಟೂಲ್‌ಗೆ `[McpServerTool]` ಗುಣಲಕ್ಷಣವನ್ನು ಗುರುತಿಸಲಾಗಿದೆ ಮತ್ತು ಪ್ರತಿ ಫೈಲ್ ಅನ್ನು ಪ್ರಕ್ರಿಯೆಗೊಳಿಸುವಾಗ ಅದು ಕ್ಲೈಂಟ್‌ಗೆ ಮೂರು ಪ್ರಗತಿ ಅಧಿಸೂಚನೆಗಳನ್ನು ಕಳುಹಿಸುತ್ತದೆ. SDK ಸ್ವಯಂಚಾಲಿತವಾಗಿ `IProgress<ProgressNotificationValue>` ಪ್ಯಾರಾಮೀಟರ್ ಅನ್ನು ಸೇರಿಸುತ್ತದೆ (ಅದು ಟೂಲ್‌ನ ಇನ್‌ಪುಟ್ ಸ್ಕೀಮಾದಲ್ಲಿ ಕಾಣಿಸುವುದಿಲ್ಲ), ಮತ್ತು ಪ್ರತಿ `progress.Report(...)` ಕರೆ ಕ್ಲೈಂಟ್‌ಗೆ ಒಂದು `notifications/progress` ಸಂದೇಶವನ್ನು ಕಳುಹಿಸುತ್ತದೆ.

ನಿಮ್ಮ .NET MCP ಸರ್ವರ್‌ನಲ್ಲಿ ಅಧಿಸೂಚನೆಗಳನ್ನು ಸಕ್ರಿಯಗೊಳಿಸಲು, ಇದರಿಂದ Streamable HTTP ಸಾರಿಗೆಯನ್ನು ಬಳಸುತ್ತಿರುವುದನ್ನು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ `ModelContextProtocol.AspNetCore` ಪ್ಯಾಕೇಜ್:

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

### ಕ್ಲೈಂಟ್ ಬದಿ: ಅಧಿಸೂಚನೆಗಳನ್ನು ಸ್ವೀಕರಿಸುವುದು

ಅಧಿಸೂಚನೆಗಳು ಬಂದಂತೆ ಅವುಗಳನ್ನು ಪ್ರಕ್ರಿಯೆಗೊಳಿಸಿ ಪ್ರದರ್ಶಿಸಲು ಕ್ಲೈಂಟ್ ಸಂದೇಶ ಹ್ಯಾಂಡ್ಲರ್ ಅನ್ನು ಅನುಷ್ಠಾನಗೊಳಿಸಬೇಕು.

#### Python

ರಲ್ಲಿ [ಅಭ್ಯಾಸದ ಕ್ಲೈಂಟ್](#exercise-consume-request-scoped-progress),
`show_progress` ಕರೆಗಿನ ಪ್ರಗತಿಯನ್ನು ನಿರ್ವಹಿಸುತ್ತದೆ. ಸ್ಪಷ್ಟವಾದ ವೈರ್ ಡಿಸ್ಕವರಿ ಸರ್ವರ್‌ನ ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಸ್ಥಾಪಿಸುತ್ತದೆ
ಮಾಡುವ ಮೊದಲು `call_tool`; SDK ನವೀಕರಣಗಳನ್ನು
ಆರಂಭಿಕ ವಿನಂತಿಗೆ ಜೋಡಿಸುತ್ತದೆ.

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

ಈ .NET ಉದಾಹರಣೆಯಲ್ಲಿ, ಕ್ಲೈಂಟ್ ಒಂದು `IProgress<ProgressNotificationValue>`
ಹ್ಯಾಂಡ್ಲರ್ ಅನ್ನು `CallToolAsync`ಗೆ ಒದಗಿಸುತ್ತದೆ. SDK ವಿನಂತಿಗೆ ಪ್ರಗತಿ ಟೋಕನ್ ಅನ್ನು ಜೋಡಿಸುತ್ತದೆ
ಮತ್ತು ಹೊಂದುವ `notifications/progress` ಸಂದೇಶಗಳನ್ನು ಆ ಹ್ಯಾಂಡ್ಲರ್‌ಗೆ ರವಾನಿಸುತ್ತದೆ.
ಕಾಲ್‌ಬ್ಯಾಕ್ ವೇಳಾಪಟ್ಟಿಯು ಔಟ್‌ಪುಟ್ ಯಾವಾಗ ಕಾಣಿಸುತ್ತದೆ ಎಂಬುದರ ಮೇಲೆ ಪರಿಣಾಮ ಬೀರಬಹುದು. ಇತರ ಅಧಿಸೂಚನೆ
ಪ್ರಕಾರಗಳಿಗಾಗಿ, ಇದರೊಂದಿಗೆ ಹ್ಯಾಂಡ್ಲರ್ ಅನ್ನು ನೋಂದಾಯಿಸಬಹುದು `client.RegisterNotificationHandler(...)`.

Streamable HTTPಗಾಗಿ, ಪ್ರತಿಕ್ರಿಯೆ ಸ್ಟ್ರೀಮಿಂಗ್ ಅನ್ನು ಸಕ್ರಿಯವಾಗಿರಿಸಿ ಮತ್ತು ವಿನಂತಿಯಲ್ಲಿ ಪ್ರಗತಿ
ಕಾಲ್‌ಬ್ಯಾಕ್ ಒದಗಿಸಿ. stdio ಕೂಡ ಅಧಿಸೂಚನೆಗಳನ್ನು ಬೆಂಬಲಿಸುತ್ತದೆ.

## ಪ್ರಗತಿ ಅಧಿಸೂಚನೆಗಳು ಮತ್ತು ಸಂದರ್ಭಗಳು

ಈ ವಿಭಾಗವು MCPಯಲ್ಲಿ ಪ್ರಗತಿ ಅಧಿಸೂಚನೆಗಳ ಪರಿಕಲ್ಪನೆ, ಅವುಗಳ ಮಹತ್ವ ಮತ್ತು Streamable HTTP ಬಳಸಿ ಅವುಗಳನ್ನು ಅನುಷ್ಠಾನಗೊಳಿಸುವ ವಿಧಾನವನ್ನು ವಿವರಿಸುತ್ತದೆ. ನಿಮ್ಮ ತಿಳುವಳಿಕೆಯನ್ನು ಬಲಪಡಿಸಲು ಪ್ರಾಯೋಗಿಕ ಕಾರ್ಯವನ್ನೂ ಇಲ್ಲಿ ಕಾಣಬಹುದು.

ಪ್ರಗತಿ ಅಧಿಸೂಚನೆಗಳು ದೀರ್ಘಕಾಲ ನಡೆಯುವ ಕಾರ್ಯಾಚರಣೆಗಳ ಸಂದರ್ಭದಲ್ಲಿ ಸರ್ವರ್‌ನಿಂದ ಕ್ಲೈಂಟ್‌ಗೆ ಕಳುಹಿಸುವ ನೈಜ-ಸಮಯದ ಸಂದೇಶಗಳಾಗಿವೆ. ಸಂಪೂರ್ಣ ಪ್ರಕ್ರಿಯೆ ಮುಗಿಯುವವರೆಗೆ ಕಾಯುವ ಬದಲು, ಸರ್ವರ್ ಪ್ರಸ್ತುತ ಸ್ಥಿತಿಯ ಕುರಿತು ಕ್ಲೈಂಟ್‌ಗೆ ಮಾಹಿತಿ ನೀಡುತ್ತಿರುತ್ತದೆ. ಇದು ಪಾರದರ್ಶಕತೆ ಮತ್ತು ಬಳಕೆದಾರ ಅನುಭವವನ್ನು ಸುಧಾರಿಸುವುದರ ಜೊತೆಗೆ ಡೀಬಗ್ ಮಾಡುವುದನ್ನೂ ಸುಲಭಗೊಳಿಸುತ್ತದೆ.

**ಉದಾಹರಣೆ:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### ಪ್ರಗತಿ ಅಧಿಸೂಚನೆಗಳನ್ನು ಹೇಗೆ ಅನುಷ್ಠಾನಗೊಳಿಸುವುದು

MCPಯಲ್ಲಿ ಪ್ರಗತಿ ಅಧಿಸೂಚನೆಗಳನ್ನು ಹೀಗೆ ಅನುಷ್ಠಾನಗೊಳಿಸಬಹುದು:

- **ಸರ್ವರ್‌ನಲ್ಲಿ:** ಬಳಸಿ `ctx.report_progress(progress, total, message)` ಹೀಗೆ
  ಪ್ರತಿ ಐಟಂ ಅನ್ನು ಪ್ರಕ್ರಿಯೆಗೊಳಿಸಿದಾಗ, ಅಂತಿಮ ಫಲಿತಾಂಶವನ್ನು ಹಿಂತಿರುಗಿಸುವ ಮೊದಲು.
- **ಕ್ಲೈಂಟ್‌ನಲ್ಲಿ:** ಅಧಿಸೂಚನೆಗಳು ಬಂದಂತೆ ಆಲಿಸಿ ಪ್ರದರ್ಶಿಸುವ ಸಂದೇಶ ಹ್ಯಾಂಡ್ಲರ್ ಅನ್ನು ಅನುಷ್ಠಾನಗೊಳಿಸಿ. ಈ ಹ್ಯಾಂಡ್ಲರ್ ಅಧಿಸೂಚನೆಗಳು ಮತ್ತು ಅಂತಿಮ ಫಲಿತಾಂಶದ ನಡುವಿನ ವ್ಯತ್ಯಾಸವನ್ನು ಗುರುತಿಸುತ್ತದೆ.

ಈ [ಅಭ್ಯಾಸವು](#exercise-consume-request-scoped-progress) ಪೂರ್ಣ
Python ಕ್ಲೈಂಟ್ ಮತ್ತು ಅದರ ಸರ್ವರ್‌ಗೆ ಲಿಂಕ್‌ಗಳನ್ನು ಒಳಗೊಂಡಿದೆ.

## ಭದ್ರತಾ ಪರಿಗಣನೆಗಳು

ಯಾವುದೇ ಸರ್ವರ್ ಅನ್ನು ಅನುಷ್ಠಾನಗೊಳಿಸುವಾಗ ಭದ್ರತೆಗೆ ಅತ್ಯುನ್ನತ ಆದ್ಯತೆ ನೀಡಬೇಕು; ವಿಶೇಷವಾಗಿ MCPಯಲ್ಲಿ Streamable HTTPಯಂತಹ HTTP ಆಧಾರಿತ ಸಾರಿಗೆಗಳನ್ನು ಬಳಸುವಾಗ.

HTTP ಆಧಾರಿತ ಸಾರಿಗೆಗಳೊಂದಿಗೆ MCP ಸರ್ವರ್‌ಗಳನ್ನು ಅನುಷ್ಠಾನಗೊಳಿಸುವಾಗ, ಹಲವು ದಾಳಿ ಮಾರ್ಗಗಳು ಮತ್ತು ರಕ್ಷಣಾ ವ್ಯವಸ್ಥೆಗಳ ಬಗ್ಗೆ ಎಚ್ಚರಿಕೆಯಿಂದ ಗಮನಹರಿಸಬೇಕಾದ ಕಾರಣ ಭದ್ರತೆ ಅತ್ಯಂತ ಮುಖ್ಯವಾಗುತ್ತದೆ.

### ಅವಲೋಕನ

HTTP ಮೂಲಕ MCP ಸರ್ವರ್‌ಗಳನ್ನು ಬಹಿರಂಗಪಡಿಸುವಾಗ ಭದ್ರತೆ ನಿರ್ಣಾಯಕವಾಗಿದೆ. Streamable HTTP ಹೊಸ ದಾಳಿ ಮೇಲ್ಮೈಗಳನ್ನು ಪರಿಚಯಿಸುತ್ತದೆ ಮತ್ತು ಎಚ್ಚರಿಕೆಯ ಸಂರಚನೆಯ ಅಗತ್ಯವಿದೆ.

ಕೆಲವು ಪ್ರಮುಖ ಭದ್ರತಾ ಪರಿಗಣನೆಗಳು ಇಲ್ಲಿವೆ:

- **Host ಮತ್ತು Origin ಪರಿಶೀಲನೆ**: HTTP host ಮತ್ತು ಅಗತ್ಯವಿರುವ ಯಾವುದೇ `Origin`
  ಹೆಡರ್ ಅನ್ನು ಸಾರಿಗೆ ನಿಯಮಗಳಂತೆ ಪರಿಶೀಲಿಸಿ; ಇದು DNS rebinding ವಿರುದ್ಧ ರಕ್ಷಿಸಲು ಸಹಾಯ ಮಾಡುತ್ತದೆ.
  Origin ಪರಿಶೀಲನೆಗಳು ದೃಢೀಕರಣವಲ್ಲ; ಬ್ರೌಸರ್ ಅಲ್ಲದ ಕ್ಲೈಂಟ್‌ಗಳು ಈ ಹೆಡರ್ ಅನ್ನು ಕೈಬಿಡಬಹುದು.
- **ಲೂಪ್‌ಬ್ಯಾಕ್‌ಗೆ ಬದ್ಧಗೊಳಿಸುವುದು**: ಸ್ಥಳೀಯ ಅಭಿವೃದ್ಧಿಗಾಗಿ, ಲೂಪ್‌ಬ್ಯಾಕ್ ವಿಳಾಸಕ್ಕೆ ಬದ್ಧಗೊಳಿಸಿ
  ಉದಾಹರಣೆಗೆ `127.0.0.1` ಸಾರ್ವಜನಿಕ ಇಂಟರ್ಫೇಸ್‌ಗೆ ಬದಲಾಗಿ.
- **ದೃಢೀಕರಣ**: ದೃಢೀಕರಣವನ್ನು ಅನುಷ್ಠಾನಗೊಳಿಸಿ (ಉದಾ., API ಕೀಗಳು, OAuth) ಉತ್ಪಾದನಾ ನಿಯೋಜನೆಗಳಿಗಾಗಿ.
- **CORS**: ಕ್ರಾಸ್-ಒರಿಜಿನ್ ಸಂಪನ್ಮೂಲ ಹಂಚಿಕೆಯನ್ನು ಸಂರಚಿಸಿ (CORS) ಪ್ರವೇಶವನ್ನು ನಿರ್ಬಂಧಿಸುವ ನೀತಿಗಳನ್ನು.
- **HTTPS**: ಟ್ರಾಫಿಕ್ ಅನ್ನು ಎನ್‌ಕ್ರಿಪ್ಟ್ ಮಾಡಲು ಉತ್ಪಾದನೆಯಲ್ಲಿ HTTPS ಬಳಸಿ.

### ಉತ್ತಮ ಅಭ್ಯಾಸಗಳು

ಹೆಚ್ಚುವರಿಯಾಗಿ, ನಿಮ್ಮ MCP ಸ್ಟ್ರೀಮಿಂಗ್ ಸರ್ವರ್‌ನಲ್ಲಿ ಭದ್ರತೆಯನ್ನು ಅನುಷ್ಠಾನಗೊಳಿಸುವಾಗ ಅನುಸರಿಸಬೇಕಾದ ಕೆಲವು ಉತ್ತಮ ಅಭ್ಯಾಸಗಳು ಇಲ್ಲಿವೆ:

- ಪರಿಶೀಲಿಸದೆ ಒಳಬರುವ ವಿನಂತಿಗಳನ್ನು ಎಂದಿಗೂ ನಂಬಬೇಡಿ.
- ರಹಸ್ಯಪದಗಳು ಅಥವಾ ಸೂಕ್ಷ್ಮ ಇನ್‌ಪುಟ್‌ಗಳನ್ನು ಲಾಗ್ ಮಾಡದೆ ಪ್ರವೇಶ ಮತ್ತು ದೋಷಗಳನ್ನು ಮೇಲ್ವಿಚಾರಣೆ ಮಾಡಿ.
- ಭದ್ರತಾ ದುರ್ಬಲತೆಗಳನ್ನು ಸರಿಪಡಿಸಲು ಅವಲಂಬನೆಗಳನ್ನು ನಿಯಮಿತವಾಗಿ ನವೀಕರಿಸಿ.

### ಸವಾಲುಗಳು

MCP ಸ್ಟ್ರೀಮಿಂಗ್ ಸರ್ವರ್‌ಗಳಲ್ಲಿ ಭದ್ರತೆಯನ್ನು ಅನುಷ್ಠಾನಗೊಳಿಸುವಾಗ ಕೆಲವು ಸವಾಲುಗಳನ್ನು ಎದುರಿಸಬೇಕಾಗುತ್ತದೆ:

- ಭದ್ರತೆ ಮತ್ತು ಅಭಿವೃದ್ಧಿಯ ಸರಳತೆಯ ನಡುವೆ ಸಮತೋಲನ ಸಾಧಿಸುವುದು
- ವಿವಿಧ ಕ್ಲೈಂಟ್ ಪರಿಸರಗಳೊಂದಿಗೆ ಹೊಂದಾಣಿಕೆಯನ್ನು ಖಚಿತಪಡಿಸುವುದು

## SSEಯಿಂದ Streamable HTTPಗೆ ಅಪ್‌ಗ್ರೇಡ್ ಮಾಡುವುದು

ಪರಂಪರೆಯ HTTP+SSE ಸಾರಿಗೆಯನ್ನು ಬಳಸುವ ಅಪ್ಲಿಕೇಶನ್‌ಗಳಿಗಾಗಿ, Streamable
HTTP. ಸರ್ವರ್-ಸೆಂಟ್ ಈವೆಂಟ್‌ಗಳು (SSE) Streamable HTTP ಒಳಗೆ ಪ್ರತಿಕ್ರಿಯೆ ಸ್ವರೂಪವಾಗಿ ಉಳಿಯುತ್ತವೆ.

### ಏಕೆ ಅಪ್‌ಗ್ರೇಡ್ ಮಾಡಬೇಕು?

ರಿಮೋಟ್ MCP ಸರ್ವರ್‌ಗಳಿಗಾಗಿ ಆಧುನಿಕ Streamable HTTP ಬಳಸಿ. SSE ಮೂಲಕ
POST ಪ್ರತಿಕ್ರಿಯೆಯಲ್ಲಿ ಪ್ರಗತಿಯನ್ನು ಇನ್ನೂ ಎನ್‌ಕೋಡ್ ಮಾಡಬಹುದು; ಆದರೆ ಅದಕ್ಕಾಗಿ ಅಸಮ್ಮತಿಸಲಾದ
ಸ್ವತಂತ್ರ HTTP+SSE ಸಾರಿಗೆ ಅಥವಾ ಪ್ರೋಟೋಕಾಲ್ ಸೆಷನ್ ಅನ್ನು ಉಳಿಸಿಕೊಳ್ಳುವ ಅಗತ್ಯವಿಲ್ಲ.

### ವಲಸೆ ಹಂತಗಳು

HTTP+SSE ಯಿಂದ Streamable HTTP ಗೆ ವಲಸೆ ಹೋಗುವುದು ಹೀಗೆ:

- **ಸರ್ವರ್ ಅನ್ನು ನವೀಕರಿಸಿ** ರೆಪೊಸಿಟರಿಯಲ್ಲಿ ಸೇರಿಸಿರುವ ಪರಿಹಾರದಲ್ಲಿ ತೋರಿಸಿರುವ ಸ್ಥಿತಿರಹಿತ HTTP ಅಪ್ಲಿಕೇಶನ್‌ಗೆ.
- **ಕ್ಲೈಂಟ್ ಅನ್ನು ನಿಗದಿಪಡಿಸಿ** ಗೆ `2026-07-28` ಮತ್ತು ನಿಜವಾದ ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ಪತ್ತೆಹಚ್ಚಿ.
- **ಪ್ರಗತಿ ಕಾಲ್‌ಬ್ಯಾಕ್ ಅನ್ನು ಲಗತ್ತಿಸಿ** ಪ್ರತಿ ದೀರ್ಘಕಾಲ ನಡೆಯುವ ಟೂಲ್ ಕರೆಯೊಂದಕ್ಕೂ.
- **ವೈರ್ ಒಪ್ಪಂದವನ್ನು ಪರೀಕ್ಷಿಸಿ**: ವಿನಂತಿ ಮೆಟಾಡೇಟಾ, ರೂಟಿಂಗ್ ಹೆಡರ್‌ಗಳು, ಸಂಪೂರ್ಣ ಫಲಿತಾಂಶಗಳು,
  ಬೆಂಬಲಿಸದ ಆವೃತ್ತಿಯ ದೋಷಗಳು ಮತ್ತು Host/Origin ಪರಿಶೀಲನೆಗಳು.

### ಹೊಂದಾಣಿಕೆಯನ್ನು ಕಾಪಾಡುವುದು

ಈ ಮಾದರಿಗಳು ಹಳೆಯ ನೆಗೋಶಿಯೇಷನ್ ಅನ್ನು ಮೌನವಾಗಿ ಕೆಳಮಟ್ಟಕ್ಕೆ ಇಳಿಸುವ ಬದಲು ತಿರಸ್ಕರಿಸುತ್ತವೆ.
ಕ್ಲೈಂಟ್‌ಗಳು ಮತ್ತು ಸರ್ವರ್‌ಗಳನ್ನು ಒಟ್ಟಿಗೆ ವಲಸೆಗೊಳಿಸಿ. ಪ್ರತ್ಯೇಕ ಉತ್ಪಾದನಾ ಹೊಂದಾಣಿಕೆ
ಎಂಡ್‌ಪಾಯಿಂಟ್ ಅಗತ್ಯವಿದ್ದರೆ, ಅದನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿರಿಸಿ ಮತ್ತು ಅದರ ನಿವೃತ್ತಿಯನ್ನು ದಾಖಲಿಸಿ; ಅದು
ಈಗಿನ ಸ್ಪೆಸಿಫಿಕೇಶನ್‌ನ ಮಾದರಿಗಳ ಭಾಗವಲ್ಲ.

### ಸವಾಲುಗಳು

ವಲಸೆಯ ಸಮಯದಲ್ಲಿ ಈ ಕೆಳಗಿನ ಸವಾಲುಗಳನ್ನು ಪರಿಹರಿಸುವುದನ್ನು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ:

- ಎಲ್ಲ ಕ್ಲೈಂಟ್‌ಗಳನ್ನು ನವೀಕರಿಸುವುದು
- ಅಧಿಸೂಚನೆ ತಲುಪಿಸುವಿಕೆಯಲ್ಲಿನ ವ್ಯತ್ಯಾಸಗಳನ್ನು ನಿರ್ವಹಿಸುವುದು

### ಕಾರ್ಯ: ನಿಮ್ಮದೇ ಸ್ಟ್ರೀಮಿಂಗ್ MCP ಅಪ್ಲಿಕೇಶನ್ ನಿರ್ಮಿಸಿ

**ಸನ್ನಿವೇಶ:**
ಸರ್ವರ್ ಐಟಂಗಳ ಪಟ್ಟಿಯನ್ನು ಪ್ರಕ್ರಿಯೆಗೊಳಿಸಿ, ಪ್ರಕ್ರಿಯೆಗೊಳಿಸಿದ ಪ್ರತಿ ಐಟಂಗೂ ಅಧಿಸೂಚನೆ ಕಳುಹಿಸುವ MCP ಸರ್ವರ್ ಮತ್ತು ಕ್ಲೈಂಟ್ ಅನ್ನು ನಿರ್ಮಿಸಿ (ಉದಾ., ಫೈಲ್‌ಗಳು ಅಥವಾ ಡಾಕ್ಯುಮೆಂಟ್‌ಗಳು) ಮತ್ತು ಪ್ರಕ್ರಿಯೆಗೊಳಿಸಿದ ಪ್ರತಿ ಐಟಂಗೂ ಅಧಿಸೂಚನೆ ಕಳುಹಿಸುತ್ತದೆ. ಪ್ರತಿ ಅಧಿಸೂಚನೆ ಬಂದ ತಕ್ಷಣ ಕ್ಲೈಂಟ್ ಅದನ್ನು ಪ್ರದರ್ಶಿಸಬೇಕು.

**ಹಂತಗಳು:**

1. ಪಟ್ಟಿಯನ್ನು ಪ್ರಕ್ರಿಯೆಗೊಳಿಸಿ, ಪ್ರತಿ ಐಟಂಗೂ ಅಧಿಸೂಚನೆಗಳನ್ನು ಕಳುಹಿಸುವ ಸರ್ವರ್ ಟೂಲ್ ಅನ್ನು ಅಳವಡಿಸಿ.
2. ಅಪ್‌ಡೇಟ್‌ಗಳನ್ನು ಪ್ರದರ್ಶಿಸಲು ಪ್ರತಿ ಕರೆಯ ಪ್ರಗತಿ ಕಾಲ್‌ಬ್ಯಾಕ್ ಹೊಂದಿರುವ ಕ್ಲೈಂಟ್ ಅನ್ನು ಅಳವಡಿಸಿ.
3. ಸರ್ವರ್ ಮತ್ತು ಕ್ಲೈಂಟ್ ಎರಡನ್ನೂ ಚಲಾಯಿಸಿ, ಅಧಿಸೂಚನೆಗಳನ್ನು ಗಮನಿಸುವ ಮೂಲಕ ನಿಮ್ಮ ಅಳವಡಿಕೆಯನ್ನು ಪರೀಕ್ಷಿಸಿ.

[ಪರಿಹಾರ](./solution/README.md)

## ಸಾರಾಂಶ

Streamable HTTP ಸ್ವಯಂಪೂರ್ಣ ವಿನಂತಿಗಳನ್ನು ಕಳುಹಿಸುತ್ತದೆ ಮತ್ತು ವಿನಂತಿ ನಡೆಯುತ್ತಿರುವಾಗ ಪ್ರಗತಿ
ಅಧಿಸೂಚನೆಗಳನ್ನು ಹಿಂತಿರುಗಿಸಬಹುದು. ಸ್ಥಳೀಯ ಲೂಪ್‌ಬ್ಯಾಕ್ ಉದಾಹರಣೆಗಳನ್ನು ರಿಮೋಟ್‌ನಲ್ಲಿ ನಿಯೋಜಿಸುವ ಮೊದಲು
ಹೆಚ್ಚುವರಿ ಭದ್ರತಾ ನಿಯಂತ್ರಣಗಳ ಅಗತ್ಯವಿದೆ.

## ನಿಮ್ಮ ತಿಳುವಳಿಕೆಯನ್ನು ಪರಿಶೀಲಿಸಿ

ವಿನಂತಿಗೆ ಸೀಮಿತವಾದ ಪ್ರಗತಿ ಅಧಿಸೂಚನೆಗಳು ಎಲ್ಲಿಗೆ ಬರುತ್ತವೆ? ಅವುಗಳನ್ನು ಸೃಷ್ಟಿಸಿದ ವಿನಂತಿಯ
ಪ್ರತಿಕ್ರಿಯೆ ಸ್ಟ್ರೀಮ್‌ನಲ್ಲಿ, ಅದರ ಅಂತಿಮ ಪ್ರತಿಕ್ರಿಯೆಗೆ ಮೊದಲು.

## ಹೆಚ್ಚಿನ ಓದು ಮತ್ತು ಮುಂದೇನು?

MCP ಸ್ಟ್ರೀಮಿಂಗ್‌ನಲ್ಲಿನ ನಿಮ್ಮ ಪ್ರಯಾಣವನ್ನು ಮುಂದುವರಿಸಲು ಮತ್ತು ನಿಮ್ಮ ಜ್ಞಾನವನ್ನು ವಿಸ್ತರಿಸಲು, ಹೆಚ್ಚು ಸುಧಾರಿತ ಅಪ್ಲಿಕೇಶನ್‌ಗಳನ್ನು ನಿರ್ಮಿಸಲು ಈ ವಿಭಾಗವು ಹೆಚ್ಚುವರಿ ಸಂಪನ್ಮೂಲಗಳು ಮತ್ತು ಮುಂದಿನ ಹಂತಗಳ ಸಲಹೆಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ.

### ಹೆಚ್ಚಿನ ಓದು

- [Microsoft: .NET ನಲ್ಲಿ HTTP ಪ್ರತಿಕ್ರಿಯೆ ಸ್ಟ್ರೀಮ್‌ಗಳನ್ನು ಓದಿ](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: ಸರ್ವರ್-ಸೆಂಟ್ ಈವೆಂಟ್‌ಗಳು (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: ASP.NET Core ನಲ್ಲಿ CORS](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: ಸ್ಟ್ರೀಮಿಂಗ್ ವಿನಂತಿಗಳು](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### ಮುಂದೇನು?

- ನೈಜ-ಸಮಯದ ವಿಶ್ಲೇಷಣೆ, ಚಾಟ್ ಅಥವಾ ಸಹಯೋಗದ ಸಂಪಾದನೆಗಾಗಿ ಸ್ಟ್ರೀಮಿಂಗ್ ಬಳಸುವ ಹೆಚ್ಚು ಸುಧಾರಿತ MCP ಟೂಲ್‌ಗಳನ್ನು ನಿರ್ಮಿಸಲು ಪ್ರಯತ್ನಿಸಿ.
- ಮುಂಭಾಗದ ಫ್ರೇಮ್‌ವರ್ಕ್‌ಗಳೊಂದಿಗೆ MCP ಸ್ಟ್ರೀಮಿಂಗ್ ಅನ್ನು ಸಂಯೋಜಿಸುವುದನ್ನು ಅನ್ವೇಷಿಸಿ (React, Vue ಇತ್ಯಾದಿ) ಲೈವ್ UI ಅಪ್‌ಡೇಟ್‌ಗಳಿಗಾಗಿ.
- ಮುಂದೆ: [MCP Inspector ಬಳಸಿ ಡೀಬಗ್ ಮಾಡುವುದು](../13-mcp-inspector/README.md).
- ಐಚ್ಛಿಕ: [Microsoft Foundry Toolkit ಬಳಸಿ](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->