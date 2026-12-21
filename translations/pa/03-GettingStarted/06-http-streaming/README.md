# Streamable HTTP ਅਤੇ Model Context Protocol (MCP)

ਇਹ ਪਾਠ ਇਸ ਨੂੰ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP ਨਿਰਧਾਰਨ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ਪੱਧਰ:** ਸ਼ੁਰੂਆਤੀ। **ਯੋਜਨਾਬੱਧ ਸਮਾਂ:** 45–90 ਮਿੰਟ, ਸੈੱਟਅੱਪ ਦੇ ਸਮੇਂ ਤੋਂ ਬਿਨਾਂ।
**ਪੂਰਵ-ਲੋੜ:** [stdio ਟ੍ਰਾਂਸਪੋਰਟ](../05-stdio-server/README.md) ਅਤੇ
HTTP ਨਾਲ ਮੁੱਢਲੀ ਜਾਣ-ਪਛਾਣ।

**ਸਿੱਖਣ ਦਾ ਕ੍ਰਮ:** [ਪਿਛਲਾ: stdio ਟ੍ਰਾਂਸਪੋਰਟ](../05-stdio-server/README.md) |
[ਅਗਲਾ: MCP Inspector](../13-mcp-inspector/README.md).

ਇਹ ਪਾਠ Streamable HTTP ਨਾਲ ਸਟ੍ਰੀਮਿੰਗ ਦੀ ਜਾਣ-ਪਛਾਣ ਕਰਾਉਂਦਾ ਹੈ। ਸਥਾਨਕ ਉਦਾਹਰਨਾਂ ਵਿੱਚ
ਲੂਪਬੈਕ ਉੱਤੇ HTTP ਵਰਤਿਆ ਗਿਆ ਹੈ; ਰਿਮੋਟ ਡਿਪਲੌਇਮੈਂਟ ਲਈ HTTPS, ਢੁੱਕਵੇਂ ਅਧਿਕਾਰਕਰਨ
ਅਤੇ ਨੈੱਟਵਰਕ ਨਿਯੰਤਰਣਾਂ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ। ਤੁਸੀਂ ਟ੍ਰਾਂਸਪੋਰਟਾਂ, ਪ੍ਰਗਤੀ ਸੂਚਨਾਵਾਂ ਅਤੇ
ਪੁਰਾਣੇ HTTP+SSE ਟ੍ਰਾਂਸਪੋਰਟ ਤੋਂ ਮਾਈਗ੍ਰੇਸ਼ਨ ਬਾਰੇ ਜਾਣੋਗੇ।

## ਤੁਸੀਂ ਕੀ ਸਿੱਖੋਗੇ

- ਡਿਪਲੌਇਮੈਂਟ ਲਈ stdio ਅਤੇ Streamable HTTP ਵਿਚਕਾਰ ਚੋਣ ਕਰੋ।
- ਬੇਨਤੀ-ਅਧਾਰਿਤ ਪ੍ਰਗਤੀ ਸੂਚਨਾਵਾਂ ਦੀ ਵਿਆਖਿਆ ਕਰੋ।
- ਸਥਾਨਕ HTTP ਉਦਾਹਰਨ ਚਲਾਓ ਅਤੇ ਰਿਮੋਟ ਡਿਪਲੌਇਮੈਂਟ ਲਈ ਲੋੜੀਂਦੇ ਨਿਯੰਤਰਣ ਪਛਾਣੋ।

> [!NOTE]
> ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਸ਼ਾਮਲ ਹੱਲ ਇਸ ਨੂੰ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦੇ ਹਨ **MCP ਨਿਰਧਾਰਨ `2026-07-28`**.
> ਮੌਜੂਦਾ Streamable HTTP ਬੇਨਤੀਆਂ ਆਪਣੇ ਆਪ ਵਿੱਚ ਪੂਰੀਆਂ ਹੁੰਦੀਆਂ ਹਨ
> POST ਬੇਨਤੀਆਂ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ `MCP-Protocol-Version` ਅਤੇ `Mcp-Method` ਹੈਡਰ ਹੁੰਦੇ ਹਨ, ਨਾਲ ਹੀ
> `Mcp-Name` ਜਿੱਥੇ ਲੋੜ ਹੋਵੇ। ਵੇਖੋ
> [MCP ਵਿੱਚ ਕੀ ਬਦਲਿਆ: 2026-07-28 ਦਾ ਨਿਰਧਾਰਨ](../../01-CoreConcepts/mcp-2026-07-28.md)
> ਨਵੀਂ ਇੰਪਲੀਮੈਂਟੇਸ਼ਨ ਵਿੱਚ ਇਹ ਉਦਾਹਰਨਾਂ ਵਰਤਣ ਤੋਂ ਪਹਿਲਾਂ।

## MCP ਵਿੱਚ ਟ੍ਰਾਂਸਪੋਰਟ ਵਿਧੀਆਂ ਅਤੇ ਸਟ੍ਰੀਮਿੰਗ

ਇਸ ਭਾਗ ਵਿੱਚ MCP ਵਿੱਚ ਉਪਲਬਧ ਵੱਖ-ਵੱਖ ਟ੍ਰਾਂਸਪੋਰਟ ਵਿਧੀਆਂ ਅਤੇ ਕਲਾਇੰਟਾਂ ਤੇ ਸਰਵਰਾਂ ਵਿਚਕਾਰ ਰੀਅਲ-ਟਾਈਮ ਸੰਚਾਰ ਲਈ ਸਟ੍ਰੀਮਿੰਗ ਸਮਰੱਥਾਵਾਂ ਯੋਗ ਕਰਨ ਵਿੱਚ ਉਨ੍ਹਾਂ ਦੀ ਭੂਮਿਕਾ ਦੀ ਪੜਚੋਲ ਕੀਤੀ ਗਈ ਹੈ।

### ਟ੍ਰਾਂਸਪੋਰਟ ਵਿਧੀ ਕੀ ਹੁੰਦੀ ਹੈ?

ਟ੍ਰਾਂਸਪੋਰਟ ਵਿਧੀ ਇਹ ਪਰਿਭਾਸ਼ਿਤ ਕਰਦੀ ਹੈ ਕਿ ਕਲਾਇੰਟ ਅਤੇ ਸਰਵਰ ਵਿਚਕਾਰ ਡਾਟਾ ਕਿਵੇਂ ਸਾਂਝਾ ਹੁੰਦਾ ਹੈ। MCP ਵੱਖ-ਵੱਖ ਮਾਹੌਲਾਂ ਅਤੇ ਲੋੜਾਂ ਲਈ ਕਈ ਟ੍ਰਾਂਸਪੋਰਟ ਕਿਸਮਾਂ ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੈ:

- **stdio**: ਮਿਆਰੀ ਇਨਪੁੱਟ/ਅਤੇ ਆਉਟਪੁੱਟ, ਸਥਾਨਕ ਅਤੇ CLI-ਅਧਾਰਿਤ ਟੂਲਾਂ ਲਈ ਢੁੱਕਵਾਂ। ਸਧਾਰਨ ਹੈ, ਪਰ ਵੈੱਬ ਜਾਂ ਕਲਾਊਡ ਲਈ ਢੁੱਕਵਾਂ ਨਹੀਂ।
- **HTTP+SSE**: ਪੁਰਾਣਾ ਰਿਮੋਟ ਟ੍ਰਾਂਸਪੋਰਟ, ਜੋ MCP ਵਿੱਚ `2025-03-26`
    ਨਾਪਸੰਦ ਕੀਤਾ ਗਿਆ ਹੈ ਅਤੇ Streamable HTTP ਨਾਲ ਬਦਲਿਆ ਗਿਆ ਹੈ। ਨਵੀਆਂ ਇੰਪਲੀਮੈਂਟੇਸ਼ਨਾਂ ਵਿੱਚ ਇਸਦੀ ਵਰਤੋਂ ਨਾ ਕਰੋ।
- **Streamable HTTP**: ਆਧੁਨਿਕ HTTP-ਅਧਾਰਿਤ ਸਟ੍ਰੀਮਿੰਗ ਟ੍ਰਾਂਸਪੋਰਟ, ਜੋ ਸੂਚਨਾਵਾਂ ਅਤੇ ਬਿਹਤਰ ਸਕੇਲੇਬਿਲਿਟੀ ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੈ। ਜ਼ਿਆਦਾਤਰ ਉਤਪਾਦਨ ਅਤੇ ਕਲਾਊਡ ਹਾਲਾਤਾਂ ਲਈ ਸਿਫ਼ਾਰਸ਼ੀ।

### ਤੁਲਨਾ ਸਾਰਣੀ

ਇਨ੍ਹਾਂ ਟ੍ਰਾਂਸਪੋਰਟ ਵਿਧੀਆਂ ਦੇ ਅੰਤਰ ਸਮਝਣ ਲਈ ਹੇਠਾਂ ਦਿੱਤੀ ਤੁਲਨਾ ਸਾਰਣੀ ਵੇਖੋ:

| ਟ੍ਰਾਂਸਪੋਰਟ | ਸਥਿਤੀ | ਸੂਚਨਾਵਾਂ | ਆਮ ਵਰਤੋਂ |
|---|---|---|---|
| stdio | ਮੌਜੂਦਾ | ਹਾਂ | ਸਥਾਨਕ ਸਬਪ੍ਰੋਸੈੱਸ |
| HTTP+SSE | ਨਾਪਸੰਦ ਕੀਤਾ ਗਿਆ | ਹਾਂ | ਪੁਰਾਣੀਆਂ ਰਿਮੋਟ ਇੰਪਲੀਮੈਂਟੇਸ਼ਨਾਂ |
| Streamable HTTP | ਮੌਜੂਦਾ | ਹਾਂ | ਰਿਮੋਟ ਅਤੇ ਕਲਾਊਡ ਸਰਵਰ |

> **ਸੁਝਾਅ:** ਢੁੱਕਵਾਂ ਟ੍ਰਾਂਸਪੋਰਟ ਚੁਣਨ ਨਾਲ ਕਾਰਗੁਜ਼ਾਰੀ, ਸਕੇਲੇਬਿਲਿਟੀ ਅਤੇ ਵਰਤੋਂਕਾਰ ਅਨੁਭਵ ਪ੍ਰਭਾਵਿਤ ਹੁੰਦੇ ਹਨ। **Streamable HTTP** ਆਧੁਨਿਕ, ਸਕੇਲੇਬਲ ਅਤੇ ਕਲਾਊਡ-ਤਿਆਰ ਐਪਲੀਕੇਸ਼ਨਾਂ ਲਈ ਸਿਫ਼ਾਰਸ਼ੀ ਹੈ।

ਮਿਆਰੀ ਟ੍ਰਾਂਸਪੋਰਟ stdio ਅਤੇ Streamable HTTP ਹਨ। HTTP+SSE ਸਿਰਫ਼
ਪੁਰਾਣੀਆਂ ਉਦਾਹਰਨਾਂ ਵਿੱਚ ਮਿਲਦਾ ਹੈ।

## ਸਟ੍ਰੀਮਿੰਗ: ਧਾਰਨਾਵਾਂ ਅਤੇ ਉਦੇਸ਼

ਅਸਰਦਾਰ ਰੀਅਲ-ਟਾਈਮ ਸੰਚਾਰ ਪ੍ਰਣਾਲੀਆਂ ਲਾਗੂ ਕਰਨ ਲਈ ਸਟ੍ਰੀਮਿੰਗ ਦੀਆਂ ਬੁਨਿਆਦੀ ਧਾਰਨਾਵਾਂ ਅਤੇ ਉਦੇਸ਼ਾਂ ਨੂੰ ਸਮਝਣਾ ਜ਼ਰੂਰੀ ਹੈ।

**ਸਟ੍ਰੀਮਿੰਗ** ਨੈੱਟਵਰਕ ਪ੍ਰੋਗਰਾਮਿੰਗ ਦੀ ਇੱਕ ਤਕਨੀਕ ਹੈ, ਜਿਸ ਨਾਲ ਡਾਟਾ ਪੂਰਾ ਜਵਾਬ ਤਿਆਰ ਹੋਣ ਦੀ ਉਡੀਕ ਕਰਨ ਦੀ ਬਜਾਏ ਛੋਟੇ, ਸੰਭਾਲਣਯੋਗ ਹਿੱਸਿਆਂ ਜਾਂ ਘਟਨਾਵਾਂ ਦੇ ਕ੍ਰਮ ਵਜੋਂ ਭੇਜਿਆ ਅਤੇ ਪ੍ਰਾਪਤ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ। ਇਹ ਖ਼ਾਸ ਤੌਰ 'ਤੇ ਇਨ੍ਹਾਂ ਲਈ ਲਾਭਦਾਇਕ ਹੈ:

- ਵੱਡੀਆਂ ਫ਼ਾਈਲਾਂ ਜਾਂ ਡਾਟਾਸੈੱਟ।
- ਰੀਅਲ-ਟਾਈਮ ਅੱਪਡੇਟ (ਜਿਵੇਂ, ਚੈਟ ਅਤੇ ਪ੍ਰਗਤੀ ਬਾਰ).
- ਲੰਬੇ ਸਮੇਂ ਤੱਕ ਚੱਲਣ ਵਾਲੀਆਂ ਗਣਨਾਵਾਂ, ਜਿਨ੍ਹਾਂ ਦੌਰਾਨ ਤੁਸੀਂ ਵਰਤੋਂਕਾਰ ਨੂੰ ਜਾਣਕਾਰੀ ਦਿੰਦੇ ਰਹਿਣਾ ਚਾਹੁੰਦੇ ਹੋ।

ਉੱਚ ਪੱਧਰ 'ਤੇ ਸਟ੍ਰੀਮਿੰਗ ਬਾਰੇ ਜਾਣਨ ਵਾਲੀਆਂ ਗੱਲਾਂ ਇਹ ਹਨ:

- ਡਾਟਾ ਹੌਲੀ-ਹੌਲੀ ਪਹੁੰਚਦਾ ਹੈ, ਇਕੱਠਾ ਨਹੀਂ।
- ਕਲਾਇੰਟ ਡਾਟਾ ਪਹੁੰਚਦੇ ਹੀ ਉਸਦੀ ਪ੍ਰਕਿਰਿਆ ਕਰ ਸਕਦਾ ਹੈ।
- ਮਹਿਸੂਸ ਹੋਣ ਵਾਲੀ ਦੇਰੀ ਘਟਦੀ ਹੈ ਅਤੇ ਵਰਤੋਂਕਾਰ ਅਨੁਭਵ ਬਿਹਤਰ ਹੁੰਦਾ ਹੈ।

### ਸਟ੍ਰੀਮਿੰਗ ਕਿਉਂ ਵਰਤੀਏ?

ਸਟ੍ਰੀਮਿੰਗ ਵਰਤਣ ਦੇ ਕਾਰਨ ਇਹ ਹਨ:

- ਵਰਤੋਂਕਾਰਾਂ ਨੂੰ ਸਿਰਫ਼ ਅੰਤ 'ਤੇ ਨਹੀਂ, ਸਗੋਂ ਤੁਰੰਤ ਫੀਡਬੈਕ ਮਿਲਦਾ ਹੈ
- ਰੀਅਲ-ਟਾਈਮ ਐਪਲੀਕੇਸ਼ਨਾਂ ਅਤੇ ਜਵਾਬਦੇਹ UI ਨੂੰ ਸਮਰੱਥ ਬਣਾਉਂਦੀ ਹੈ
- ਨੈੱਟਵਰਕ ਅਤੇ ਕੰਪਿਊਟ ਸਰੋਤਾਂ ਦੀ ਵਧੇਰੇ ਕੁਸ਼ਲ ਵਰਤੋਂ

### ਉਦਾਹਰਨ: ਮੌਜੂਦਾ MCP ਅਤੇ ਆਮ HTTP ਸਟ੍ਰੀਮਿੰਗ

Python ਉਦਾਹਰਨ ਮੌਜੂਦਾ MCP ਵਰਤਦੀ ਹੈ। ਹੇਠਾਂ ਦਿੱਤੀ ਸੰਖੇਪ Java WebFlux ਤੁਲਨਾ
ਆਮ HTTP ਹੈ, **MCP ਇੰਪਲੀਮੈਂਟੇਸ਼ਨ ਨਹੀਂ**: ਇਸਦਾ GET ਐਂਡਪੌਇੰਟ
ਡਿਸਕਵਰੀ, ਟੂਲਾਂ ਜਾਂ ਬੇਨਤੀ ਮੈਟਾਡਾਟਾ ਨੂੰ ਲਾਗੂ ਨਹੀਂ ਕਰਦਾ। ਪੂਰੀਆਂ ਮੌਜੂਦਾ
Java MCP ਇੰਪਲੀਮੈਂਟੇਸ਼ਨਾਂ ਲਈ ਇਹ ਵਰਤੋ: [ਸਰਵਰ ਅਤੇ ਕਲਾਇੰਟ ਗਾਈਡ](solution/java/README.md),
ਜੋ ਇੱਕ `calculate` ਟੂਲ ਕਾਲ ਦੌਰਾਨ ਪ੍ਰਗਤੀ ਦੀ ਰਿਪੋਰਟ ਕਰਦੀ ਹੈ।

#### Python

**ਸਰਵਰ (Python, ਅਧਿਕਾਰਤ MCP HTTP ਐਪ ਦੀ ਵਰਤੋਂ ਕਰਦਿਆਂ):**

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

**ਕਲਾਇੰਟ (Python, ਅਧਿਕਾਰਤ MCP ਕਲਾਇੰਟ ਦੀ ਵਰਤੋਂ ਕਰਦਿਆਂ):**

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

ਸਰਵਰ ਇੱਕ ਪੂਰਾ ਟੂਲ ਨਤੀਜਾ ਵਾਪਸ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਤਿੰਨ ਪ੍ਰਗਤੀ ਸੂਚਨਾਵਾਂ ਭੇਜਦਾ ਹੈ।
SDK POST ਜਵਾਬ ਦੀ ਸਟ੍ਰੀਮ ਸੰਭਾਲਦਾ ਹੈ ਅਤੇ ਪ੍ਰਗਤੀ ਨੂੰ
ਕਾਲ ਦੇ ਕਾਲਬੈਕ ਨਾਲ ਜੋੜਦਾ ਹੈ। ਕਿਸੇ `requests` ਜਾਂ FastAPI ਨਿਰਭਰਤਾ ਦੀ ਲੋੜ ਨਹੀਂ।

#### Java

**ਸਰਵਰ (Java, Spring Boot ਅਤੇ Server-Sent Events ਦੀ ਵਰਤੋਂ ਕਰਦਿਆਂ):**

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

**ਕਲਾਇੰਟ (Java, Spring WebFlux WebClient ਦੀ ਵਰਤੋਂ ਕਰਦਿਆਂ):**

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

**Java ਇੰਪਲੀਮੈਂਟੇਸ਼ਨ ਨੋਟਸ:**

- Spring Boot ਦਾ ਰਿਐਕਟਿਵ ਸਟੈਕ ਵਰਤਦਾ ਹੈ, ਜਿਸ ਵਿੱਚ `Flux` ਸਟ੍ਰੀਮਿੰਗ ਲਈ
- `ServerSentEvent` ਘਟਨਾ ਕਿਸਮਾਂ ਨਾਲ ਸੰਰਚਿਤ ਇਵੈਂਟ ਸਟ੍ਰੀਮਿੰਗ ਦਿੰਦਾ ਹੈ
- `WebClient` ਨਾਲ `bodyToFlux()` ਰਿਐਕਟਿਵ ਸਟ੍ਰੀਮਿੰਗ ਦੀ ਖਪਤ ਯੋਗ ਬਣਾਉਂਦਾ ਹੈ
- `delayElements()` ਘਟਨਾਵਾਂ ਦੇ ਵਿਚਕਾਰ ਪ੍ਰਕਿਰਿਆ ਸਮਾਂ ਦਰਸਾਉਂਦਾ ਹੈ
- ਘਟਨਾਵਾਂ ਦੀਆਂ ਕਿਸਮਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ (`info`, `result`) ਤਾਂ ਜੋ ਕਲਾਇੰਟ ਉਨ੍ਹਾਂ ਨੂੰ ਬਿਹਤਰ ਢੰਗ ਨਾਲ ਸੰਭਾਲ ਸਕਣ

### ਤੁਲਨਾ: ਰਵਾਇਤੀ ਸਟ੍ਰੀਮਿੰਗ ਬਨਾਮ MCP ਸਟ੍ਰੀਮਿੰਗ

ਰਵਾਇਤੀ ਢੰਗ ਅਤੇ MCP ਵਿੱਚ ਸਟ੍ਰੀਮਿੰਗ ਕਿਵੇਂ ਕੰਮ ਕਰਦੀ ਹੈ, ਇਸ ਦੇ ਅੰਤਰ ਇਸ ਤਰ੍ਹਾਂ ਦਰਸਾਏ ਜਾ ਸਕਦੇ ਹਨ:

| ਵਿਸ਼ੇਸ਼ਤਾ                | ਰਵਾਇਤੀ HTTP ਸਟ੍ਰੀਮਿੰਗ         | MCP ਸਟ੍ਰੀਮਿੰਗ (ਸੂਚਨਾਵਾਂ)      |
|------------------------|-------------------------------|-------------------------------------|
| ਮੁੱਖ ਜਵਾਬ          | ਹਿੱਸਿਆਂ ਵਿੱਚ                       | ਅੰਤ 'ਤੇ ਇੱਕ ਵਾਰ                      |
| ਪ੍ਰਗਤੀ ਅੱਪਡੇਟ       | ਡਾਟਾ ਹਿੱਸਿਆਂ ਵਜੋਂ ਭੇਜੇ ਜਾਂਦੇ ਹਨ           | ਸੂਚਨਾਵਾਂ ਵਜੋਂ ਭੇਜੇ ਜਾਂਦੇ ਹਨ               |
| ਕਲਾਇੰਟ ਦੀਆਂ ਲੋੜਾਂ    | ਸਟ੍ਰੀਮ ਦੀ ਪ੍ਰਕਿਰਿਆ ਕਰਨੀ ਲਾਜ਼ਮੀ           | ਹਰ ਕਾਲ ਲਈ SDK ਪ੍ਰਗਤੀ ਕਾਲਬੈਕ      |
| ਵਰਤੋਂ ਦਾ ਮਾਮਲਾ               | ਵੱਡੀਆਂ ਫ਼ਾਈਲਾਂ, AI ਟੋਕਨ ਸਟ੍ਰੀਮਾਂ | ਬੇਨਤੀ-ਅਧਾਰਿਤ ਪ੍ਰਗਤੀ             |

### ਸਿਫ਼ਾਰਸ਼ਾਂ

ਕਲਾਇੰਟ ਇਕਰਾਰਨਾਮੇ ਦੇ ਆਧਾਰ 'ਤੇ ਆਮ HTTP ਐਂਡਪੌਇੰਟ, ਜਿਵੇਂ Java `/calculate`
ਤੁਲਨਾ, ਅਤੇ MCP ਵਿਚਕਾਰ ਚੋਣ ਕਰੋ। ਸਧਾਰਨ ਡਾਟਾ ਸਟ੍ਰੀਮਾਂ ਲਈ ਆਮ ਐਂਡਪੌਇੰਟ ਢੁੱਕਵਾਂ ਹੋ ਸਕਦਾ ਹੈ;
MCP ਪ੍ਰਗਤੀ ਸੂਚਨਾਵਾਂ ਲੰਬੇ ਸਮੇਂ ਤੱਕ ਚੱਲਣ ਵਾਲੀਆਂ ਟੂਲ ਕਾਲਾਂ ਦੀ ਸਥਿਤੀ ਦੱਸਣ ਵਿੱਚ ਮਦਦ ਕਰਦੀਆਂ ਹਨ
ਅਤੇ ਅੰਤਿਮ ਨਤੀਜੇ ਨੂੰ ਵੱਖਰਾ ਰੱਖਦੀਆਂ ਹਨ।

## MCP ਵਿੱਚ ਸਟ੍ਰੀਮਿੰਗ

MCP ਵਿੱਚ ਅੰਤਿਮ ਟੂਲ ਜਵਾਬ ਇੱਕ ਪੂਰਾ JSON-RPC ਨਤੀਜਾ ਹੀ ਰਹਿੰਦਾ ਹੈ।
ਬੇਨਤੀ ਚੱਲ ਰਹੀ ਹੋਣ ਦੌਰਾਨ, ਇਸਦੀ ਜਵਾਬ ਸਟ੍ਰੀਮ ਵਿੱਚ
`notifications/progress` ਉਸ ਬੇਨਤੀ ਦੇ ਪ੍ਰਗਤੀ ਟੋਕਨ ਨਾਲ ਜੁੜੇ ਸੁਨੇਹੇ ਆ ਸਕਦੇ ਹਨ।

### ਇਹ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ

ਮੁੱਖ ਨਤੀਜਾ ਹਾਲੇ ਵੀ ਇੱਕੋ ਜਵਾਬ ਵਜੋਂ ਭੇਜਿਆ ਜਾਂਦਾ ਹੈ। ਪਰ, ਪ੍ਰਕਿਰਿਆ ਦੌਰਾਨ ਵੱਖਰੇ ਸੁਨੇਹਿਆਂ ਵਜੋਂ ਸੂਚਨਾਵਾਂ ਭੇਜੀਆਂ ਜਾ ਸਕਦੀਆਂ ਹਨ, ਜਿਸ ਨਾਲ ਕਲਾਇੰਟ ਨੂੰ ਰੀਅਲ ਟਾਈਮ ਵਿੱਚ ਅੱਪਡੇਟ ਮਿਲਦਾ ਹੈ। ਕਲਾਇੰਟ ਨੂੰ ਇਹ ਸੂਚਨਾਵਾਂ ਸੰਭਾਲਣ ਅਤੇ ਵਿਖਾਉਣ ਦੇ ਯੋਗ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ।

### ਅਭਿਆਸ: ਬੇਨਤੀ-ਅਧਾਰਿਤ ਪ੍ਰਗਤੀ ਪ੍ਰਾਪਤ ਕਰੋ

ਚਲਾਓ [ਸਥਾਨਕ Python ਸਰਵਰ](./solution/python/README.md)। ਇਹ ਕਲਾਇੰਟ
ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਦਿੱਤਾ `process_files` ਟੂਲ ਵਰਤਦਾ ਹੈ, ਨਾ ਕਿ ਇਹ ਮੰਨਦਾ ਹੈ ਕਿ ਕੋਈ ਬਾਹਰੀ
ਹੋਸਟ ਕੀਤੀ ਸੇਵਾ ਮੌਜੂਦਾ ਨਿਰਧਾਰਨ ਦਾ ਸਮਰਥਨ ਕਰਦੀ ਹੈ। ਕੋਈ ਡਾਟਾ ਲੂਪਬੈਕ ਤੋਂ ਬਾਹਰ ਨਹੀਂ ਜਾਂਦਾ।

CPython 3.13.17 ਅਤੇ ਸਰਗਰਮ ਵਰਚੁਅਲ ਇਨਵਾਇਰਨਮੈਂਟ ਨਾਲ, SDK ਇੰਸਟਾਲ ਕਰੋ:

```sh
python -m pip install "mcp==2.3.0"
```

ਇਸਨੂੰ ਇਸ ਨਾਮ ਨਾਲ ਸੰਭਾਲੋ `progress_client.py` ਅਤੇ ਚਲਾਓ `python progress_client.py`:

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

ਤਿੰਨ ਵਧਦੀਆਂ ਪ੍ਰਗਤੀ ਅੱਪਡੇਟਾਂ ਤੋਂ ਬਾਅਦ ਪੂਰਾ ਫ਼ਾਈਲ ਨਤੀਜਾ ਆਉਣ ਦੀ ਉਮੀਦ ਕਰੋ।
ਸਕ੍ਰਿਪਟ ਜਾਂਚਦੀ ਹੈ `is_error` ਕਿਉਂਕਿ HTTP ਸਫ਼ਲ ਹੋਣ ਦੇ ਬਾਵਜੂਦ ਵੀ ਟੂਲ ਅਸਫ਼ਲ ਹੋ ਸਕਦਾ ਹੈ।
ਪ੍ਰਗਤੀ ਇਸ POST ਜਵਾਬ ਨਾਲ ਸੰਬੰਧਿਤ ਹੈ; ਕਿਸੇ ਸਥਾਈ ਪ੍ਰੋਟੋਕੋਲ ਸੈਸ਼ਨ,
ਵੱਖਰੀ GET ਸਟ੍ਰੀਮ ਜਾਂ ਸੈਸ਼ਨ ਪਛਾਣਕਰਤਾ ਦੀ ਲੋੜ ਨਹੀਂ।

## ਸੂਚਨਾ ਕੀ ਹੁੰਦੀ ਹੈ?

ਅਸੀਂ “ਸੂਚਨਾ” ਕਿਹਾ—MCP ਦੇ ਸੰਦਰਭ ਵਿੱਚ ਇਸਦਾ ਕੀ ਅਰਥ ਹੈ?

ਸੂਚਨਾ ਇੱਕ JSON-RPC ਸੁਨੇਹਾ ਹੁੰਦੀ ਹੈ, ਜਿਸ ਵਿੱਚ `id` ਨਹੀਂ ਹੁੰਦਾ ਅਤੇ ਜਿਸਦਾ
ਜਵਾਬ ਨਹੀਂ ਮਿਲਦਾ। MCP ਪ੍ਰਗਤੀ, ਰੱਦ ਕਰਨ ਅਤੇ
ਹੋਰ ਇਕ-ਪਾਸੜ ਘਟਨਾਵਾਂ ਲਈ ਸੂਚਨਾਵਾਂ ਵਰਤਦਾ ਹੈ।

MCP `2026-07-28` ਵਿੱਚ ਸ਼ੁਰੂਆਤੀ ਹੈਂਡਸ਼ੇਕ ਜਾਂ
`notifications/initialized`ਨਹੀਂ ਹੁੰਦਾ। SDK ਹਰ ਕਾਰਵਾਈ 'ਤੇ ਬੇਨਤੀ ਮੈਟਾਡਾਟਾ ਸੁਤੰਤਰ ਤੌਰ 'ਤੇ ਭੇਜਦਾ ਹੈ
।

JSON ਸੁਨੇਹੇ ਵਜੋਂ ਸੂਚਨਾ ਇਸ ਤਰ੍ਹਾਂ ਦਿਖਦੀ ਹੈ:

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

ਕਲਾਇੰਟ ਸ਼ੁਰੂਆਤੀ ਬੇਨਤੀ ਦੇ ਮੈਟਾਡਾਟਾ ਵਿੱਚ ਪ੍ਰਗਤੀ ਟੋਕਨ ਦਿੰਦਾ ਹੈ।
ਟੋਕਨ ਹੱਥੀਂ ਬਣਾਉਣ ਦੀ ਬਜਾਏ SDK ਪ੍ਰਗਤੀ ਕਾਲਬੈਕ ਵਰਤੋ।
ਪ੍ਰਗਤੀ ਕੋਈ ਬਾਹਰੀ ਚੈਨਲ ਨਹੀਂ ਹੈ: ਇਹ ਸਰਗਰਮ ਬੇਨਤੀ ਨਾਲ ਜੁੜੀ ਹੁੰਦੀ ਹੈ।
ਡਾਇਗਨੌਸਟਿਕਸ ਲਈ, stdio ਨਾਲ stderr ਜਾਂ OpenTelemetry ਵਰਗੀ ਸੰਰਚਿਤ ਨਿਗਰਾਨੀ ਵਰਤੋ,
ਨਾ ਕਿ ਨਾਪਸੰਦ ਕੀਤੀ ਗਈ ਪ੍ਰੋਟੋਕੋਲ Logging ਵਿਸ਼ੇਸ਼ਤਾ।

## MCP ਵਿੱਚ ਸੂਚਨਾਵਾਂ ਲਾਗੂ ਕਰਨਾ

MCP ਵਿੱਚ ਸੂਚਨਾਵਾਂ ਲਾਗੂ ਕਰਨ ਲਈ, ਰੀਅਲ-ਟਾਈਮ ਅੱਪਡੇਟ ਸੰਭਾਲਣ ਵਾਸਤੇ ਸਰਵਰ ਅਤੇ ਕਲਾਇੰਟ ਦੋਵੇਂ ਪਾਸੇ ਸੈੱਟ ਅੱਪ ਕਰਨੇ ਪੈਂਦੇ ਹਨ। ਇਸ ਨਾਲ ਤੁਹਾਡੀ ਐਪਲੀਕੇਸ਼ਨ ਲੰਬੇ ਸਮੇਂ ਤੱਕ ਚੱਲਣ ਵਾਲੀਆਂ ਕਾਰਵਾਈਆਂ ਦੌਰਾਨ ਵਰਤੋਂਕਾਰਾਂ ਨੂੰ ਤੁਰੰਤ ਫੀਡਬੈਕ ਦੇ ਸਕਦੀ ਹੈ।

### ਸਰਵਰ ਪਾਸਾ: ਸੂਚਨਾਵਾਂ ਭੇਜਣਾ

ਆਓ ਸਰਵਰ ਪਾਸੇ ਤੋਂ ਸ਼ੁਰੂ ਕਰੀਏ। MCP ਵਿੱਚ ਤੁਸੀਂ ਅਜਿਹੇ ਟੂਲ ਪਰਿਭਾਸ਼ਿਤ ਕਰਦੇ ਹੋ ਜੋ ਬੇਨਤੀਆਂ ਦੀ ਪ੍ਰਕਿਰਿਆ ਕਰਦਿਆਂ ਸੂਚਨਾਵਾਂ ਭੇਜ ਸਕਦੇ ਹਨ। ਸਰਵਰ ਸੰਦਰਭ ਆਬਜੈਕਟ (ਆਮ ਤੌਰ 'ਤੇ `ctx`) ਕਲਾਇੰਟ ਨੂੰ ਸੁਨੇਹੇ ਭੇਜਣ ਲਈ ਵਰਤਦਾ ਹੈ।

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

ਇਹ `process_files` ਟੂਲ ਫ਼ਾਈਲਾਂ ਦੀ ਪ੍ਰਕਿਰਿਆ ਦੌਰਾਨ ਪ੍ਰਗਤੀ ਦੀ ਰਿਪੋਰਟ ਕਰਦਾ ਹੈ।
`ctx.report_progress(...)` ਭੇਜਦਾ ਹੈ `notifications/progress`; ਇਹ
ਨਾਪਸੰਦ ਕੀਤਾ ਗਿਆ ਲੌਗਿੰਗ ਕਾਲਬੈਕ ਨਹੀਂ ਵਰਤਦਾ।

ਪ੍ਰਗਤੀ ਲਈ HTTP ਜਵਾਬ ਸਟ੍ਰੀਮਿੰਗ ਚਾਲੂ ਰੱਖੋ ਅਤੇ
`progress_callback` ਟੂਲ ਕਾਲ ਕਰਦਿਆਂ ਇਸਨੂੰ ਦਿਓ। ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਦਿੱਤਾ ਸਰਵਰ ਇਸ ਤਰ੍ਹਾਂ ਚੱਲਦਾ ਹੈ:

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

ਇਸ .NET ਉਦਾਹਰਨ ਵਿੱਚ, `ProcessFiles` ਟੂਲ ਨੂੰ `[McpServerTool]` ਐਟ੍ਰਿਬਿਊਟ ਨਾਲ ਚਿੰਨ੍ਹਿਤ ਕੀਤਾ ਗਿਆ ਹੈ ਅਤੇ ਹਰ ਫ਼ਾਈਲ ਦੀ ਪ੍ਰਕਿਰਿਆ ਕਰਦਿਆਂ ਇਹ ਕਲਾਇੰਟ ਨੂੰ ਤਿੰਨ ਪ੍ਰਗਤੀ ਸੂਚਨਾਵਾਂ ਭੇਜਦਾ ਹੈ। SDK ਆਪਣੇ ਆਪ `IProgress<ProgressNotificationValue>` ਪੈਰਾਮੀਟਰ ਜੋੜਦਾ ਹੈ (ਇਹ ਟੂਲ ਦੇ ਇਨਪੁੱਟ ਸਕੀਮਾ ਵਿੱਚ ਨਹੀਂ ਦਿਖਾਈ ਦਿੰਦਾ)ਅਤੇ ਹਰ `progress.Report(...)` ਕਾਲ ਕਲਾਇੰਟ ਨੂੰ ਇੱਕ `notifications/progress` ਸੁਨੇਹਾ ਭੇਜਦੀ ਹੈ।

ਆਪਣੇ .NET MCP ਸਰਵਰ ਵਿੱਚ ਸੂਚਨਾਵਾਂ ਯੋਗ ਕਰਨ ਲਈ, ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਤੁਸੀਂ ਇਸ `ModelContextProtocol.AspNetCore` ਪੈਕੇਜ ਤੋਂ Streamable HTTP ਟ੍ਰਾਂਸਪੋਰਟ ਵਰਤ ਰਹੇ ਹੋ:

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

### ਕਲਾਇੰਟ ਪਾਸਾ: ਸੂਚਨਾਵਾਂ ਪ੍ਰਾਪਤ ਕਰਨਾ

ਕਲਾਇੰਟ ਨੂੰ ਸੁਨੇਹਾ ਹੈਂਡਲਰ ਲਾਗੂ ਕਰਨਾ ਚਾਹੀਦਾ ਹੈ, ਜੋ ਸੂਚਨਾਵਾਂ ਆਉਂਦਿਆਂ ਹੀ ਉਨ੍ਹਾਂ ਦੀ ਪ੍ਰਕਿਰਿਆ ਕਰੇ ਅਤੇ ਵਿਖਾਏ।

#### Python

ਵਿੱਚ [ਅਭਿਆਸ ਵਾਲਾ ਕਲਾਇੰਟ](#exercise-consume-request-scoped-progress),
`show_progress` ਕਾਲ ਦੀ ਪ੍ਰਗਤੀ ਸੰਭਾਲਦਾ ਹੈ। ਸਪਸ਼ਟ ਵਾਇਰ ਡਿਸਕਵਰੀ ਨਾਲ
ਕਾਲ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਸਰਵਰ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ ਜੋੜੀਆਂ ਜਾਂਦੀਆਂ ਹਨ; SDK ਅੱਪਡੇਟਾਂ ਨੂੰ `call_tool`ਨਾਲ ਜੋੜਦਾ ਹੈ
ਸ਼ੁਰੂਆਤੀ ਬੇਨਤੀ।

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

ਇਸ .NET ਉਦਾਹਰਨ ਵਿੱਚ, ਕਲਾਇੰਟ ਇੱਕ `IProgress<ProgressNotificationValue>`
ਹੈਂਡਲਰ `CallToolAsync`ਨੂੰ ਦਿੰਦਾ ਹੈ। SDK ਬੇਨਤੀ ਨਾਲ ਪ੍ਰਗਤੀ ਟੋਕਨ ਜੋੜਦਾ ਹੈ
ਅਤੇ ਮੇਲ ਖਾਂਦੇ `notifications/progress` ਸੁਨੇਹਿਆਂ ਨੂੰ ਉਸ ਹੈਂਡਲਰ ਵੱਲ ਭੇਜਦਾ ਹੈ।
ਕਾਲਬੈਕ ਦਾ ਸਮਾਂ-ਨਿਰਧਾਰਨ ਇਸ ਗੱਲ 'ਤੇ ਅਸਰ ਪਾ ਸਕਦਾ ਹੈ ਕਿ ਆਉਟਪੁੱਟ ਕਦੋਂ ਦਿਖਾਈ ਦੇਵੇ। ਹੋਰ ਸੂਚਨਾ
ਕਿਸਮਾਂ ਲਈ, ਤੁਸੀਂ ਇਸ ਨਾਲ ਹੈਂਡਲਰ ਰਜਿਸਟਰ ਕਰ ਸਕਦੇ ਹੋ `client.RegisterNotificationHandler(...)`.

Streamable HTTP ਲਈ, ਜਵਾਬ ਸਟ੍ਰੀਮਿੰਗ ਚਾਲੂ ਰੱਖੋ ਅਤੇ ਬੇਨਤੀ 'ਤੇ ਪ੍ਰਗਤੀ
ਕਾਲਬੈਕ ਦਿਓ। stdio ਵੀ ਸੂਚਨਾਵਾਂ ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੈ।

## ਪ੍ਰਗਤੀ ਸੂਚਨਾਵਾਂ ਅਤੇ ਵਰਤੋਂ ਦੇ ਹਾਲਾਤ

ਇਸ ਭਾਗ ਵਿੱਚ MCP ਦੀਆਂ ਪ੍ਰਗਤੀ ਸੂਚਨਾਵਾਂ ਦੀ ਧਾਰਨਾ, ਉਨ੍ਹਾਂ ਦੀ ਮਹੱਤਤਾ ਅਤੇ Streamable HTTP ਰਾਹੀਂ ਉਨ੍ਹਾਂ ਨੂੰ ਲਾਗੂ ਕਰਨ ਦਾ ਤਰੀਕਾ ਸਮਝਾਇਆ ਗਿਆ ਹੈ। ਆਪਣੀ ਸਮਝ ਪੱਕੀ ਕਰਨ ਲਈ ਇੱਕ ਵਿਹਾਰਕ ਅਭਿਆਸ ਵੀ ਦਿੱਤਾ ਹੈ।

ਪ੍ਰਗਤੀ ਸੂਚਨਾਵਾਂ ਲੰਬੇ ਸਮੇਂ ਤੱਕ ਚੱਲਣ ਵਾਲੀਆਂ ਕਾਰਵਾਈਆਂ ਦੌਰਾਨ ਸਰਵਰ ਵੱਲੋਂ ਕਲਾਇੰਟ ਨੂੰ ਭੇਜੇ ਜਾਣ ਵਾਲੇ ਰੀਅਲ-ਟਾਈਮ ਸੁਨੇਹੇ ਹਨ। ਪੂਰੀ ਪ੍ਰਕਿਰਿਆ ਮੁਕੰਮਲ ਹੋਣ ਦੀ ਉਡੀਕ ਕਰਨ ਦੀ ਬਜਾਏ, ਸਰਵਰ ਕਲਾਇੰਟ ਨੂੰ ਮੌਜੂਦਾ ਸਥਿਤੀ ਬਾਰੇ ਅੱਪਡੇਟ ਦਿੰਦਾ ਰਹਿੰਦਾ ਹੈ। ਇਸ ਨਾਲ ਪਾਰਦਰਸ਼ਤਾ ਅਤੇ ਵਰਤੋਂਕਾਰ ਅਨੁਭਵ ਬਿਹਤਰ ਹੁੰਦੇ ਹਨ ਅਤੇ ਡੀਬੱਗ ਕਰਨਾ ਆਸਾਨ ਹੋ ਜਾਂਦਾ ਹੈ।

**ਉਦਾਹਰਨ:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### ਪ੍ਰਗਤੀ ਸੂਚਨਾਵਾਂ ਕਿਵੇਂ ਲਾਗੂ ਕਰੀਏ

MCP ਵਿੱਚ ਪ੍ਰਗਤੀ ਸੂਚਨਾਵਾਂ ਇਸ ਤਰ੍ਹਾਂ ਲਾਗੂ ਕੀਤੀਆਂ ਜਾ ਸਕਦੀਆਂ ਹਨ:

- **ਸਰਵਰ 'ਤੇ:** ਵਰਤੋ `ctx.report_progress(progress, total, message)` ਵਜੋਂ
  ਹਰ ਆਈਟਮ ਦੀ ਪ੍ਰਕਿਰਿਆ ਦੌਰਾਨ, ਅੰਤਿਮ ਨਤੀਜਾ ਵਾਪਸ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ।
- **ਕਲਾਇੰਟ 'ਤੇ:** ਇੱਕ ਸੁਨੇਹਾ ਹੈਂਡਲਰ ਲਾਗੂ ਕਰੋ, ਜੋ ਸੂਚਨਾਵਾਂ ਸੁਣੇ ਅਤੇ ਆਉਂਦਿਆਂ ਹੀ ਵਿਖਾਏ। ਇਹ ਹੈਂਡਲਰ ਸੂਚਨਾਵਾਂ ਅਤੇ ਅੰਤਿਮ ਨਤੀਜੇ ਵਿਚਕਾਰ ਫ਼ਰਕ ਕਰਦਾ ਹੈ।

ਇਸ [ਅਭਿਆਸ](#exercise-consume-request-scoped-progress) ਵਿੱਚ ਪੂਰਾ
Python ਕਲਾਇੰਟ ਅਤੇ ਇਸਦੇ ਸਰਵਰ ਦਾ ਲਿੰਕ ਸ਼ਾਮਲ ਹੈ।

## ਸੁਰੱਖਿਆ ਸੰਬੰਧੀ ਵਿਚਾਰ

ਕਿਸੇ ਵੀ ਸਰਵਰ ਨੂੰ ਲਾਗੂ ਕਰਦਿਆਂ ਸੁਰੱਖਿਆ ਸਭ ਤੋਂ ਵੱਡੀ ਤਰਜੀਹ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ, ਖ਼ਾਸ ਕਰਕੇ MCP ਵਿੱਚ Streamable HTTP ਵਰਗੇ HTTP-ਅਧਾਰਿਤ ਟ੍ਰਾਂਸਪੋਰਟਾਂ ਦੀ ਵਰਤੋਂ ਕਰਦਿਆਂ।

HTTP-ਅਧਾਰਿਤ ਟ੍ਰਾਂਸਪੋਰਟਾਂ ਨਾਲ MCP ਸਰਵਰ ਲਾਗੂ ਕਰਦਿਆਂ, ਸੁਰੱਖਿਆ ਬਹੁਤ ਅਹਿਮ ਹੋ ਜਾਂਦੀ ਹੈ ਅਤੇ ਇਸ ਲਈ ਕਈ ਹਮਲਾ-ਰਾਹਾਂ ਤੇ ਸੁਰੱਖਿਆ ਤਰੀਕਿਆਂ ਵੱਲ ਧਿਆਨ ਦੇਣਾ ਲਾਜ਼ਮੀ ਹੈ।

### ਜਾਣ-ਪਛਾਣ

HTTP ਰਾਹੀਂ MCP ਸਰਵਰ ਉਪਲਬਧ ਕਰਾਉਣ ਵੇਲੇ ਸੁਰੱਖਿਆ ਬਹੁਤ ਅਹਿਮ ਹੈ। Streamable HTTP ਨਵੇਂ ਹਮਲਾ-ਖੇਤਰ ਪੈਦਾ ਕਰਦਾ ਹੈ ਅਤੇ ਧਿਆਨ ਨਾਲ ਸੰਰਚਨਾ ਕਰਨ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ।

ਸੁਰੱਖਿਆ ਦੇ ਕੁਝ ਮੁੱਖ ਵਿਚਾਰ ਇਹ ਹਨ:

- **Host ਅਤੇ Origin ਦੀ ਜਾਂਚ**: HTTP host ਅਤੇ ਕਿਸੇ ਵੀ `Origin`
  ਹੈਡਰ ਦੀ ਟ੍ਰਾਂਸਪੋਰਟ ਅਨੁਸਾਰ ਜਾਂਚ ਕਰੋ, ਤਾਂ ਜੋ DNS rebinding ਤੋਂ ਬਚਾਅ ਵਿੱਚ ਮਦਦ ਮਿਲੇ।
  Origin ਦੀ ਜਾਂਚ ਪ੍ਰਮਾਣੀਕਰਨ ਨਹੀਂ ਹੁੰਦੀ; ਗੈਰ-ਬ੍ਰਾਊਜ਼ਰ ਕਲਾਇੰਟ ਇਹ ਹੈਡਰ ਛੱਡ ਸਕਦੇ ਹਨ।
- **ਲੂਪਬੈਕ ਨਾਲ ਬਾਈਂਡ ਕਰਨਾ**: ਸਥਾਨਕ ਵਿਕਾਸ ਲਈ, ਲੂਪਬੈਕ ਪਤੇ ਨਾਲ ਬਾਈਂਡ ਕਰੋ
  ਜਿਵੇਂ `127.0.0.1` ਕਿਸੇ ਜਨਤਕ ਇੰਟਰਫੇਸ ਦੀ ਬਜਾਏ।
- **ਪ੍ਰਮਾਣੀਕਰਨ**: ਪ੍ਰਮਾਣੀਕਰਨ ਲਾਗੂ ਕਰੋ (ਜਿਵੇਂ, API ਕੁੰਜੀਆਂ, OAuth) ਉਤਪਾਦਨ ਡਿਪਲੌਇਮੈਂਟਾਂ ਲਈ।
- **CORS**: Cross-Origin Resource Sharing ਨੂੰ ਸੰਰਚਿਤ ਕਰੋ (CORS) ਪਹੁੰਚ ਸੀਮਤ ਕਰਨ ਲਈ ਨੀਤੀਆਂ।
- **HTTPS**: ਉਤਪਾਦਨ ਵਿੱਚ ਟ੍ਰੈਫ਼ਿਕ ਨੂੰ ਇਨਕ੍ਰਿਪਟ ਕਰਨ ਲਈ HTTPS ਵਰਤੋ।

### ਸਰਵੋਤਮ ਅਮਲ

ਇਸ ਤੋਂ ਇਲਾਵਾ, ਆਪਣੇ MCP ਸਟ੍ਰੀਮਿੰਗ ਸਰਵਰ ਵਿੱਚ ਸੁਰੱਖਿਆ ਲਾਗੂ ਕਰਦਿਆਂ ਅਪਣਾਉਣ ਲਈ ਕੁਝ ਸਰਵੋਤਮ ਅਮਲ ਇਹ ਹਨ:

- ਜਾਂਚ ਤੋਂ ਬਿਨਾਂ ਆਉਣ ਵਾਲੀਆਂ ਬੇਨਤੀਆਂ 'ਤੇ ਕਦੇ ਭਰੋਸਾ ਨਾ ਕਰੋ।
- ਪਹੁੰਚ ਅਤੇ ਗਲਤੀਆਂ ਦੀ ਨਿਗਰਾਨੀ ਕਰੋ, ਪਰ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਜਾਂ ਸੰਵੇਦਨਸ਼ੀਲ ਇਨਪੁੱਟ ਲੌਗ ਨਾ ਕਰੋ।
- ਸੁਰੱਖਿਆ ਖਾਮੀਆਂ ਠੀਕ ਕਰਨ ਲਈ ਨਿਰਭਰਤਾਵਾਂ ਨੂੰ ਨਿਯਮਿਤ ਤੌਰ 'ਤੇ ਅੱਪਡੇਟ ਕਰੋ।

### ਚੁਣੌਤੀਆਂ

MCP ਸਟ੍ਰੀਮਿੰਗ ਸਰਵਰਾਂ ਵਿੱਚ ਸੁਰੱਖਿਆ ਲਾਗੂ ਕਰਦਿਆਂ ਤੁਹਾਨੂੰ ਕੁਝ ਚੁਣੌਤੀਆਂ ਦਾ ਸਾਹਮਣਾ ਕਰਨਾ ਪਵੇਗਾ:

- ਸੁਰੱਖਿਆ ਅਤੇ ਵਿਕਾਸ ਦੀ ਸੌਖ ਵਿਚਕਾਰ ਸੰਤੁਲਨ ਬਣਾਉਣਾ
- ਵੱਖ-ਵੱਖ ਕਲਾਇੰਟ ਮਾਹੌਲਾਂ ਨਾਲ ਅਨੁਕੂਲਤਾ ਯਕੀਨੀ ਬਣਾਉਣਾ

## SSE ਤੋਂ Streamable HTTP ਵੱਲ ਅੱਪਗ੍ਰੇਡ ਕਰਨਾ

ਪੁਰਾਣੇ HTTP+SSE ਟ੍ਰਾਂਸਪੋਰਟ ਦੀ ਵਰਤੋਂ ਕਰਨ ਵਾਲੀਆਂ ਐਪਲੀਕੇਸ਼ਨਾਂ ਲਈ, Streamable
HTTP. Server-Sent Events (SSE) Streamable HTTP ਦੇ ਅੰਦਰ ਇੱਕ ਜਵਾਬ ਫਾਰਮੈਟ ਬਣੇ ਰਹਿੰਦੇ ਹਨ।

### ਅੱਪਗ੍ਰੇਡ ਕਿਉਂ ਕਰੀਏ?

ਰਿਮੋਟ MCP ਸਰਵਰਾਂ ਲਈ ਆਧੁਨਿਕ Streamable HTTP ਵਰਤੋ। SSE ਹਾਲੇ ਵੀ
POST ਜਵਾਬ ਵਿੱਚ ਪ੍ਰਗਤੀ ਨੂੰ ਐਨਕੋਡ ਕਰ ਸਕਦਾ ਹੈ; ਇਹ ਪੁਰਾਣੇ ਹੋ ਚੁੱਕੇ
ਇਕੱਲੇ HTTP+SSE ਟ੍ਰਾਂਸਪੋਰਟ ਜਾਂ ਪ੍ਰੋਟੋਕੋਲ ਸੈਸ਼ਨ ਨੂੰ ਬਣਾਈ ਰੱਖਣ ਦਾ ਕਾਰਨ ਨਹੀਂ ਹੈ।

### ਮਾਈਗ੍ਰੇਸ਼ਨ ਦੇ ਕਦਮ

HTTP+SSE ਤੋਂ Streamable HTTP ਵੱਲ ਮਾਈਗ੍ਰੇਟ ਕਰਨ ਦਾ ਤਰੀਕਾ ਇਹ ਹੈ:

- **ਸਰਵਰ ਅੱਪਡੇਟ ਕਰੋ** ਤਾਂ ਜੋ ਚੈੱਕ-ਇਨ ਕੀਤੇ ਹੱਲ ਵਿੱਚ ਦਿਖਾਈ ਗਈ ਸਟੇਟਲੈੱਸ HTTP ਐਪ ਵਰਤੀ ਜਾਵੇ।
- **ਕਲਾਇੰਟ ਨੂੰ ਪਿੰਨ ਕਰੋ** ਲਈ `2026-07-28` ਅਤੇ ਅਸਲ ਸਮਰੱਥਾਵਾਂ ਨੂੰ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਖੋਜੋ।
- **ਪ੍ਰਗਤੀ ਕਾਲਬੈਕ ਜੋੜੋ** ਹਰ ਲੰਬੇ ਸਮੇਂ ਤੱਕ ਚੱਲਣ ਵਾਲੀ ਟੂਲ ਕਾਲ ਨਾਲ।
- **ਵਾਇਰ ਕੰਟਰੈਕਟ ਦੀ ਜਾਂਚ ਕਰੋ**: ਬੇਨਤੀ ਮੈਟਾਡੇਟਾ, ਰੂਟਿੰਗ ਹੈਡਰ, ਪੂਰੇ ਨਤੀਜੇ,
  ਅਸਮਰਥਿਤ ਵਰਜਨ ਦੀਆਂ ਗ਼ਲਤੀਆਂ, ਅਤੇ Host/Origin ਜਾਂਚਾਂ।

### ਅਨੁਕੂਲਤਾ ਬਣਾਈ ਰੱਖਣਾ

ਇਹ ਨਮੂਨੇ ਚੁੱਪਚਾਪ ਪੁਰਾਣੇ ਤਰੀਕੇ 'ਤੇ ਵਾਪਸ ਜਾਣ ਦੀ ਬਜਾਏ ਪੁਰਾਣੀ ਨੈਗੋਸ਼ੀਏਸ਼ਨ ਨੂੰ ਰੱਦ ਕਰਦੇ ਹਨ।
ਕਲਾਇੰਟਾਂ ਅਤੇ ਸਰਵਰਾਂ ਨੂੰ ਇਕੱਠੇ ਮਾਈਗ੍ਰੇਟ ਕਰੋ। ਜੇ ਵੱਖਰਾ ਪ੍ਰੋਡਕਸ਼ਨ ਅਨੁਕੂਲਤਾ
ਐਂਡਪੌਇੰਟ ਲੋੜੀਂਦਾ ਹੋਵੇ, ਤਾਂ ਇਸਨੂੰ ਵੱਖਰਾ ਰੱਖੋ ਅਤੇ ਇਸਨੂੰ ਰਿਟਾਇਰ ਕਰਨ ਦੀ ਯੋਜਨਾ ਦਰਜ ਕਰੋ; ਇਹਨਾਂ ਮੌਜੂਦਾ
ਵਿਸ਼ੇਸ਼ਤਾ ਵਾਲੇ ਨਮੂਨਿਆਂ ਦਾ ਹਿੱਸਾ ਨਹੀਂ ਹੈ।

### ਚੁਣੌਤੀਆਂ

ਮਾਈਗ੍ਰੇਸ਼ਨ ਦੌਰਾਨ ਹੇਠ ਲਿਖੀਆਂ ਚੁਣੌਤੀਆਂ ਦਾ ਹੱਲ ਯਕੀਨੀ ਬਣਾਓ:

- ਇਹ ਯਕੀਨੀ ਬਣਾਉਣਾ ਕਿ ਸਾਰੇ ਕਲਾਇੰਟ ਅੱਪਡੇਟ ਕੀਤੇ ਗਏ ਹਨ
- ਸੂਚਨਾਵਾਂ ਭੇਜਣ ਦੇ ਤਰੀਕੇ ਵਿੱਚ ਅੰਤਰਾਂ ਨੂੰ ਸੰਭਾਲਣਾ

### ਅਸਾਈਨਮੈਂਟ: ਆਪਣੀ ਖੁਦ ਦੀ ਸਟ੍ਰੀਮਿੰਗ MCP ਐਪ ਬਣਾਓ

**ਦ੍ਰਿਸ਼:**
ਇੱਕ MCP ਸਰਵਰ ਅਤੇ ਕਲਾਇੰਟ ਬਣਾਓ, ਜਿੱਥੇ ਸਰਵਰ ਆਈਟਮਾਂ ਦੀ ਸੂਚੀ ਨੂੰ ਪ੍ਰੋਸੈਸ ਕਰੇ (ਜਿਵੇਂ ਫਾਈਲਾਂ ਜਾਂ ਦਸਤਾਵੇਜ਼) ਅਤੇ ਪ੍ਰੋਸੈਸ ਕੀਤੀ ਹਰ ਆਈਟਮ ਲਈ ਇੱਕ ਸੂਚਨਾ ਭੇਜੇ। ਕਲਾਇੰਟ ਨੂੰ ਹਰ ਸੂਚਨਾ ਮਿਲਦਿਆਂ ਹੀ ਦਿਖਾਉਣੀ ਚਾਹੀਦੀ ਹੈ।

**ਕਦਮ:**

1. ਇੱਕ ਸਰਵਰ ਟੂਲ ਲਾਗੂ ਕਰੋ ਜੋ ਸੂਚੀ ਨੂੰ ਪ੍ਰੋਸੈਸ ਕਰੇ ਅਤੇ ਹਰ ਆਈਟਮ ਲਈ ਸੂਚਨਾਵਾਂ ਭੇਜੇ।
2. ਅੱਪਡੇਟ ਦਿਖਾਉਣ ਲਈ ਪ੍ਰਤੀ-ਕਾਲ ਪ੍ਰਗਤੀ ਕਾਲਬੈਕ ਵਾਲਾ ਕਲਾਇੰਟ ਲਾਗੂ ਕਰੋ।
3. ਸਰਵਰ ਅਤੇ ਕਲਾਇੰਟ ਦੋਵੇਂ ਚਲਾ ਕੇ ਆਪਣੀ ਲਾਗੂਕਰਨ ਦੀ ਜਾਂਚ ਕਰੋ ਅਤੇ ਸੂਚਨਾਵਾਂ ਵੇਖੋ।

[ਹੱਲ](./solution/README.md)

## ਸੰਖੇਪ

Streamable HTTP ਸਵੈ-ਸੰਪੂਰਨ ਬੇਨਤੀਆਂ ਭੇਜਦਾ ਹੈ ਅਤੇ ਬੇਨਤੀ ਚੱਲ ਰਹੀ ਹੋਣ ਦੌਰਾਨ
ਪ੍ਰਗਤੀ ਸੂਚਨਾਵਾਂ ਵਾਪਸ ਕਰ ਸਕਦਾ ਹੈ। ਸਥਾਨਕ ਲੂਪਬੈਕ ਉਦਾਹਰਨਾਂ ਨੂੰ ਰਿਮੋਟ ਤੌਰ 'ਤੇ ਤਾਇਨਾਤ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ
ਵਾਧੂ ਸੁਰੱਖਿਆ ਨਿਯੰਤਰਣਾਂ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ।

## ਆਪਣੀ ਸਮਝ ਦੀ ਜਾਂਚ ਕਰੋ

ਬੇਨਤੀ-ਦਾਇਰੇ ਵਾਲੀਆਂ ਪ੍ਰਗਤੀ ਸੂਚਨਾਵਾਂ ਕਿੱਥੇ ਪਹੁੰਚਦੀਆਂ ਹਨ? ਜਵਾਬ ਸਟ੍ਰੀਮ ਵਿੱਚ
ਉਸ ਬੇਨਤੀ ਲਈ ਜਿਸ ਨੇ ਇਹਨਾਂ ਨੂੰ ਪੈਦਾ ਕੀਤਾ, ਇਸਦੇ ਅੰਤਿਮ ਜਵਾਬ ਤੋਂ ਪਹਿਲਾਂ।

## ਹੋਰ ਪੜ੍ਹੋ ਅਤੇ ਅੱਗੇ ਕੀ?

MCP ਸਟ੍ਰੀਮਿੰਗ ਨਾਲ ਆਪਣਾ ਸਫ਼ਰ ਜਾਰੀ ਰੱਖਣ ਅਤੇ ਆਪਣਾ ਗਿਆਨ ਵਧਾਉਣ ਲਈ, ਇਹ ਭਾਗ ਹੋਰ ਉੱਨਤ ਐਪਲੀਕੇਸ਼ਨਾਂ ਬਣਾਉਣ ਵਾਸਤੇ ਵਾਧੂ ਸਰੋਤ ਅਤੇ ਸੁਝਾਏ ਗਏ ਅਗਲੇ ਕਦਮ ਦਿੰਦਾ ਹੈ।

### ਹੋਰ ਪੜ੍ਹੋ

- [Microsoft: .NET ਵਿੱਚ HTTP ਜਵਾਬ ਸਟ੍ਰੀਮ ਪੜ੍ਹੋ](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: Server-Sent Events (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: ASP.NET Core ਵਿੱਚ CORS](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: ਸਟ੍ਰੀਮਿੰਗ ਬੇਨਤੀਆਂ](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### ਅੱਗੇ ਕੀ?

- ਰੀਅਲ-ਟਾਈਮ ਵਿਸ਼ਲੇਸ਼ਣ, ਚੈਟ ਜਾਂ ਸਹਿਯੋਗੀ ਸੰਪਾਦਨ ਲਈ ਸਟ੍ਰੀਮਿੰਗ ਵਰਤਣ ਵਾਲੇ ਹੋਰ ਉੱਨਤ MCP ਟੂਲ ਬਣਾਉਣ ਦੀ ਕੋਸ਼ਿਸ਼ ਕਰੋ।
- ਫਰੰਟਐਂਡ ਫਰੇਮਵਰਕਾਂ ਨਾਲ MCP ਸਟ੍ਰੀਮਿੰਗ ਨੂੰ ਜੋੜਨ ਦੀ ਪੜਚੋਲ ਕਰੋ (React, Vue ਆਦਿ) ਲਾਈਵ UI ਅੱਪਡੇਟਾਂ ਲਈ।
- ਅਗਲਾ: [MCP Inspector ਨਾਲ ਡੀਬੱਗ ਕਰਨਾ](../13-mcp-inspector/README.md).
- ਵਿਕਲਪਿਕ: [Microsoft Foundry Toolkit ਵਰਤੋ](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->