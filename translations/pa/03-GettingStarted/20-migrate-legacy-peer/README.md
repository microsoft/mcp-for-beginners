# ਨਵੰਬਰ ਦੇ ਪੀਅਰ ਨੂੰ ਮਾਈਗ੍ਰੇਟ ਕਰੋ ਅਤੇ ਸਾਬਤ ਕਰੋ ਕਿ ਕਿਹੜਾ ਪ੍ਰੋਟੋਕੋਲ ਚੱਲਿਆ

> ਇਹ ਪਾਠ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP ਸਪੈਸੀਫਿਕੇਸ਼ਨ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

SDK ਅੱਪਗ੍ਰੇਡ ਕਰਨ ਨਾਲ ਇਹ ਨਹੀਂ ਪਤਾ ਲੱਗਦਾ ਕਿ ਤੁਹਾਡਾ ਕਨੈਕਸ਼ਨ ਕਿਹੜਾ ਪ੍ਰੋਟੋਕੋਲ ਵਰਤਦਾ ਹੈ। ਇੱਕ
2026-07-28 ਲਈ ਬਣਿਆ ਕਲਾਇੰਟ ਵੀ ਕਿਸੇ ਪੁਰਾਣੇ ਸਰਵਰ ਨਾਲ 2025-11-25 ਉੱਤੇ ਗੱਲ ਕਰ ਸਕਦਾ ਹੈ,
ਅਤੇ ਕੁਝ ਵੀ ਅਸਫਲ ਨਹੀਂ ਹੁੰਦਾ। ਇਸ ਲੈਬ ਵਿੱਚ, ਤੁਸੀਂ ਪੁਰਾਣੇ ਅਤੇ ਨਵੇਂ ਪੀਅਰਾਂ ਦੀ ਜਾਂਚ ਕਰਦੇ ਹੋ, ਸਿਰਫ਼ ਉਦੋਂ
ਨਵੰਬਰ ਵਾਲੇ ਸੰਸਕਰਣ ’ਤੇ ਵਾਪਸ ਜਾਂਦੇ ਹੋ ਜਦੋਂ ਤੁਸੀਂ ਇਸ ਦੀ ਇਜਾਜ਼ਤ ਦਿੱਤੀ ਹੋਵੇ, ਅਤੇ ਇੱਕ ਵਾਇਰ ਟ੍ਰੇਸ ਦਰਜ ਕਰਦੇ ਹੋ
ਜੋ ਸਾਬਤ ਕਰਦਾ ਹੈ ਕਿ ਕਿਹੜਾ ਸੰਸਕਰਣ ਚੱਲਿਆ।

ਇਸ ਨੂੰ ਇੱਕ ਫ਼ੋਨ ਕਾਲ ਵਾਂਗ ਸਮਝੋ, ਜਿਸ ਦੀ ਸ਼ੁਰੂਆਤ ਤੁਸੀਂ ਪੁੱਛ ਕੇ ਕਰਦੇ ਹੋ, “ਕੀ ਤੁਸੀਂ ਨਵੀਂ
ਬੋਲੀ ਬੋਲਦੇ ਹੋ?” ਜੇ ਉਹ ਇਸ ਵਿੱਚ ਜਵਾਬ ਦੇਣ, ਤਾਂ ਗੱਲ ਜਾਰੀ ਰੱਖੋ। ਜੇ ਉਹ ਕਹਿਣ, “ਹਾਂ, ਪਰ ਸਿਰਫ਼
ਇਹਨਾਂ ਸੰਸਕਰਣਾਂ ਵਿੱਚ,” ਤਾਂ ਉਹਨਾਂ ਵਿੱਚੋਂ ਇੱਕ ਚੁਣੋ ਅਤੇ ਨਵੀਂ ਬੋਲੀ ਹੀ ਵਰਤੋ। ਜੇ ਉਹ
ਉਲਝਣ ਵਿੱਚ ਹੋਣ ਜਾਂ ਜਵਾਬ ਨਾ ਦੇਣ, ਤਾਂ ਪੁਰਾਣੀ ਬੋਲੀ ਵਰਤੋ, ਪਰ ਸਿਰਫ਼ ਜੇ ਤੁਹਾਨੂੰ ਇਸ ਦੀ
ਇਜਾਜ਼ਤ ਹੋਵੇ। ਅਤੇ ਜੇ ਉਹ ਕਹਿਣ, “ਤੁਹਾਨੂੰ ਇਸ ਨੰਬਰ ’ਤੇ ਕਾਲ ਕਰਨ ਦੀ ਇਜਾਜ਼ਤ ਨਹੀਂ,” ਤਾਂ
ਤੁਸੀਂ ਬੋਲੀ ਨਹੀਂ ਬਦਲਦੇ। ਤੁਸੀਂ ਇਜਾਜ਼ਤ ਲੈਣ ਜਾਂਦੇ ਹੋ।

## ਸਿੱਖਣ ਦੇ ਉਦੇਸ਼

- ਵਾਇਰ ’ਤੇ 2025-11-25 ਅਤੇ 2026-07-28 ਕਨੈਕਸ਼ਨਾਂ ਦੀ ਤੁਲਨਾ ਕਰੋ।
- ਜਾਂਚ ਕਰੋ `server/discover` ਅਤੇ ਸਪੈਸੀਫਿਕੇਸ਼ਨ ਵੱਲੋਂ ਪਰਿਭਾਸ਼ਿਤ ਹਰ ਨਤੀਜੇ ਨੂੰ ਸੰਭਾਲੋ।
- ਅਜਿਹਾ ਕਲਾਇੰਟ ਬਣਾਓ ਜਿਸ ਨੂੰ 2026-07-28 ਲਾਜ਼ਮੀ ਚਾਹੀਦਾ ਹੋਵੇ, ਤਾਂ ਜੋ ਉਹ ਡਾਊਨਗ੍ਰੇਡ ਕਰਨ ਦੀ ਬਜਾਏ ਸਪਸ਼ਟ ਤੌਰ ’ਤੇ ਅਸਫਲ ਹੋਵੇ।
- ਇਜਾਜ਼ਤ ਨਾਲ ਜੁੜੀਆਂ ਗ਼ਲਤੀਆਂ ਨੂੰ ਆਪਣੇ ਫਾਲਬੈਕ ਤਰਕ ਤੋਂ ਬਾਹਰ ਰੱਖੋ।
- ਅਸਮਰਥਿਤ ਫੀਚਰ ਦੀ ਰਿਪੋਰਟ ਅਸਫਲ ਫੀਚਰ ਤੋਂ ਵੱਖਰੇ ਢੰਗ ਨਾਲ ਦਿਓ।
- Python, TypeScript, C#, Java ਅਤੇ Rust ਲਈ ਮਾਈਗ੍ਰੇਸ਼ਨ ਵਿੱਚ ਆਇਆ ਫ਼ਰਕ ਲੱਭੋ, ਅਤੇ
  ਹਰੇਕ ਦੀ ਇੱਕ ਸਾਂਝੀ ਵਾਇਰ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਨਾਲ ਜਾਂਚ ਕਰੋ।

## ਪੂਰਵ-ਲੋੜਾਂ

ਪਹਿਲਾਂ ਪੂਰਾ ਕਰੋ [ਸਟੇਟਲੈੱਸ ਬੇਨਤੀਆਂ ਅਤੇ ਸਪਸ਼ਟ ਹੈਂਡਲ](../17-stateless-core/README.md)
। ਇਹ ਪੇਸ਼ ਕਰਦਾ ਹੈ `server/discover`, ਹਰ ਬੇਨਤੀ ਲਈ `_meta`, ਅਤੇ ਸਾਂਝੀ
ਵਾਇਰ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਜਿਸ ਨੂੰ ਇਹ ਲੈਬ ਮੁੜ ਵਰਤਦੀ ਹੈ।

| ਭਾਸ਼ਾ | ਰਨਟਾਈਮ | ਪਿੰਨ ਕੀਤਾ SDK | ਹਦਾਇਤਾਂ |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python ਹੱਲ](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [TypeScript ਹੱਲ](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [C# ਹੱਲ](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Rust ਹੱਲ](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Java ਹੱਲ](solution/java/README.md) |

ਇਹ ਲੈਬ ਆਫ਼ਲਾਈਨ ਹੈ। ਹਰ ਪੀਅਰ ਇੱਕ ਸਥਾਨਕ ਪ੍ਰਕਿਰਿਆ ਹੈ, ਅਤੇ ਕਿਸੇ ਕਲਾਉਡ ਸਰੋਤ ਜਾਂ
ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਦੀ ਲੋੜ ਨਹੀਂ। ਮੁੱਖ ਟ੍ਰੈਕ Python ਹੈ, ਅਤੇ ਫ਼੍ਰੀਜ਼ ਕੀਤੇ Python ਪੀਅਰ
ਵਿੱਚ [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) ਹਰ ਭਾਸ਼ਾ ਦੀ ਸੇਵਾ ਕਰਦੇ ਹਨ। TypeScript,
C#, Rust ਅਤੇ Java ਹੱਲ ਆਪਣੇ SDK ਨਾਲ ਉਹੀ ਪੀਅਰ ਚਲਾਉਂਦੇ ਅਤੇ ਆਪਣੀ ਟ੍ਰੇਸ ਦਰਜ ਕਰਦੇ ਹਨ।
Java SDK 2.2.0 ਵਿੱਚ ਆਟੋਮੈਟਿਕ ਫਾਲਬੈਕ ਨਹੀਂ ਹੈ, ਇਸ ਲਈ Java
ਹੱਲ ਡਾਊਨਗ੍ਰੇਡ ਨੂੰ ਸਪਸ਼ਟ ਚੋਣ ਬਣਾਉਂਦਾ ਹੈ। ਹਰ ਭਾਸ਼ਾ ਲਈ ਇੱਕ
[ਮਾਈਗ੍ਰੇਸ਼ਨ ਕਾਰਡ](#language-deltas)ਵੀ ਮਿਲਦਾ ਹੈ। Go ਸਿਰਫ਼ ਹਵਾਲਾ ਨੋਟ ਹੈ।

## ਸੰਸਕਰਣਾਂ ਵਿਚਕਾਰ ਕੀ ਬਦਲਿਆ

2026-07-28 [ਚੇਂਜਲੌਗ](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
ਹਟਾਉਂਦਾ ਹੈ `initialize` ਹੈਂਡਸ਼ੇਕ ਅਤੇ ਸੈਸ਼ਨ (SEP-2575, SEP-2567)। ਇਹ
ਉਹ ਕਤਾਰਾਂ ਹਨ ਜਿਨ੍ਹਾਂ ਦੇ ਬਦਲਾਅ ਤੁਸੀਂ ਵਾਇਰ ’ਤੇ ਦੇਖ ਸਕਦੇ ਹੋ:

| | 2025-11-25 (ਪਹਿਲਾਂ) | 2026-07-28 (ਬਾਅਦ) |
| --- | --- | --- |
| ਸ਼ੁਰੂਆਤ | `initialize`, ਫਿਰ `notifications/initialized` | ਵਿਕਲਪਿਕ `server/discover` ਜਾਂਚ |
| ਸੰਸਕਰਣ ਕਿੱਥੇ ਹੁੰਦਾ ਹੈ | ਹੈਂਡਸ਼ੇਕ ਵਿੱਚ, ਹਰ ਕਨੈਕਸ਼ਨ ਲਈ ਇੱਕ ਵਾਰ | ਹਰ ਬੇਨਤੀ ਉੱਤੇ `_meta` ਵਿੱਚ |
| ਸਰਵਰ ਦੀ ਪਛਾਣ | `serverInfo` ਨਤੀਜੇ ਵਿੱਚ `initialize` ਵਿੱਚ | `io.modelcontextprotocol/serverInfo` ਨਤੀਜੇ ਵਿੱਚ `_meta` |
| ਸਥਿਤੀ | ਹਰ ਕਨੈਕਸ਼ਨ ਲਈ ਇੱਕ ਸੈਸ਼ਨ (`Mcp-Session-Id` HTTP ਉੱਤੇ) | ਕੋਈ ਨਹੀਂ; ਹਰ ਬੇਨਤੀ ਸੁਤੰਤਰ ਹੈ ([ਜੀਵਨ-ਚੱਕਰ](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| ਨਤੀਜੇ | ਸਧਾਰਨ ਨਤੀਜਾ ਆਬਜੈਕਟ | ਇਹ ਸ਼ਾਮਲ ਕਰਦੇ ਹਨ `resultType`, ਜਿਵੇਂ `"complete"` (SEP-2322); ਸੂਚੀ ਵਾਲੇ ਨਤੀਜਿਆਂ ਵਿੱਚ ਇਹ ਵੀ ਸ਼ਾਮਲ ਹੁੰਦਾ ਹੈ `ttlMs` ਅਤੇ `cacheScope` (SEP-2549) |
| ਸੰਸਕਰਣ ਮੇਲ ਨਹੀਂ ਖਾਂਦਾ | ਸਰਵਰ ਆਪਣੇ ਜਵਾਬ ਵਿੱਚ ਇੱਕ ਸੰਸਕਰਣ ਚੁਣਦਾ ਹੈ | `-32022` `UnsupportedProtocolVersionError` ਵਰਜਨਿੰਗ ਨਾਲ `data.supported` ([ਵਰਜਨਿੰਗ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

Python ਵਿੱਚ, ਸਰਵਰ ਦਾ ਬਦਲਾਅ ਛੋਟਾ ਹੈ। `MCPServer` ਦੀ ਥਾਂ ਲੈਂਦਾ ਹੈ `FastMCP`, ਅਤੇ
ਉਹੀ ਪ੍ਰਕਿਰਿਆ ਅਜੇ ਵੀ ਪੁਰਾਣੇ ਕਲਾਇੰਟ ਦਾ ਹੈਂਡਸ਼ੇਕ ਸਵੀਕਾਰਦੀ ਹੈ। ਇਸੇ ਕਰਕੇ ਇੱਕੋ ਸਰਵਰ ਨੇ
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py), ਪਹਿਲਾਂ ਅਤੇ ਬਾਅਦ ਦੀਆਂ ਦੋਵੇਂ ਟ੍ਰੇਸਾਂ ਬਣਾਈਆਂ
ਜੋ ਹੇਠਾਂ ਹਨ:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

ਕਲਾਇੰਟ ਦੇ ਬਦਲਾਅ ਵਿੱਚ ਹੀ ਡਾਊਨਗ੍ਰੇਡ ਲੁਕੇ ਹੁੰਦੇ ਹਨ। ਹੱਥੀਂ ਬਣਾਈਆਂ ਲੇਅਰਾਂ ਅਜੇ ਵੀ
SDK 2.3.0 ਉੱਤੇ 2025-11-25 ਹੀ ਵਰਤਦੀਆਂ ਹਨ। `Client` ਮੂਲ ਰੂਪ ਵਿੱਚ ਜਾਂਚ ਕਰਦਾ ਹੈ:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

ਪੂਰਾ [Python ਕਾਰਡ](cards/python.md) ਵਿੱਚ ਪਹਿਲਾਂ ਅਤੇ ਬਾਅਦ ਦੀ ਪੂਰੀ ਜਾਣਕਾਰੀ,
ਮੋਡ ਟੇਬਲ ਅਤੇ ਕੈਪਚਰ ਕੀਤੀਆਂ ਟ੍ਰੇਸਾਂ ਹਨ।

## ਵਾਇਰ ਪੜ੍ਹੋ: ਪਹਿਲਾਂ, ਬਾਅਦ ਅਤੇ ਫਾਲਬੈਕ

ਇਹ ਲੈਬ ਦੀ ਟਿੱਪਣੀਆਂ ਵਾਲੀ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਹੈ। ਇਹ ਤਿੰਨ ਕਮਿਟ ਕੀਤੀਆਂ
ਟ੍ਰੇਸਾਂ [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces)ਵਿੱਚੋਂ ਬਣਾਈ ਗਈ ਹੈ। ਹਰ `→` ਜਾਂ `←`
ਲਾਈਨ ਇੱਕ JSON-RPC ਸੁਨੇਹਾ ਹੈ, ਸੰਖੇਪ ਰੂਪ ਵਿੱਚ, ਜਿਸ ਵਿੱਚ `…` ਉਹ ਥਾਵਾਂ ਦਿਖਾਈਆਂ ਹਨ ਜਿੱਥੇ ਫ਼ੀਲਡ ਛਾਂਟੇ ਗਏ ਸਨ।
`→` ਕਲਾਇੰਟ ਤੋਂ ਸਰਵਰ ਵੱਲ ਹੈ ਅਤੇ `←` ਸਰਵਰ ਤੋਂ ਕਲਾਇੰਟ ਵੱਲ ਹੈ।

```text
# BEFORE: 2025-11-25 (before-2025-11-25.jsonl)
# [1] A handshake opens the connection. The version appears once, in params.
→ {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"migration-lab","version":"1.0.0"}}}
# [2] The server fixes the version for the whole connection.
← {"jsonrpc":"2.0","id":1,"result":{"capabilities":{…},"protocolVersion":"2025-11-25","serverInfo":{"name":"modern-weather","version":"2.0.0"}}}
# [3] The client confirms. The connection is now the session.
→ {"jsonrpc":"2.0","method":"notifications/initialized"}
# [4] Later requests carry no version, so this line alone can't prove the era.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"}}}
# [5] No resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"}}}

# AFTER: 2026-07-28 (after-2026-07-28.jsonl), same server, Client(mode="auto")
# [6] No handshake. The probe carries its own _meta.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientInfo":{…},"io.modelcontextprotocol/clientCapabilities":{}}}}
# [7] A DiscoverResult: supportedVersions, cache hints, and serverInfo in _meta.
← {"jsonrpc":"2.0","id":1,"result":{"cacheScope":"private","capabilities":{…},"resultType":"complete","supportedVersions":["2026-07-28"],"ttlMs":0,"_meta":{"io.modelcontextprotocol/serverInfo":{…}}}}
# [8] Every request repeats the version, so every line is evidence.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [9] The same structuredContent, now with resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"resultType":"complete","structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"_meta":{…}}}

# FALLBACK: a frozen 2025-11-25 peer, legacy allowed (fallback-legacy-peer.jsonl)
# [10] The same probe goes out.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [11] The old server doesn't know the method.
← {"jsonrpc":"2.0","id":1,"error":{"code":-32601,"message":"Method not found"}}
# [12] The recorder writes why it fell back, then the handshake runs.
{"event":"fallback","reason":"server/discover failed with -32601 (Method not found)"}
→ {"jsonrpc":"2.0","id":2,"method":"initialize","params":{"protocolVersion":"2025-11-25",…}}
```

ਟ੍ਰੇਸ ਫ਼ਾਈਲਾਂ ਵਿੱਚ ਇਹ ਵੀ ਹਨ `event` ਰਿਕਾਰਡ, ਜਿਵੇਂ `probe` ਅਤੇ `negotiated`.
ਇਹ ਕਲਾਇੰਟ ਦੇ ਨੋਟ ਹਨ, ਵਾਇਰ ਸੁਨੇਹੇ ਨਹੀਂ। `prove_revision()` ਇਹਨਾਂ ਨੂੰ ਅਣਡਿੱਠਾ ਕਰਦਾ ਹੈ
ਅਤੇ ਸਿਰਫ਼ ਸੁਨੇਹਿਆਂ ਦੇ ਆਧਾਰ ’ਤੇ ਯੁੱਗ ਦਾ ਫ਼ੈਸਲਾ ਕਰਦਾ ਹੈ।

> [!TIP]
> ਇਹ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਪੜ੍ਹਨ ਲਈ ਹੈ। ਮਸ਼ੀਨ ਵੱਲੋਂ ਜਾਂਚੀ ਜਾਣ ਵਾਲੀ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) ਵਿੱਚ ਹੈ
> ਸਟੇਟਲੈੱਸ ਕੋਰ ਪਾਠ। [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> ਇਸ ਨੂੰ ਕਿਸੇ ਵੀ ਭਾਸ਼ਾ ਦੇ ਸਰਵਰ ਵਿਰੁੱਧ ਮੁੜ ਚਲਾਉਂਦਾ ਹੈ, ਜਿਵੇਂ ਕਿ
> [ਹਰ ਭਾਸ਼ਾ ਦੀ ਇੱਕ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਨਾਲ ਜਾਂਚ ਕਰੋ](#check-every-language-against-one-transcript).

## ਫਾਲਬੈਕ ਕਦੋਂ ਕਰਨਾ ਹੈ, ਇਹ ਤੈਅ ਕਰੋ

stdio [ਪਿੱਛਲੀ ਅਨੁਕੂਲਤਾ ਦੇ ਨਿਯਮ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
ਕਹਿੰਦੇ ਹਨ ਕਿ ਦੋਵੇਂ ਯੁੱਗਾਂ ਦਾ ਸਮਰਥਨ ਕਰਨ ਵਾਲਾ ਕਲਾਇੰਟ **ਕਰਨਾ ਚਾਹੀਦਾ ਹੈ** ਜਾਂਚ `server/discover`
ਕਿਸੇ ਹੋਰ ਬੇਨਤੀ ਤੋਂ ਪਹਿਲਾਂ। ਨਤੀਜਾ ਯੁੱਗ ਦਾ ਫ਼ੈਸਲਾ ਕਰਦਾ ਹੈ:

```mermaid
flowchart TD
    P["Send server/discover with _meta version 2026-07-28"] --> Q{"What came back?"}
    Q -->|DiscoverResult with a mutual version| M["Modern: use 2026-07-28"]
    Q -->|"-32022 with a supported list"| R{"Mutual modern version?"}
    R -->|Yes, first attempt| P
    R -->|No| N["Fail: no mutual version"]
    Q -->|"-32020 or -32021"| E["Fail: the modern peer refused"]
    Q -->|Permission error, HTTP 401 or 403| A["Fail: fix credentials, never downgrade"]
    Q -->|Any other error, a non-discover result, or stdio silence| L{"Legacy allowed?"}
    L -->|Yes| I["initialize at 2025-11-25"]
    L -->|No| D["Fail loudly: DowngradeRefusedError"]
    M --> T["Trace proves the revision"]
    I --> T
```

ਫਾਲਬੈਕ **ਨਹੀਂ ਕਰਨਾ ਚਾਹੀਦਾ** ਨੂੰ ਕਿਸੇ ਇੱਕ ਖ਼ਾਸ ਗ਼ਲਤੀ ਕੋਡ ਨਾਲ ਜੋੜਨਾ, ਕਿਉਂਕਿ ਪੁਰਾਣੇ
ਸਰਵਰ ਅਣਜਾਣ pre-`initialize` ਬੇਨਤੀ ਦਾ ਜਵਾਬ “ਲਾਗੂ ਕਰਨ ਵਾਲੇ ਵੱਲੋਂ ਪਰਿਭਾਸ਼ਿਤ
ਗ਼ਲਤੀਆਂ (ਆਮ ਤੌਰ ’ਤੇ `-32601` ਜਾਂ `-32602`) ਬਿਲਕੁਲ ਜਵਾਬ ਨਾ ਦੇ ਕੇ” ਦਿੰਦੇ ਹਨ
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### ਦੇ ਨਤੀਜੇ

| ਜਾਂਚ ਦਾ ਨਤੀਜਾ | ਸਪੈਸੀਫਿਕੇਸ਼ਨ ਦਾ ਫ਼ੈਸਲਾ | ਇਸ ਲੈਬ ਦਾ `negotiate()` | SDK 2.3.0 `mode="auto"` | ਟੈਸਟ |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | ਆਧੁਨਿਕ। ਤੋਂ ਇੱਕ ਸੰਸਕਰਣ ਚੁਣੋ `supportedVersions`. | ਆਧੁਨਿਕ | ਆਧੁਨਿਕ | `test_discover_success_runs_modern` |
| (b) `-32022` ਜਿਸ ਦਾ ਦੋਵਾਂ ਪਾਸਿਆਂ ਨੂੰ ਸਮਰਥਨ ਹੋਵੇ | ਆਧੁਨਿਕ। ਸੂਚੀ ਵਿੱਚੋਂ ਸੰਸਕਰਣ ਵਰਤੋ; ਫਾਲਬੈਕ ਨਾ ਕਰੋ। | ਉਸ ਸੰਸਕਰਣ ’ਤੇ ਇੱਕ ਵਾਰ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕਰਦਾ ਹੈ | ਇੱਕ ਵਾਰ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕਰਦਾ ਹੈ | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, ਦੋਵਾਂ ਲਈ ਸਾਂਝਾ ਸੰਸਕਰਣ ਨਹੀਂ | ਆਧੁਨਿਕ। ਫਾਲਬੈਕ ਨਾ ਕਰੋ। | `NoMutualVersionError` | ਗ਼ਲਤੀ ਦਿੰਦਾ ਹੈ ਜੇ `supported` ਸਿਰਫ਼ ਆਧੁਨਿਕ ਸੰਸਕਰਣ ਦਰਜ ਕਰਦਾ ਹੈ; ਨਹੀਂ ਤਾਂ ਫਾਲਬੈਕ ਕਰਦਾ ਹੈ | `test_no_mutual_version_never_falls_back` |
| `-32020` ਜਾਂ `-32021` | ਪਛਾਣੀਆਂ ਆਧੁਨਿਕ ਗ਼ਲਤੀਆਂ ਆਧੁਨਿਕ ਸਰਵਰ ਦੀ ਪਛਾਣ ਕਰਦੀਆਂ ਹਨ | `ModernPeerError` | ਫਾਲਬੈਕ ਕਰਦਾ ਹੈ | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, ਕੋਈ ਹੋਰ ਗ਼ਲਤੀ, ਜਾਂ ਅਜਿਹਾ ਨਤੀਜਾ ਜੋ `DiscoverResult` | ਪੁਰਾਣਾ। ਫਾਲਬੈਕ ਕਰੋ। | ਸਿਰਫ਼ ਇਜਾਜ਼ਤ ਹੋਣ ’ਤੇ ਫਾਲਬੈਕ ਕਰਦਾ ਹੈ | ਫਾਲਬੈਕ ਕਰਦਾ ਹੈ | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) ਟਾਈਮਆਉਟ ਦੇ ਅੰਦਰ ਕੋਈ ਜਵਾਬ ਨਹੀਂ | ਪੁਰਾਣਾ। ਫਾਲਬੈਕ ਕਰੋ। | ਸਿਰਫ਼ ਇਜਾਜ਼ਤ ਹੋਣ ’ਤੇ ਫਾਲਬੈਕ ਕਰਦਾ ਹੈ; ਟਾਈਮਆਉਟ ਬਦਲਿਆ ਜਾ ਸਕਦਾ ਹੈ | 10 ਸਕਿੰਟਾਂ ਬਾਅਦ ਫਾਲਬੈਕ ਕਰਦਾ ਹੈ | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| ਇਜਾਜ਼ਤ ਦੀ ਗ਼ਲਤੀ (`-32010`, ਇੱਕ ਲਾਗੂਕਰਨ-ਨਿਰਧਾਰਤ ਕੋਡ ਜਿਸ ਨੂੰ ਇਹ ਲੈਬ ਵਰਤਦੀ ਹੈ) | ਸ਼ਬਦੀ ਅਰਥ ਅਨੁਸਾਰ, “ਕੋਈ ਹੋਰ ਗ਼ਲਤੀ”, ਇਸ ਲਈ ਪੁਰਾਣਾ | `PermissionDeniedError`; ਕਦੇ ਫਾਲਬੈਕ ਨਹੀਂ ਕਰਦਾ | ਫਾਲਬੈਕ ਕਰਦਾ ਹੈ | `test_permission_error_on_the_probe_never_falls_back` |

SDK ਵਾਲਾ ਕਾਲਮ ਇੱਥੋਂ ਲਿਆ ਗਿਆ ਹੈ `negotiate_auto` ਵਿੱਚ
`mcp/client/_probe.py` (L52-114)। SDK ਸਾਂਝੇ ਸੰਸਕਰਣ ’ਤੇ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕਰਦਾ ਹੈ `-32022` (L72-77)
ਅਤੇ ਭੇਜਦਾ ਹੈ `initialize` ਹਰ ਹੋਰ JSON-RPC ਗ਼ਲਤੀ ਲਈ (L80-81)। ਇਸ ਦੀ ਜਾਂਚ ਦਾ
ਟਾਈਮਆਉਟ ਹੈ `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

ਇਜਾਜ਼ਤ ਵਾਲੀ ਕਤਾਰ ਸਪੈਸੀਫਿਕੇਸ਼ਨ ਦੇ ਸ਼ਬਦੀ ਅਰਥ ਤੋਂ ਇਸ ਲੈਬ ਦਾ ਜਾਣ-ਬੁੱਝ ਕੇ ਕੀਤਾ ਇੱਕੋ ਵਿਛੋੜਾ ਹੈ।
ਵਰਜਨਿੰਗ
[ਸਫ਼ਾ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
ਕਹਿੰਦਾ ਹੈ ਕਿ ਪਛਾਣੀ ਆਧੁਨਿਕ ਗ਼ਲਤੀ ਤੋਂ ਇਲਾਵਾ ਹਰ ਚੀਜ਼ “ਪੁਰਾਣੇ ਸਰਵਰ ਦੀ ਪਛਾਣ ਕਰਦੀ ਹੈ।”
ਲੈਬ ਇਜਾਜ਼ਤ ਦੀ ਗ਼ਲਤੀ ਨੂੰ ਕਿਸੇ ਵੀ ਪਾਸੇ ਦਾ ਸਬੂਤ ਨਹੀਂ ਮੰਨਦੀ ਅਤੇ
ਰੁਕ ਜਾਂਦੀ ਹੈ। ਕਲਾਇੰਟ ਹਮੇਸ਼ਾ ਅਜਿਹਾ ਕਰ ਸਕਦਾ ਹੈ: ਸਿਰਫ਼ ਆਧੁਨਿਕ ਸੰਸਕਰਣ ਵਾਲਾ ਕਲਾਇੰਟ ਇੱਥੇ
ਵੈਸੇ ਵੀ ਅਸਫਲ ਹੁੰਦਾ ਹੈ, ਅਤੇ ਇਜਾਜ਼ਤ ਤੋਂ ਬਿਨਾਂ ਭੇਜੀ `initialize` ਸਮੱਸਿਆ ਨੂੰ ਹੱਲ ਨਹੀਂ ਕਰਦੀ
ਇਜਾਜ਼ਤ ਦੀ।

### Streamable HTTP ਦੇ ਨਤੀਜੇ

HTTP ਉੱਤੇ, ਦੋਵੇਂ ਯੁੱਗਾਂ ਦਾ ਕਲਾਇੰਟ **ਕਰ ਸਕਦਾ ਹੈ** ਪਹਿਲਾਂ ਆਧੁਨਿਕ ਬੇਨਤੀ ਅਜ਼ਮਾ ਸਕਦਾ ਹੈ।
`400 Bad Request`ਉੱਤੇ, ਇਸ ਨੂੰ **ਕਰਨਾ ਚਾਹੀਦਾ ਹੈ** ਬਾਡੀ ਦੀ ਜਾਂਚ: ਪਛਾਣੀ ਆਧੁਨਿਕ ਗ਼ਲਤੀ
ਦਾ ਮਤਲਬ ਹੈ ਬੇਨਤੀ ਮੁੜ ਅਜ਼ਮਾਉਣਾ ਜਾਂ ਠੀਕ ਕਰਨਾ, ਅਤੇ ਖਾਲੀ ਜਾਂ ਅਣਪਛਾਤੀ ਬਾਡੀ ਦਾ ਮਤਲਬ ਹੈ
ਫਾਲਬੈਕ ਕਰੋ
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| ਜਵਾਬ | ਇਹ ਲੈਬ | ਟੈਸਟ |
| --- | --- | --- |
| ਖਾਲੀ ਬਾਡੀ ਵਾਲਾ 400 | ਪੁਰਾਣੇ ਸੰਸਕਰਣ ਦੀ ਸੰਭਾਵਨਾ। ਸਿਰਫ਼ ਇਜਾਜ਼ਤ ਹੋਣ ’ਤੇ ਫਾਲਬੈਕ ਕਰਦਾ ਹੈ। | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 ਜਾਂ 403 | `PermissionDeniedError`, ਭਾਵੇਂ ਪੁਰਾਣੇ ਸੰਸਕਰਣ ਦੀ ਇਜਾਜ਼ਤ ਹੋਵੇ | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx ਜਾਂ ਟਾਈਮਆਉਟ | `PeerUnavailableError`. ਸੇਵਾ ਵਿੱਚ ਰੁਕਾਵਟ ਯੁੱਗ ਦਾ ਸਬੂਤ ਨਹੀਂ। | ਨੀਤੀ ਕੋਡ ਵਿੱਚ ਸ਼ਾਮਲ; ਕੋਈ ਫ਼੍ਰੀਜ਼ ਕੀਤਾ ਪੀਅਰ ਨਹੀਂ |

HTTP ਨਿਯਮ `400` ਬਾਡੀਆਂ ਬਾਰੇ ਹੈ। ਇੱਕ `401` ਜਾਂ `403` ਇਸ ਤੋਂ ਆਉਂਦਾ ਹੈ
[ਪ੍ਰਮਾਣਿਕਤਾ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
ਵਰਜਨਿੰਗ ਤੋਂ ਨਹੀਂ, ਇਸ ਲਈ ਲੈਬ ਇਸ ਨੂੰ ਕਦੇ ਵੀ ਯੁੱਗ ਦਾ ਸੰਕੇਤ ਨਹੀਂ ਮੰਨਦੀ। TypeScript SDK ਦੀ
ਜਾਂਚ ਨੀਤੀ ਵੀ ਇਹੋ ਫ਼ੈਸਲਾ ਕਰਦੀ ਹੈ। SDK 2.3.0 ਦਾ `mode="auto"` ਅਜਿਹਾ ਨਹੀਂ ਕਰਦਾ: HTTP ਉੱਤੇ,
ਸਧਾਰਨ 401 JSON-RPC ਗ਼ਲਤੀ ਬਣ ਜਾਂਦਾ ਹੈ ਅਤੇ ਕਲਾਇੰਟ ਡਾਊਨਗ੍ਰੇਡ ਕਰਦਾ ਹੈ।
`test_sdk_auto_mode_downgrades_on_a_bare_401` ਇਸ ਵਿਹਾਰ ਨੂੰ ਦਰਜ ਕਰਦਾ ਹੈ ਤਾਂ ਜੋ ਤੁਸੀਂ
ਦੇਖ ਸਕੋ ਕਿ ਲੈਬ ਇਸਨੂੰ ਕਿਉਂ ਲਪੇਟਦੀ ਹੈ।

> [!IMPORTANT]
> ਗੁੰਮ ਟੋਕਨ ਕਰਕੇ ਹੋਇਆ ਡਾਊਨਗ੍ਰੇਡ ਅਸਲ ਸਮੱਸਿਆ ਨੂੰ ਲੁਕਾ ਦਿੰਦਾ ਹੈ। ਕਲਾਇੰਟ
> 2025-11-25 ਉੱਤੇ ਕਨੈਕਟ ਹੁੰਦਾ ਹੈ, ਫਿਰ ਬਾਅਦ ਵਿੱਚ ਅਸਫਲ ਹੋ ਜਾਂਦਾ ਹੈ ਜਾਂ ਘੱਟ ਫੀਚਰਾਂ ਨਾਲ ਕੰਮ ਕਰਦਾ ਹੈ, ਅਤੇ
> ਕੋਈ ਵੀ ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਦੀ ਜਾਂਚ ਨਹੀਂ ਕਰਦਾ। ਯੁੱਗ ਬਾਰੇ ਸੋਚਣ ਤੋਂ ਪਹਿਲਾਂ
> ਇਜਾਜ਼ਤ ਦੀਆਂ ਗ਼ਲਤੀਆਂ ਦਿਓ।

## ਚੁੱਪਚਾਪ ਹੋਣ ਵਾਲੇ ਡਾਊਨਗ੍ਰੇਡ ਨੂੰ ਅਸਫਲ ਬਣਾਓ

ਸਪੈਸੀਫਿਕੇਸ਼ਨ ਦੀ ਅਨੁਕੂਲਤਾ ਮੈਟ੍ਰਿਕਸ ਕਹਿੰਦੀ ਹੈ ਕਿ ਪੁਰਾਣੇ ਸਰਵਰ ਨਾਲ ਆਧੁਨਿਕ-ਸਿਰਫ਼ ਕਲਾਇੰਟ
ਅਸਫਲ ਹੁੰਦਾ ਹੈ, ਅਤੇ ਕਲਾਇੰਟ **ਕਰਨਾ ਚਾਹੀਦਾ ਹੈ** ਪਹਿਲਾਂ ਜਾਂਚ ਤਾਂ ਜੋ ਉਹ
ਨਿਸ਼ਚਿਤ ਤੌਰ ’ਤੇ ਅਸਫਲ ਹੋਵੇ ਅਤੇ “ਵਰਤੋਂਕਾਰ ਨੂੰ ਕਾਰਵਾਈਯੋਗ ਗ਼ਲਤੀ ਦਿਖਾਏ”
([ਵਰਜਨਿੰਗ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
ਲੈਬ ਇਸ ਨੂੰ ਦੋ ਥਾਵਾਂ ’ਤੇ ਲਾਗੂ ਕਰਦੀ ਹੈ:

1. **ਕਨੈਕਟ ਕਰਦੇ ਸਮੇਂ.** `negotiate(allow_legacy=False)` ਗ਼ਲਤੀ ਦਿੰਦਾ ਹੈ
   `DowngradeRefusedError` ਜਦੋਂ ਜਾਂਚ ਦੱਸੇ ਕਿ ਸਰਵਰ ਪੁਰਾਣਾ ਹੈ।
2. **ਟ੍ਰੇਸ ਤੋਂ.** `require_modern(records)` ਗ਼ਲਤੀ ਦਿੰਦਾ ਹੈ `SilentDowngradeError`
   ਜਦੋਂ ਤੱਕ ਵਾਇਰ ਇੱਕ ਸਫਲ `server/discover` ਅਤੇ ਉਸ ਤੋਂ ਬਾਅਦ ਦੀ ਹਰ
   ਬੇਨਤੀ ਵਿੱਚ `2026-07-28` ਦਿਖਾਈ ਨਾ ਦੇਵੇ `_meta`. ਇਸ ਨੂੰ CI ਗਾਰਡ ਵਜੋਂ ਵਰਤੋ।

`test_client_requiring_modern_fails_loudly_on_old_peer` ਦੋਵਾਂ ਨੂੰ ਕਵਰ ਕਰਦਾ ਹੈ।
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` ਦਿਖਾਉਂਦਾ ਹੈ
ਕਿ ਦੂਜਾ ਗਾਰਡ ਕਿਉਂ ਮਹੱਤਵਪੂਰਨ ਹੈ: `Client(mode="2026-07-28")` ਕੋਈ ਜਾਂਚ ਨਹੀਂ ਭੇਜਦਾ, ਇਸ ਲਈ
ਪੁਰਾਣਾ ਪੀਅਰ ਚਲਾਉਂਦਾ ਹੈ `tools/call` ਇਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿ SDK ਜਵਾਬ ਰੱਦ ਕਰੇ। ਟ੍ਰੇਸ
ਦਿਖਾਉਂਦੀ ਹੈ ਕਿ ਕਾਲ ਚੱਲੀ, ਅਤੇ `require_modern` ਇਸ ਨੂੰ ਦਰਜ ਕਰਦਾ ਹੈ।

## ਅਸਮਰਥਿਤ ਦਾ ਮਤਲਬ ਅਸਫਲ ਨਹੀਂ

ਜਦੋਂ ਕਿਸੇ ਪੀਅਰ ਵੱਲੋਂ ਕੋਈ ਸਮਰੱਥਾ ਦਰਸਾਈ ਨਾ ਜਾਵੇ, ਜਾਂ ਕੋਈ ਟੂਲ ਸੂਚੀਬੱਧ ਨਾ ਹੋਵੇ, ਤਾਂ ਲੈਬ
ਰਿਪੋਰਟ ਕਰਦਾ ਹੈ `unsupported` ਅਤੇ ਕੁਝ ਨਹੀਂ ਭੇਜਦਾ। ਇੱਕ `failed` ਨਤੀਜੇ ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਬੇਨਤੀ
ਭੇਜੀ ਗਈ ਅਤੇ ਕੁਝ ਗੜਬੜ ਹੋਈ: ਇੱਕ JSON-RPC ਗਲਤੀ, `isError`, ਜਾਂ ਅਜਿਹਾ ਨਤੀਜਾ ਜੋ
ਟੂਲ ਦੇ `outputSchema`ਨਿਯਮਾਂ ਦੀ ਉਲੰਘਣਾ ਕਰਦਾ ਹੈ। ਦੋਵਾਂ ਲਈ ਵੱਖਰੇ ਹੱਲ ਚਾਹੀਦੇ ਹਨ। ਅਸਮਰਥਿਤ
ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਤੁਸੀਂ ਕੋਈ ਹੋਰ ਰਾਹ ਚੁਣੋ। ਅਸਫਲ ਹੋਣ ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਤੁਸੀਂ ਜਾਂਚ ਕਰੋ।

ਵਿੱਚ [tools specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
ਕਹਿੰਦੀ ਹੈ ਕਿ ਸਰਵਰਾਂ ਨੂੰ **ਲਾਜ਼ਮੀ ਤੌਰ 'ਤੇ** ਆਉਟਪੁੱਟ
ਸਕੀਮਾ ਦੇ ਅਨੁਕੂਲ ਸੰਰਚਿਤ ਨਤੀਜੇ ਵਾਪਸ ਕਰਨੇ ਚਾਹੀਦੇ ਹਨ, ਅਤੇ ਕਲਾਇੰਟਾਂ ਨੂੰ **ਕਰਨਾ ਚਾਹੀਦਾ ਹੈ** ਉਹਨਾਂ ਦੀ ਜਾਂਚ। SDK 2.3.0
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) 'ਤੇ ਜਾਂਚ ਕਰਦਾ ਹੈ ਅਤੇ "Invalid structured content returned by tool" ਗਲਤੀ ਦਿੰਦਾ ਹੈ (L1154)'ਤੇ।
ਲੈਬ ਇਸ ਨੂੰ `failed`ਵਜੋਂ ਰਿਪੋਰਟ ਕਰਦੀ ਹੈ, ਦੋਵਾਂ ਯੁੱਗਾਂ ਵਿੱਚ।

| ਮਾਮਲਾ | ਨਤੀਜਾ | ਜਾਂਚ |
| --- | --- | --- |
| `structuredContent` ਮੇਲ ਖਾਂਦਾ ਹੈ `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` ਉਲੰਘਣਾ ਕਰਦਾ ਹੈ `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| resources ਸਮਰੱਥਾ ਤੋਂ ਬਿਨਾਂ ਪੁਰਾਣਾ ਪੀਅਰ | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## ਭਾਸ਼ਾਵਾਂ ਦੇ ਅੰਤਰ

ਹਰ SDK ਵਿੱਚ ਕਿਤੇ ਨਾ ਕਿਤੇ 2025-11-25 ਡਿਫਾਲਟ ਵਜੋਂ ਰਹਿੰਦਾ ਹੈ, ਇਸ ਲਈ ਸਿਰਫ਼ ਅੱਪਗ੍ਰੇਡ ਕਰਨ ਨਾਲ ਤੁਸੀਂ
ਪੁਰਾਣੇ ਰਿਵਿਜ਼ਨ 'ਤੇ ਹੀ ਰਹਿ ਸਕਦੇ ਹੋ। ਇਹ ਸਾਰਣੀ ਦਿਖਾਉਂਦੀ ਹੈ ਕਿ ਕੀ ਬਦਲਣਾ ਹੈ। ਹਰ ਕਾਰਡ ਵਿੱਚ
ਵੇਰਵੇ ਅਤੇ ਸਰੋਤ ਦੀਆਂ ਲਾਈਨਾਂ ਹਨ।

| ਭਾਸ਼ਾ | ਪਹਿਲਾਂ (2025-11-25 ਸ਼ੈਲੀ) | ਬਾਅਦ (2026-07-28) | ਡਾਊਨਗ੍ਰੇਡ ਦਾ ਜਾਲ | ਸਰੋਤ | ਕਾਰਡ |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` ਨਾਲ `mode="auto"` ਜਾਂ `mode="2026-07-28"` | HTTP ਉੱਤੇ, `mode="auto"` ਸਿਰਫ਼ 401 ਮਿਲਣ 'ਤੇ ਡਾਊਨਗ੍ਰੇਡ ਕਰਦਾ ਹੈ; ਪਿੰਨ ਕਰਨ 'ਤੇ ਕੋਈ ਜਾਂਚ ਨਹੀਂ ਭੇਜੀ ਜਾਂਦੀ | [v2 ਵਿੱਚ ਮਾਈਗ੍ਰੇਟ ਕਰਨਾ](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Client, server, ਅਤੇ core 2.4.0 ਨਾਲ `@modelcontextprotocol/node` 2.1.2; `serveStdio()` ਜਾਂ `createMcpHandler()` ਦੇ ਨਾਲ `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | ਡਿਫਾਲਟ `connect()` ਹਾਲੇ ਵੀ 2025 ਵਾਲਾ ਹੈਂਡਸ਼ੇਕ ਹੈ | [2026-07-28 ਲਈ ਸਹਿਯੋਗ](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | Stateful HTTP; `ProtocolVersion` ਪੁਰਾਣੇ ਰਿਵਿਜ਼ਨ 'ਤੇ ਹੀ ਰਹਿੰਦਾ ਹੈ | `ProtocolVersion = "2026-07-28"` ਸਰਵਰ ਅਤੇ ਕਲਾਇੰਟ ਦੇ ਵਿਕਲਪਾਂ ਵਿੱਚ; `WithHttpTransport(o => o.Stateless = true)` | ਬਿਨਾਂ ਪਿੰਨ ਕੀਤਾ ਕਲਾਇੰਟ 5 ਸਕਿੰਟ ਬਾਅਦ ਫਾਲਬੈਕ ਕਰਦਾ ਹੈ `DiscoverProbeTimeout`, ਜਿਸ ਨੂੰ ਠੰਢੀ ਸ਼ੁਰੂਆਤ ਵਿੱਚ ਖੁੰਝਾਇਆ ਜਾ ਸਕਦਾ ਹੈ | [v2.0.0 ਰਿਲੀਜ਼](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` ਅਤੇ `.client`, ਜਿਸ ਵਿੱਚ ਪੁਰਾਣਾ stateless ਸਰਵਰ ਵੀ ਸ਼ਾਮਲ ਹੈ | `io.modelcontextprotocol.modern.server.McpServer` ਅਤੇ `.modern.client.McpClient`; Spring AI `protocol=MODERN` | ਪੁਰਾਣਾ stateless ਰੂਪ 2026-07-28 ਵਾਲਾ ਨਹੀਂ ਹੈ; ਸੈਟਿੰਗ ਤੋਂ ਬਿਨਾਂ Spring AI ਪੁਰਾਣੇ ਰੂਪ 'ਤੇ ਰਹਿੰਦਾ ਹੈ | [v2.2.0 ਰਿਲੀਜ਼](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` ਨਾਲ `ClientLifecycleMode::Discover` ਜਾਂ `Auto`; `with_legacy_session_mode(false)` | `serve()` ਹਾਲੇ ਵੀ ਚੱਲਦਾ ਹੈ `initialize` | [rmcp-v3.0.0 ਰਿਲੀਜ਼](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go ਅਤੇ Ruby ਇਸ ਕੋਰਸ ਦੇ ਟਰੈਕ ਨਹੀਂ ਹਨ।
[Go ਅਤੇ Ruby ਦੇ ਹਵਾਲਾ ਨੋਟ](cards/reference-go-ruby.md) Go 1.9.0 ਦੇ
`StreamableHTTPOptions.Stateless` ਅਤੇ Ruby 1.13.0 ਦੇ subscription bus ਬਾਰੇ ਹਨ।

> [!NOTE]
> ਅੰਤਰਾਂ ਵਾਲੀਆਂ ਕਤਾਰਾਂ ਹਰ SDK ਦੇ ਟੈਗ ਕੀਤੇ ਰਿਲੀਜ਼ ਨੋਟਾਂ ਅਤੇ ਸਰੋਤ ਤੋਂ ਲਈਆਂ ਗਈਆਂ ਹਨ।
> ਹੇਠਾਂ ਦਿੱਤਾ ਸਾਂਝਾ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ 2026-12-04 ਨੂੰ ਹਰ ਭਾਸ਼ਾ ਵਿੱਚ ਚਲਾਇਆ ਗਿਆ ਸੀ। ਹਰ ਕਾਰਡ
> ਦੱਸਦਾ ਹੈ ਕਿ ਲੇਖਕ ਨੇ ਇਸ ਦੇ ਹੋਰ ਕਿਹੜੇ ਸਨਿੱਪਟ ਚਲਾਏ ਸਨ।

### ਹਰ ਭਾਸ਼ਾ ਨੂੰ ਇੱਕੋ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਨਾਲ ਜਾਂਚੋ

ਹਰ ਭਾਸ਼ਾ ਦਾ stateless core ਸਰਵਰ ਉਹੀ ਨੌਂ-ਕਦਮੀ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਦੁਬਾਰਾ ਚਲਾਉਂਦਾ ਹੈ
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) ਨਾਲ
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)। ਹਰ ਇੱਕ ਨੂੰ ਇੱਥੋਂ ਚਲਾਓ
`03-GettingStarted/17-stateless-core/solution/<language>`:

| ਭਾਸ਼ਾ | ਫੋਲਡਰ | ਬਿਲਡ | ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਜਾਂਚ | ਇੱਥੇ ਚਲਾਓ |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | ਹਾਂ: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` ਫਿਰ `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | ਹਾਂ, stdio ਲਈ ਇੱਕ ਅਸਥਾਈ ਹੱਲ ਨਾਲ (ਹੇਠਾਂ ਵੇਖੋ) |
| C# | `dotnet` | `dotnet restore` ਫਿਰ `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | ਹਾਂ: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | ਹਾਂ: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | ਹਾਂ: `Ran 1 test`, `OK` |

ਕਮਾਂਡਾਂ ਵਿੱਚ Windows ਪਾਥ ਵਰਤੇ ਗਏ ਹਨ। macOS ਜਾਂ Linux 'ਤੇ ਫਾਰਵਰਡ ਸਲੈਸ਼ ਵਰਤੋ।
ਨਮੂਨਾ CI ਸਾਰੀਆਂ ਪੰਜ ਭਾਸ਼ਾਵਾਂ ਲਈ ਉਹੀ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਚਲਾਉਂਦਾ ਹੈ।

ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਵਿੱਚ SDK ਦਾ ਇੱਕ ਅੰਤਰ ਸਾਹਮਣੇ ਆਇਆ। TypeScript SDK 2.4.0 ਦਾ `serveStdio`
ਪਹਿਲੀ ਆਧੁਨਿਕ ਬੇਨਤੀ ਤੋਂ ਬਾਅਦ ਪ੍ਰੋਟੋਕੋਲ ਵਰਜਨ ਦੀ ਜਾਂਚ ਕਰਨਾ ਬੰਦ ਕਰ ਦਿੰਦਾ ਹੈ, ਇਸ ਲਈ ਇੱਕ
ਅਸਮਰਥਿਤ ਵਰਜਨ ਸਰਵਰ ਤੱਕ ਪਹੁੰਚ ਗਿਆ, ਵਾਪਸ ਕਰਨ ਦੀ ਬਜਾਏ `-32022`।
TypeScript ਹੱਲ ਹਰ ਬੇਨਤੀ ਲਈ ਲੇਬਲ ਵਾਲੀ ਜਾਂਚ ਜੋੜਦਾ ਹੈ।
[TypeScript ਕਾਰਡ](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
ਇਸ ਬਾਰੇ ਦੱਸਦਾ ਹੈ।

ਵਿੱਚ [ਸਮਰੱਥਾਵਾਂ ਦੀ ਮੈਟ੍ਰਿਕਸ](capability-matrix.md) ਹਰ ਵਿਸ਼ੇਸ਼ਤਾ ਅਤੇ
ਭਾਸ਼ਾ ਲਈ ਉਹ ਜਾਂਚ ਦਿੱਤੀ ਗਈ ਹੈ ਜੋ ਇਸ ਨੂੰ ਸਾਬਤ ਕਰਦੀ ਹੈ, ਉਹ ਮਾਮਲੇ ਜੋ
ਅਸਮਰਥਿਤ ਹੋਣ ਦੀ ਉਮੀਦ ਹੈ, ਅਤੇ ਕਿਸੇ ਖਾਨੇ ਦਾ UNVERIFIED ਹੋਣ ਦਾ ਕਾਰਨ।

ਵਿਕਲਪਿਕ [ਤਾਰੀਖ਼ ਵਾਲਾ ਰਿਮੋਟ ਅਵਲੋਕਨ](remote-observations/README.md) ਦਿਖਾਉਂਦਾ ਹੈ
ਕਿ ਇਹ ਫ਼ਰਕ ਕਿਉਂ ਮਹੱਤਵਪੂਰਨ ਹੈ: 5 ਦਸੰਬਰ ਨੂੰ Microsoft Learn ਨੇ ਆਧੁਨਿਕ
ਖੋਜ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ, ਜਦਕਿ ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਚੁਣੇ ਪੁਰਾਣੇ ਕਨੈਕਸ਼ਨ ਨੇ 2025-06-18 ਨਾਲ ਗੱਲਬਾਤ ਕੀਤੀ।
ਇਹ ਕੈਪਚਰ ਕੋਰਸ ਦੇ ਜੁਲਾਈ ਵਾਲੇ ਟੀਚੇ ਨੂੰ ਨਹੀਂ ਬਦਲਦੇ। ਆਮ ਲੈਬ ਆਫ਼ਲਾਈਨ ਹੀ ਰਹਿੰਦੀ ਹੈ।

## ਟੀਅਰ ਅਤੇ ਟੂਲ ਵੱਖਰੇ ਸਵਾਲਾਂ ਦੇ ਜਵਾਬ ਦਿੰਦੇ ਹਨ

- **SDK ਟੀਅਰ.** ਵਿੱਚ [SDK ਸੂਚੀ](https://modelcontextprotocol.io/docs/sdk),
  Rust ਅਤੇ Ruby ਟੀਅਰ 1 ਵਿੱਚ ਹਨ ਅਤੇ Java ਟੀਅਰ 2 ਵਿੱਚ। ਟੀਅਰ ਦਾ ਮਤਲਬ ਇਹ ਨਹੀਂ ਕਿ
  ਐਕਸਟੈਂਸ਼ਨ ਲਈ ਸਹਿਯੋਗ ਮਿਲੇਗਾ: [SDK tiers ਪੰਨਾ](https://modelcontextprotocol.io/community/sdk-tiers)
  ਕਹਿੰਦਾ ਹੈ ਕਿ Tasks ਵਰਗੀਆਂ ਐਕਸਟੈਂਸ਼ਨਾਂ "ਕਿਸੇ ਵੀ ਟੀਅਰ ਲਈ ਲਾਜ਼ਮੀ ਨਹੀਂ ਹਨ।"
- **ਤਿੰਨ ਜਾਂਚਾਂ, ਤਿੰਨ ਸਵਾਲ.** ਪੈਕੇਜ ਰੀਸਟੋਰ ਇਹ ਜਵਾਬ ਦਿੰਦਾ ਹੈ: "ਕੀ ਪਿੰਨ ਕੀਤੇ
  ਵਰਜਨ ਹੱਲ ਹੁੰਦੇ ਹਨ?" [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  ਦੀ ਸਫਲਤਾ ਇਹ ਜਵਾਬ ਦਿੰਦੀ ਹੈ: "ਕੀ ਇਸ ਸਰਵਰ ਨੇ ਇਸ ਇੱਕ ਕਲਾਇੰਟ ਨੂੰ ਜਵਾਬ ਦਿੱਤਾ?" ਸਫਲ
  [upstream conformance](https://github.com/modelcontextprotocol/conformance)
  ਦ੍ਰਿਸ਼ ਇਹ ਜਵਾਬ ਦਿੰਦਾ ਹੈ: "ਕੀ ਸਰਵਰ ਉਸ ਦ੍ਰਿਸ਼ ਦੀ ਉਮੀਦ ਅਨੁਸਾਰ ਵਰਤਾਅ ਕਰਦਾ ਹੈ?"
  Conformance v0.1.16, 2026-07-28 ਵਾਲੇ
  ਰਿਵਿਜ਼ਨ ਤੋਂ ਪਹਿਲਾਂ, 2026-03-27 ਨੂੰ ਪ੍ਰਕਾਸ਼ਿਤ ਹੋਇਆ ਸੀ; ਇਸ ਲਈ ਜਾਂਚੋ ਕਿ ਦ੍ਰਿਸ਼ ਉਸ ਰਿਵਿਜ਼ਨ ਨੂੰ ਸ਼ਾਮਲ ਕਰਦਾ ਹੈ ਜਿਸ ਨੂੰ ਤੁਸੀਂ ਟੀਚਾ ਬਣਾ ਰਹੇ ਹੋ। ਇਨ੍ਹਾਂ ਤਿੰਨਾਂ ਵਿੱਚੋਂ ਕੋਈ ਵੀ
  ਇਹ ਨਹੀਂ ਦੱਸਦਾ ਕਿ ਕਿਸੇ ਖਾਸ ਕਨੈਕਸ਼ਨ ਨੇ ਕਿਹੜਾ ਰਿਵਿਜ਼ਨ ਵਰਤਿਆ। ਟ੍ਰੇਸ
  ਇਹ ਦੱਸਦੀ ਹੈ।

## ਲੈਬ ਚਲਾਓ

ਵਿੱਚੋਂ [`solution/python`](solution/python/README.md)ਪਿੰਨ ਕੀਤਾ SDK ਇੰਸਟਾਲ ਕਰੋ
ਅਤੇ ਪਹਿਲਾਂ ਇੱਕ ਆਧੁਨਿਕ ਪੀਅਰ, ਫਿਰ ਇੱਕ ਪੁਰਾਣਾ ਪੀਅਰ ਅਜ਼ਮਾਓ:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

ਉਮੀਦ ਕੀਤੀ ਆਉਟਪੁੱਟ:

```text
Negotiated: modern 2026-07-28 (server/discover returned a DiscoverResult)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: ok - 0 resources
Trace proves: modern 2026-07-28 (server/discover succeeded and every later request carried 2026-07-28)

DowngradeRefusedError: server/discover failed with -32601 (Method not found). The peer may be a 2025-11-25 server, but this client requires 2026-07-28 and won't fall back to initialize.
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (server/discover failed with -32601 (Method not found))
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

ਦੂਜੀ ਕਮਾਂਡ ਜਾਣਬੁੱਝ ਕੇ ਕੋਡ 1 ਨਾਲ ਬਾਹਰ ਨਿਕਲਦੀ ਹੈ।
[Python ਹੱਲ](solution/python/README.md) ਹੋਰ ਪੀਅਰਾਂ ਦੀ ਸੂਚੀ ਦਿੰਦਾ ਹੈ: ਇੱਕ ਚੁੱਪ
ਪੀਅਰ, ਇੱਕ ਗ਼ਲਤ ਡਾਟਾ ਭੇਜਣ ਵਾਲਾ, ਅਤੇ ਇੱਕ ਜੋ ਇਜਾਜ਼ਤ ਦੀ ਗਲਤੀ ਨਾਲ ਇਨਕਾਰ ਕਰਦਾ ਹੈ।

## ਜਾਂਚੋ

ਵਿੱਚੋਂ `solution/python`ਚਲਾਓ:

```powershell
python -W error -m unittest -v test_migration
```

ਉਮੀਦ ਕਰੋ `Ran 25 tests` ਅਤੇ `OK`। ਟੈਸਟ ਸੂਟ ਨੂੰ ਨੈੱਟਵਰਕ ਦੀ ਲੋੜ ਨਹੀਂ, ਅਤੇ ਟੈਸਟ
ਜੋ ਚੁੱਪ ਪੀਅਰ ਦੀ ਉਡੀਕ ਕਰਦੇ ਹਨ, ਉਹ ਸੌਣ ਦੀ ਬਜਾਏ 0.5-ਸਕਿੰਟ ਦੇ ਸਮਾਂ-ਅੰਤਰਾਲ ਤੋਂ ਬਾਅਦ ਪਾਸ ਹੋ ਜਾਂਦੇ ਹਨ। ਇਹ
ਇਹ ਵੀ ਜਾਂਚਦਾ ਹੈ ਕਿ:

- ਕਮਿਟ ਕੀਤੇ ਪਹਿਲਾਂ, ਬਾਅਦ ਅਤੇ ਫਾਲਬੈਕ ਟ੍ਰੇਸ 2025-11-25,
  2026-07-28 ਅਤੇ ਜਾਣਬੁੱਝ ਕੇ ਕੀਤੇ ਫਾਲਬੈਕ ਨੂੰ ਸਾਬਤ ਕਰਦੇ ਹਨ, ਅਤੇ ਨਵਾਂ ਕੈਪਚਰ ਉਹਨਾਂ ਨਾਲ ਮੇਲ ਖਾਂਦਾ ਹੈ
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 ਇੱਕ `x-mcp-header` ਐਨੋਟੇਸ਼ਨ ਨੂੰ `float` ਪੈਰਾਮੀਟਰ 'ਤੇ
  ਟੂਲ ਰਜਿਸਟਰ ਕਰਦੇ ਸਮੇਂ (`test_x_mcp_header_is_validated_at_registration`).
  ਨਾਮਨਜ਼ੂਰ ਕਰਦਾ ਹੈ [tools specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  ਇਸ ਐਨੋਟੇਸ਼ਨ ਦੀ ਇਜਾਜ਼ਤ ਸਿਰਫ਼ integer, string ਅਤੇ boolean ਪੈਰਾਮੀਟਰਾਂ 'ਤੇ ਦਿੰਦੀ ਹੈ।

ਵਿੱਚ [Python ਹੱਲ ਦੀ README](solution/python/README.md#verify) ਸਾਰੇ 25
ਟੈਸਟਾਂ ਨੂੰ ਉਹਨਾਂ ਗੱਲਾਂ ਨਾਲ ਜੋੜਦੀ ਹੈ ਜਿਨ੍ਹਾਂ ਨੂੰ ਉਹ ਸਾਬਤ ਕਰਦੇ ਹਨ।

## ਸਰੋਤ ਦਾ ਮੂਲ

- ਨਿਰਧਾਰਨ 2026-07-28:
  [stdio ਪਿਛੜੀ ਅਨੁਕੂਲਤਾ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [Streamable HTTP ਪਿਛੜੀ ਅਨੁਕੂਲਤਾ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [ਵਰਜਨਿੰਗ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [ਜੀਵਨ-ਚੱਕਰ](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [ਟੂਲ](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  ਅਤੇ [ਤਬਦੀਲੀ-ਸੂਚੀ](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, ਅਤੇ
  `src/mcp/server/mcpserver/tools/base.py`।
  [v2.3.0 ਰਿਲੀਜ਼ ਨੋਟ](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਸਮੇਂ ਦੀ `x-mcp-header` ਜਾਂਚ ਬਾਰੇ ਦੱਸਦੇ ਹਨ (#3620).
- ਹਰ ਕਾਰਡ ਵਿੱਚ TypeScript, C#, Java, Rust, Go ਅਤੇ Ruby ਦੇ ਸਰੋਤ ਸੂਚੀਬੱਧ ਹਨ
  [ਕਾਰਡ](#language-deltas).
- ਵਿੱਚ ਮੌਜੂਦ ਸਥਿਰ ਪੀਅਰ `solution/python` ਆਪਣੇ ਵਾਇਰ ਬਾਈਟਾਂ ਲਈ ਸਿਰਫ਼ ਮਿਆਰੀ ਲਾਇਬ੍ਰੇਰੀ ਵਰਤਦੇ ਹਨ
  ਇਸ ਲਈ SDK ਅੱਪਗ੍ਰੇਡ ਉਹਨਾਂ ਵੱਲੋਂ ਭੇਜੀ ਜਾਣ ਵਾਲੀ ਚੀਜ਼ ਨੂੰ ਨਹੀਂ ਬਦਲ ਸਕਦਾ।

ਵਾਪਸ ਜਾਓ [ਮੋਡੀਊਲ ਦੇ ਸਿੱਖਣ ਮਾਰਗ 'ਤੇ](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->