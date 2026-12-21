# ನವೆಂಬರ್‌ನ ಪೀರ್‌ಗೆ ವಲಸೆ ಮಾಡಿ, ಯಾವ ಪ್ರೋಟೋಕಾಲ್ ಬಳಕೆಯಾಯಿತು ಎಂಬುದನ್ನು ಸಾಬೀತುಪಡಿಸಿ

> ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸುವುದು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

SDK ಅನ್ನು ಅಪ್‌ಗ್ರೇಡ್ ಮಾಡಿದರೆ ನಿಮ್ಮ ಸಂಪರ್ಕ ಯಾವ ಪ್ರೋಟೋಕಾಲ್ ಬಳಸುತ್ತದೆ ಎಂಬುದು ತಿಳಿಯುವುದಿಲ್ಲ. ಒಂದು
2026-07-28 ಗಾಗಿ ನಿರ್ಮಿಸಿದ ಕ್ಲೈಂಟ್, ಹಳೆಯ
ಸರ್ವರ್‌ನೊಂದಿಗೆ 2025-11-25 ಬಳಸಿ ಸಂವಹನ ನಡೆಸಬಹುದು; ಯಾವುದೂ ವಿಫಲವಾಗುವುದಿಲ್ಲ. ಈ ಪ್ರಯೋಗಾಲಯದಲ್ಲಿ ನೀವು ಹಳೆಯ ಮತ್ತು ಹೊಸ ಪೀರ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿ, ಅನುಮತಿಸಿದಾಗ ಮಾತ್ರ
ನವೆಂಬರ್ ಪರಿಷ್ಕರಣೆಗೆ ಹಿಂತಿರುಗಿ, ಯಾವ ಪರಿಷ್ಕರಣೆ ಬಳಕೆಯಾಯಿತು ಎಂಬುದನ್ನು ಸಾಬೀತುಪಡಿಸುವ
ವೈರ್ ಟ್ರೇಸ್ ದಾಖಲಿಸುತ್ತೀರಿ.

ಇದನ್ನು ಒಂದು ಫೋನ್ ಕರೆಯಂತೆ ಪರಿಗಣಿಸಿ. ನೀವು, "ನೀವು ಹೊಸ
ಉಪಭಾಷೆ ಮಾತನಾಡುತ್ತೀರಾ?" ಎಂದು ಕೇಳಿ ಆರಂಭಿಸುತ್ತೀರಿ. ಅವರು ಅದರಲ್ಲಿ ಉತ್ತರಿಸಿದರೆ ಮುಂದುವರಿಯುತ್ತೀರಿ. "ಹೌದು, ಆದರೆ ಈ
ಆವೃತ್ತಿಗಳಲ್ಲಿ ಮಾತ್ರ" ಎಂದು ಅವರು ಹೇಳಿದರೆ, ಅವುಗಳಲ್ಲಿ ಒಂದನ್ನು ಆರಿಸಿ ಹೊಸ ಉಪಭಾಷೆಯನ್ನೇ ಬಳಸುತ್ತೀರಿ. ಅವರು
ಗೊಂದಲಕ್ಕೊಳಗಾದರೆ ಅಥವಾ ಉತ್ತರಿಸದಿದ್ದರೆ, ಅನುಮತಿ ಇದ್ದಾಗ ಮಾತ್ರ ಹಳೆಯ ಉಪಭಾಷೆಗೆ
ಬದಲಾಗುತ್ತೀರಿ. "ಈ ಸಂಖ್ಯೆಗೆ ಕರೆ ಮಾಡಲು ನಿಮಗೆ ಅನುಮತಿಯಿಲ್ಲ" ಎಂದು ಅವರು ಹೇಳಿದರೆ, ನೀವು
ಉಪಭಾಷೆ ಬದಲಾಯಿಸುವುದಿಲ್ಲ. ಹೋಗಿ ಅನುಮತಿ ಪಡೆದುಕೊಳ್ಳುತ್ತೀರಿ.

## ಕಲಿಕೆಯ ಉದ್ದೇಶಗಳು

- ವೈರ್‌ನಲ್ಲಿ 2025-11-25 ಸಂಪರ್ಕವನ್ನು 2026-07-28 ಸಂಪರ್ಕದೊಂದಿಗೆ ಹೋಲಿಸಿ.
- ಇದರಿಂದ ಪರಿಶೀಲಿಸಿ `server/discover` ಮತ್ತು ಸ್ಪೆಕ್ ನಿರ್ದಿಷ್ಟಪಡಿಸುವ ಪ್ರತಿಯೊಂದು ಫಲಿತಾಂಶವನ್ನೂ ನಿರ್ವಹಿಸಿ.
- 2026-07-28 ಅಗತ್ಯವಿರುವ ಕ್ಲೈಂಟ್ ಅನ್ನು ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಇಳಿಯದೆ, ಸ್ಪಷ್ಟವಾಗಿ ವಿಫಲವಾಗುವಂತೆ ಮಾಡಿ.
- ಅನುಮತಿ ದೋಷಗಳನ್ನು ನಿಮ್ಮ ಹಿಂತಿರುಗುವ ತರ್ಕದಿಂದ ಹೊರಗಿಡಿ.
- ಬೆಂಬಲವಿಲ್ಲದ ವೈಶಿಷ್ಟ್ಯವನ್ನು ವಿಫಲವಾದ ವೈಶಿಷ್ಟ್ಯಕ್ಕಿಂತ ಭಿನ್ನವಾಗಿ ವರದಿ ಮಾಡಿ.
- Python, TypeScript, C#, Java ಮತ್ತು Rust ಗಾಗಿ ವಲಸೆ ಬದಲಾವಣೆಗಳನ್ನು ಹುಡುಕಿ,
  ಪ್ರತಿಯೊಂದನ್ನೂ ಒಂದು ಸಾಮಾನ್ಯ ವೈರ್ ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್‌ನೊಂದಿಗೆ ಪರಿಶೀಲಿಸಿ.

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

ಮೊದಲು ಪೂರ್ಣಗೊಳಿಸಿ [ಸ್ಥಿತಿರಹಿತ ವಿನಂತಿಗಳು ಮತ್ತು ಸ್ಪಷ್ಟ ಹ್ಯಾಂಡಲ್‌ಗಳು](../17-stateless-core/README.md)
ಅದನ್ನು ಮೊದಲು. ಅದು ಪರಿಚಯಿಸುತ್ತದೆ `server/discover`, ಪ್ರತಿ ವಿನಂತಿಗೆ `_meta`, ಮತ್ತು ಈ ಪ್ರಯೋಗಾಲಯ ಮರುಬಳಕೆ ಮಾಡುವ ಸಾಮಾನ್ಯ
ವೈರ್ ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್ ಅನ್ನು.

| ಭಾಷೆ | ರನ್‌ಟೈಮ್ | ನಿರ್ದಿಷ್ಟ SDK | ಸೂಚನೆಗಳು |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python ಪರಿಹಾರ](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [TypeScript ಪರಿಹಾರ](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [C# ಪರಿಹಾರ](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Rust ಪರಿಹಾರ](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Java ಪರಿಹಾರ](solution/java/README.md) |

ಪ್ರಯೋಗಾಲಯ ಆಫ್‌ಲೈನ್‌ನಲ್ಲಿ ನಡೆಯುತ್ತದೆ. ಪ್ರತಿಯೊಂದು ಪೀರ್ ಸ್ಥಳೀಯ ಪ್ರಕ್ರಿಯೆಯಾಗಿದ್ದು, ಕ್ಲೌಡ್ ಸಂಪನ್ಮೂಲಗಳು ಅಥವಾ
ರುಜುವಾತುಗಳ ಅಗತ್ಯವಿಲ್ಲ. Python ಮುಖ್ಯ ಮಾರ್ಗವಾಗಿದೆ, ಮತ್ತು ಸ್ಥಿರಗೊಳಿಸಿದ Python ಪೀರ್‌ಗಳು
ನಲ್ಲಿ [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) ಎಲ್ಲ ಭಾಷೆಗಳಿಗೂ ಸೇವೆ ಒದಗಿಸುತ್ತವೆ. TypeScript,
C#, Rust ಮತ್ತು Java ಪರಿಹಾರಗಳು ತಮ್ಮದೇ SDK ಬಳಸಿ ಅದೇ ಪೀರ್‌ಗಳನ್ನು ನಿಯಂತ್ರಿಸಿ, ತಮ್ಮದೇ ಟ್ರೇಸ್‌ಗಳನ್ನು
ದಾಖಲಿಸುತ್ತವೆ. Java SDK 2.2.0 ನಲ್ಲಿ ಸ್ವಯಂಚಾಲಿತ ಹಿಂತಿರುಗುವಿಕೆ ಇಲ್ಲ, ಆದ್ದರಿಂದ Java
ಪರಿಹಾರವು ಆವೃತ್ತಿ ಇಳಿಸುವುದನ್ನು ಸ್ಪಷ್ಟ ಆಯ್ಕೆಯನ್ನಾಗಿಸುತ್ತದೆ. ಪ್ರತಿಯೊಂದು ಭಾಷೆಗೂ ಒಂದು
[ವಲಸೆ ಕಾರ್ಡ್](#language-deltas)ಸಿಗುತ್ತದೆ. Go ಕೇವಲ ಉಲ್ಲೇಖ ಟಿಪ್ಪಣಿ.

## ಪರಿಷ್ಕರಣೆಗಳ ನಡುವಿನ ಬದಲಾವಣೆಗಳು

ಈ [2026-07-28 ಬದಲಾವಣೆಗಳ ದಾಖಲೆ](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
ಇವುಗಳನ್ನು ತೆಗೆದುಹಾಕುತ್ತದೆ `initialize` ಹ್ಯಾಂಡ್‌ಶೇಕ್ ಮತ್ತು ಸೆಷನ್‌ಗಳನ್ನು (SEP-2575, SEP-2567). ಇವು
ವೈರ್‌ನಲ್ಲಿ ಕಾಣಬಹುದಾದ ಬದಲಾವಣೆಗಳ ಸಾಲುಗಳು:

| | 2025-11-25 (ಹಿಂದೆ) | 2026-07-28 (ನಂತರ) |
| --- | --- | --- |
| ಆರಂಭಿಸುವುದು | `initialize`, ನಂತರ `notifications/initialized` | ಐಚ್ಛಿಕ `server/discover` ಪರಿಶೀಲನೆ |
| ಆವೃತ್ತಿ ಇರುವ ಸ್ಥಳ | ಹ್ಯಾಂಡ್‌ಶೇಕ್‌ನಲ್ಲಿ, ಪ್ರತಿ ಸಂಪರ್ಕಕ್ಕೆ ಒಮ್ಮೆ | ನಲ್ಲಿ `_meta` ಪ್ರತಿ ವಿನಂತಿಯಲ್ಲೂ |
| ಸರ್ವರ್ ಗುರುತು | `serverInfo` ಇದರಲ್ಲಿ `initialize` ಫಲಿತಾಂಶ | `io.modelcontextprotocol/serverInfo` ಫಲಿತಾಂಶದಲ್ಲಿ `_meta` |
| ಸ್ಥಿತಿ | ಪ್ರತಿ ಸಂಪರ್ಕಕ್ಕೆ ಒಂದು ಸೆಷನ್ (`Mcp-Session-Id` HTTP ನಲ್ಲಿ) | ಯಾವುದೂ ಇಲ್ಲ; ಪ್ರತಿಯೊಂದು ವಿನಂತಿಯೂ ಸ್ವತಂತ್ರ ([ಜೀವನಚಕ್ರ](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| ಫಲಿತಾಂಶಗಳು | ಸರಳ ಫಲಿತಾಂಶ ವಸ್ತುಗಳು | ಇವುಗಳನ್ನು ಒಳಗೊಂಡಿರುತ್ತವೆ `resultType`, ಉದಾಹರಣೆಗೆ `"complete"` (SEP-2322); ಪಟ್ಟಿಯ ಫಲಿತಾಂಶಗಳೂ ಇದನ್ನು ಒಳಗೊಂಡಿರುತ್ತವೆ `ttlMs` ಮತ್ತು `cacheScope` (SEP-2549) |
| ಆವೃತ್ತಿ ಹೊಂದಿಕೆಯಾಗದಿರುವುದು | ಸರ್ವರ್ ತನ್ನ ಉತ್ತರದಲ್ಲಿ ಒಂದು ಆವೃತ್ತಿಯನ್ನು ಆಯ್ಕೆಮಾಡುತ್ತದೆ | `-32022` `UnsupportedProtocolVersionError` ಇದರೊಂದಿಗೆ `data.supported` ([ಆವೃತ್ತಿ ನಿರ್ವಹಣೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

Python ನಲ್ಲಿ, ಸರ್ವರ್ ಬದಲಾವಣೆ ಚಿಕ್ಕದಾಗಿದೆ. `MCPServer` ಇದನ್ನು ಬದಲಿಸುತ್ತದೆ `FastMCP`, ಮತ್ತು
ಅದೇ ಪ್ರಕ್ರಿಯೆಯು ಹಳೆಯ ಕ್ಲೈಂಟ್‌ನ ಹ್ಯಾಂಡ್‌ಶೇಕ್ ಅನ್ನು ಇನ್ನೂ ಸ್ವೀಕರಿಸುತ್ತದೆ. ಅದಕ್ಕಾಗಿಯೇ ಒಂದು ಸರ್ವರ್,
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py)ಹಿಂದಿನ ಮತ್ತು ನಂತರದ ಟ್ರೇಸ್‌ಗಳನ್ನು ಸೃಷ್ಟಿಸಿತು
ಕೆಳಗೆ:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

ಕ್ಲೈಂಟ್‌ನ ಬದಲಾವಣೆಯಲ್ಲೇ ಆವೃತ್ತಿ ಇಳಿಸುವಿಕೆ ಅಡಗಿರುತ್ತದೆ. ಕೈಯಿಂದ ನಿರ್ಮಿಸಿದ ಲೇಯರ್‌ಗಳು ಇನ್ನೂ
SDK 2.3.0 ನಲ್ಲಿ 2025-11-25 ಬಳಸುತ್ತವೆ. `Client` ಪೂರ್ವನಿಯೋಜಿತವಾಗಿ ಪರಿಶೀಲಿಸುತ್ತದೆ:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

ಈ [Python ಕಾರ್ಡ್](cards/python.md) ಹಿಂದಿನ ಮತ್ತು ನಂತರದ ಸಂಪೂರ್ಣ ವಿವರಗಳ ಜೊತೆಗೆ
ಮೋಡ್ ಕೋಷ್ಟಕ ಮತ್ತು ಸೆರೆಹಿಡಿದ ಟ್ರೇಸ್‌ಗಳನ್ನೂ ಹೊಂದಿದೆ.

## ವೈರ್ ಓದಿ: ಹಿಂದಿನ ಸ್ಥಿತಿ, ನಂತರದ ಸ್ಥಿತಿ ಮತ್ತು ಹಿಂತಿರುಗುವಿಕೆ

ಇದು ಪ್ರಯೋಗಾಲಯದ ಟಿಪ್ಪಣಿಗಳಿರುವ ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್. ಇದನ್ನು ಕಮಿಟ್ ಮಾಡಿದ ಮೂರು
ಟ್ರೇಸ್‌ಗಳಿಂದ [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces)ರಚಿಸಲಾಗಿದೆ. ಪ್ರತಿಯೊಂದು `→` ಅಥವಾ `←`
ಸಾಲು ಒಂದೊಂದು JSON-RPC ಸಂದೇಶವಾಗಿದ್ದು, ಸಂಕ್ಷಿಪ್ತಗೊಳಿಸಲಾಗಿದೆ; `…` ಕ್ಷೇತ್ರಗಳನ್ನು ಕಡಿತಗೊಳಿಸಿದ ಸ್ಥಳಗಳನ್ನು ಸೂಚಿಸುತ್ತದೆ.
`→` ಕ್ಲೈಂಟ್‌ನಿಂದ ಸರ್ವರ್‌ಗೆ, ಮತ್ತು `←` ಸರ್ವರ್‌ನಿಂದ ಕ್ಲೈಂಟ್‌ಗೆ ಹೋಗುವ ಸಂದೇಶ.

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

ಟ್ರೇಸ್ ಫೈಲ್‌ಗಳು ಇವುಗಳನ್ನೂ ಒಳಗೊಂಡಿವೆ `event` ಉದಾಹರಣೆಗೆ ದಾಖಲೆಗಳು `probe` ಮತ್ತು `negotiated`.
ಅವು ವೈರ್ ಸಂದೇಶಗಳಲ್ಲ, ಕ್ಲೈಂಟ್‌ನ ಟಿಪ್ಪಣಿಗಳು. `prove_revision()` ಇವುಗಳನ್ನು ನಿರ್ಲಕ್ಷಿಸಿ
ಸಂದೇಶಗಳನ್ನಷ್ಟೇ ಆಧರಿಸಿ ಯಾವ ಯುಗ ಎಂಬುದನ್ನು ನಿರ್ಧರಿಸುತ್ತದೆ.

> [!TIP]
> ಈ ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್ ಓದುವುದಕ್ಕಾಗಿ. ಯಂತ್ರದಿಂದ ಪರಿಶೀಲಿಸಲಾದದ್ದು
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) ಇದರಲ್ಲಿದೆ
> ಸ್ಥಿತಿರಹಿತ ಕೋರ್ ಪಾಠ. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> ಯಾವುದೇ ಭಾಷೆಯ ಸರ್ವರ್ ವಿರುದ್ಧ ಇದನ್ನು ಮರುಚಲಾಯಿಸುತ್ತದೆ; ಇದನ್ನು
> [ಎಲ್ಲ ಭಾಷೆಗಳನ್ನೂ ಒಂದು ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್‌ನೊಂದಿಗೆ ಪರಿಶೀಲಿಸಿ](#check-every-language-against-one-transcript).

## ಎಂದು ತೋರಿಸಲಾಗಿದೆ

ಈ [stdio ಹಿಮ್ಮುಖ-ಹೊಂದಾಣಿಕೆ ನಿಯಮಗಳು](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
ಎರಡೂ ಯುಗಗಳನ್ನು ಬೆಂಬಲಿಸುವ ಕ್ಲೈಂಟ್ **ಮಾಡಬೇಕು** ಇದರಿಂದ ಪರಿಶೀಲಿಸಬೇಕು `server/discover`
ಬೇರೆ ಯಾವುದೇ ವಿನಂತಿಗೂ ಮೊದಲು. ಫಲಿತಾಂಶವೇ ಯಾವ ಯುಗ ಎಂಬುದನ್ನು ನಿರ್ಧರಿಸುತ್ತದೆ:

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

ಹಿಂತಿರುಗುವಿಕೆ **ಮಾಡಬಾರದು** ಒಂದು ನಿರ್ದಿಷ್ಟ ದೋಷ ಕೋಡ್‌ಗೆ ಮಾತ್ರ ಆಧಾರವಾಗಿರಬಾರದು, ಏಕೆಂದರೆ ಹಳೆಯ
ಸರ್ವರ್‌ಗಳು, ಪರಿಚಯವಿಲ್ಲದ ಪೂರ್ವ-`initialize` ವಿನಂತಿಗೆ "ಅನುಷ್ಠಾನ-ನಿರ್ಧರಿತ
ದೋಷಗಳು" ಎಂದು ಉತ್ತರಿಸಬಹುದು (ಸಾಮಾನ್ಯವಾಗಿ `-32601` ಅಥವಾ `-32602`) ಯಾವ ಉತ್ತರವೂ ಇಲ್ಲ"
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### ಫಲಿತಾಂಶಗಳು

| ಪರಿಶೀಲನೆಯ ಫಲಿತಾಂಶ | ಸ್ಪೆಕ್‌ನ ತೀರ್ಮಾನ | ಈ ಪ್ರಯೋಗಾಲಯದ `negotiate()` | SDK 2.3.0 `mode="auto"` | ಪರೀಕ್ಷೆ |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | ಆಧುನಿಕ. ಒಂದು ಆವೃತ್ತಿಯನ್ನು ಆಯ್ಕೆಮಾಡಿ `supportedVersions`. | ಆಧುನಿಕ | ಆಧುನಿಕ | `test_discover_success_runs_modern` |
| (b) `-32022` ಪರಸ್ಪರ ಹೊಂದುವ ಆವೃತ್ತಿಯೊಂದಿಗೆ | ಆಧುನಿಕ. ಪಟ್ಟಿಯಲ್ಲಿರುವ ಆವೃತ್ತಿಯನ್ನು ಬಳಸಿ; ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಇಳಿಯಬೇಡಿ. | ಆ ಆವೃತ್ತಿಯಲ್ಲಿ ಒಮ್ಮೆ ಮರುಪ್ರಯತ್ನಿಸುತ್ತದೆ | ಒಮ್ಮೆ ಮರುಪ್ರಯತ್ನಿಸುತ್ತದೆ | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, ಪರಸ್ಪರ ಹೊಂದುವ ಆವೃತ್ತಿ ಇಲ್ಲ | ಆಧುನಿಕ. ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಇಳಿಯಬೇಡಿ. | `NoMutualVersionError` | ಇದ್ದರೆ ದೋಷ ಎಸೆಯುತ್ತದೆ `supported` ಆಧುನಿಕ ಆವೃತ್ತಿಗಳನ್ನು ಮಾತ್ರ ಪಟ್ಟಿ ಮಾಡುತ್ತದೆ; ಇಲ್ಲದಿದ್ದರೆ ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಇಳಿಯುತ್ತದೆ | `test_no_mutual_version_never_falls_back` |
| `-32020` ಅಥವಾ `-32021` | ಗುರುತಿಸಲಾದ ಆಧುನಿಕ ದೋಷಗಳು ಆಧುನಿಕ ಸರ್ವರ್ ಅನ್ನು ಗುರುತಿಸುತ್ತವೆ | `ModernPeerError` | ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಇಳಿಯುತ್ತದೆ | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, ಬೇರೆ ದೋಷ, ಅಥವಾ ಫಲಿತಾಂಶವು `DiscoverResult` | ಹಳೆಯದು. ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಇಳಿಯಿರಿ. | ಅನುಮತಿಯಿದ್ದರೆ ಮಾತ್ರ ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಇಳಿಯುತ್ತದೆ | ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಇಳಿಯುತ್ತದೆ | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) ಸಮಯ ಮಿತಿಯೊಳಗೆ ಉತ್ತರ ಇಲ್ಲ | ಹಳೆಯದು. ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಇಳಿಯಿರಿ. | ಅನುಮತಿಯಿದ್ದರೆ ಮಾತ್ರ ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಇಳಿಯುತ್ತದೆ; ಸಮಯ ಮಿತಿಯನ್ನು ಬದಲಾಯಿಸಬಹುದು | 10 ಸೆಕೆಂಡುಗಳ ನಂತರ ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಇಳಿಯುತ್ತದೆ | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| ಅನುಮತಿ ದೋಷ (`-32010`, ಈ ಪ್ರಯೋಗಾಲಯ ಬಳಸುವ ಅನುಷ್ಠಾನ-ನಿರ್ಧರಿತ ಕೋಡ್) | ಅಕ್ಷರಶಃ ನೋಡಿದರೆ, "ಬೇರೆ ಯಾವುದೇ ದೋಷ" ಎಂಬುದರಿಂದ ಹಳೆಯದು | `PermissionDeniedError`; ಎಂದಿಗೂ ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಇಳಿಯುವುದಿಲ್ಲ | ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಇಳಿಯುತ್ತದೆ | `test_permission_error_on_the_probe_never_falls_back` |

SDK ಅಂಕಣದ ಮಾಹಿತಿಯ ಮೂಲ `negotiate_auto` ಇದರಲ್ಲಿರುವ
`mcp/client/_probe.py` (L52-114). ಪರಸ್ಪರ ಹೊಂದುವ `-32022` (L72-77)
ದೋಷ ಬಂದಾಗ SDK ಮರುಪ್ರಯತ್ನಿಸಿ, ಕಳುಹಿಸುತ್ತದೆ `initialize` ಬೇರೆ ಪ್ರತಿಯೊಂದು JSON-RPC ದೋಷಕ್ಕೂ (L80-81). ಇದರ ಪರಿಶೀಲನೆಯ
ಸಮಯ ಮಿತಿ `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

ಅನುಮತಿ ಸಾಲು ಸ್ಪೆಕ್‌ನ ಅಕ್ಷರಶಃ ನಿಯಮದಿಂದ ಈ ಪ್ರಯೋಗಾಲಯ ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿ ಭಿನ್ನವಾಗಿರುವ ಒಂದೇ ಸ್ಥಳ. ಈ
ಆವೃತ್ತಿ ನಿರ್ವಹಣೆ ಪುಟವು
[ಪುಟ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
ಗುರುತಿಸಲಾದ ಆಧುನಿಕ ದೋಷವಲ್ಲದ ಯಾವುದೂ "ಹಳೆಯ
ಸರ್ವರ್ ಅನ್ನು ಗುರುತಿಸುತ್ತದೆ" ಎಂದು ಹೇಳುತ್ತದೆ. ಪ್ರಯೋಗಾಲಯವು ಅನುಮತಿ ದೋಷವನ್ನು ಎರಡೂ ದಿಕ್ಕಿನ ಸಾಕ್ಷಿಯಲ್ಲ ಎಂದು ಪರಿಗಣಿಸಿ
ನಿಲ್ಲಿಸುತ್ತದೆ. ಕ್ಲೈಂಟ್ ಯಾವಾಗಲೂ ಹೀಗೆ ಮಾಡಬಹುದು: ಆಧುನಿಕ ಆವೃತ್ತಿ ಮಾತ್ರ ಬೆಂಬಲಿಸುವ ಕ್ಲೈಂಟ್ ಇಲ್ಲಿ
ಹೇಗಾದರೂ ವಿಫಲವಾಗುತ್ತದೆ, ಮತ್ತು ಅನುಮತಿಯಿಲ್ಲದೆ ಕಳುಹಿಸಿದ `initialize` ಅನುಮತಿ ಸಮಸ್ಯೆಯನ್ನು
ಪರಿಹರಿಸುವುದಿಲ್ಲ.

### ಸ್ಟ್ರೀಮಬಲ್ HTTP ಫಲಿತಾಂಶಗಳು

HTTP ನಲ್ಲಿ, ಎರಡೂ ಯುಗಗಳನ್ನು ಬೆಂಬಲಿಸುವ ಕ್ಲೈಂಟ್ **ಪ್ರಯತ್ನಿಸಬಹುದು** ಮೊದಲು ಆಧುನಿಕ ವಿನಂತಿಯನ್ನು. ಈ ಸಂದರ್ಭದಲ್ಲಿ
`400 Bad Request`, ಅದು **ಪರಿಶೀಲಿಸಬೇಕು** ಪ್ರತಿಕ್ರಿಯೆಯ ವಿಷಯವನ್ನು: ಗುರುತಿಸಲಾದ ಆಧುನಿಕ ದೋಷ
ಮರುಪ್ರಯತ್ನಿಸಬೇಕು ಅಥವಾ ವಿನಂತಿಯನ್ನು ಸರಿಪಡಿಸಬೇಕು ಎಂದರ್ಥ; ಖಾಲಿ ಅಥವಾ ಗುರುತಿಸಲಾಗದ ವಿಷಯ ಎಂದರೆ
ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಇಳಿಯಬೇಕು
([ಸ್ಟ್ರೀಮಬಲ್ HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| ಪ್ರತಿಕ್ರಿಯೆ | ಈ ಪ್ರಯೋಗಾಲಯ | ಪರೀಕ್ಷೆ |
| --- | --- | --- |
| ಖಾಲಿ ವಿಷಯದೊಂದಿಗೆ 400 | ಹಳೆಯ ಸರ್ವರ್ ಆಗಿರಬಹುದಾದ ಅಭ್ಯರ್ಥಿ. ಅನುಮತಿಯಿದ್ದರೆ ಮಾತ್ರ ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಇಳಿಯುತ್ತದೆ. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 ಅಥವಾ 403 | `PermissionDeniedError`, ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಅನುಮತಿ ಇದ್ದರೂ ಸಹ | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx, ಅಥವಾ ಸಮಯ ಮೀರಿಕೆ | `PeerUnavailableError`. ಸೇವಾ ಸ್ಥಗಿತವು ಯುಗದ ಸಾಕ್ಷಿಯಲ್ಲ. | ನೀತಿ ಕೋಡ್‌ನಿಂದ ಒಳಗೊಂಡಿದೆ; ಸ್ಥಿರಗೊಳಿಸಿದ ಪೀರ್ ಇಲ್ಲ |

HTTP ನಿಯಮವು `400` ವಿಷಯಗಳ ಬಗ್ಗೆ. ಒಂದು `401` ಅಥವಾ `403` ಇದರಿಂದ ಬರುತ್ತದೆ
[ಅಧಿಕಾರೀಕರಣ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
ಆವೃತ್ತಿ ನಿರ್ವಹಣೆಯಿಂದಲ್ಲ; ಆದ್ದರಿಂದ ಪ್ರಯೋಗಾಲಯವು ಅದನ್ನು ಎಂದಿಗೂ ಯುಗದ ಸೂಚನೆ ಎಂದು ಪರಿಗಣಿಸುವುದಿಲ್ಲ. TypeScript SDK ಯ
ಪರಿಶೀಲನಾ ನೀತಿಯೂ ಇದೇ ನಿರ್ಧಾರ ಮಾಡುತ್ತದೆ. SDK 2.3.0 ನ `mode="auto"` ಹಾಗಲ್ಲ: HTTP ಮೂಲಕ,
ಸರಳ 401 ಒಂದು JSON-RPC ದೋಷವಾಗುತ್ತದೆ ಮತ್ತು ಕ್ಲೈಂಟ್ ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಇಳಿಯುತ್ತದೆ.
`test_sdk_auto_mode_downgrades_on_a_bare_401` ಆ ನಡವಳಿಕೆಯನ್ನು ದಾಖಲಿಸುತ್ತದೆ, ಹೀಗಾಗಿ
ಪ್ರಯೋಗಾಲಯ ಅದನ್ನು ಏಕೆ ಸುತ್ತುವರಿಯುತ್ತದೆ ಎಂಬುದನ್ನು ನೀವು ನೋಡಬಹುದು.

> [!IMPORTANT]
> ಟೋಕನ್ ಇಲ್ಲದ ಕಾರಣ ಉಂಟಾಗುವ ಆವೃತ್ತಿ ಇಳಿಸುವಿಕೆಯು ನಿಜವಾದ ಸಮಸ್ಯೆಯನ್ನು ಮರೆಮಾಡುತ್ತದೆ. ಕ್ಲೈಂಟ್
> 2025-11-25 ನಲ್ಲಿ ಸಂಪರ್ಕಗೊಂಡು, ನಂತರ ವಿಫಲವಾಗುತ್ತದೆ ಅಥವಾ ಕಡಿಮೆ ವೈಶಿಷ್ಟ್ಯಗಳೊಂದಿಗೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ; ಆದರೆ
> ಯಾರೂ ರುಜುವಾತುಗಳನ್ನು ಪರಿಶೀಲಿಸುವುದಿಲ್ಲ. ಯುಗವನ್ನು ಪರಿಗಣಿಸುವ ಮೊದಲು
> ಅನುಮತಿ ದೋಷಗಳನ್ನು ಎಬ್ಬಿಸಿ.

## ಮೌನವಾಗಿ ಆವೃತ್ತಿ ಇಳಿಸುವುದನ್ನು ವಿಫಲಗೊಳಿಸಿ

ಸ್ಪೆಕ್‌ನ ಹೊಂದಾಣಿಕೆ ಮ್ಯಾಟ್ರಿಕ್ಸ್ ಪ್ರಕಾರ, ಆಧುನಿಕ-ಆವೃತ್ತಿ-ಮಾತ್ರದ ಕ್ಲೈಂಟ್ ಹಳೆಯ ಸರ್ವರ್ ವಿರುದ್ಧ
ವಿಫಲವಾಗುತ್ತದೆ; ಕ್ಲೈಂಟ್ **ಮಾಡಬೇಕು** ಮೊದಲು ಪರಿಶೀಲಿಸಬೇಕು, ಇದರಿಂದ ಅದು
ನಿರ್ಣಾಯಕವಾಗಿ ವಿಫಲವಾಗಿ "ಬಳಕೆದಾರರಿಗೆ ಕ್ರಮ ಕೈಗೊಳ್ಳಬಹುದಾದ ದೋಷವನ್ನು ತೋರಿಸುತ್ತದೆ"
([ಆವೃತ್ತಿ ನಿರ್ವಹಣೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
ಎಂದು ಆಗುತ್ತದೆ. ಪ್ರಯೋಗಾಲಯ ಇದನ್ನು ಎರಡು ಬಾರಿ ಜಾರಿಗೊಳಿಸುತ್ತದೆ:

1. **ಸಂಪರ್ಕಿಸುವಾಗ.** `negotiate(allow_legacy=False)` ದೋಷ ಎಸೆಯುತ್ತದೆ
   `DowngradeRefusedError` ಪರಿಶೀಲನೆಯು ಹಳೆಯದು ಎಂದು ಸೂಚಿಸಿದಾಗ.
2. **ಟ್ರೇಸ್‌ನಿಂದ.** `require_modern(records)` ದೋಷ ಎಸೆಯುತ್ತದೆ `SilentDowngradeError`
   ವೈರ್‌ನಲ್ಲಿ ಯಶಸ್ವಿಯಾದುದನ್ನು ತೋರಿಸದಿದ್ದರೆ `server/discover` ಮತ್ತು ನಂತರದ ಪ್ರತಿಯೊಂದು
   ವಿನಂತಿಯೂ `2026-07-28` ಇದನ್ನು ಹೊಂದಿರದಿದ್ದರೆ `_meta`. ಇದನ್ನು CI ಗಾರ್ಡ್ ಆಗಿ ಬಳಸಿ.

`test_client_requiring_modern_fails_loudly_on_old_peer` ಎರಡೂ ಪ್ರಕರಣಗಳನ್ನು ಒಳಗೊಂಡಿದೆ.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` ತೋರಿಸುತ್ತದೆ
ಎರಡನೇ ಗಾರ್ಡ್ ಏಕೆ ಮುಖ್ಯ ಎಂಬುದನ್ನು: `Client(mode="2026-07-28")` ಪರಿಶೀಲನೆ ಕಳುಹಿಸುವುದಿಲ್ಲ, ಆದ್ದರಿಂದ
ಹಳೆಯ ಪೀರ್ ಇದನ್ನು ನಡೆಸುತ್ತದೆ `tools/call` SDK ಉತ್ತರವನ್ನು ತಿರಸ್ಕರಿಸುವ ಮೊದಲು. ಟ್ರೇಸ್
ಆ ಕರೆ ನಡೆದಿರುವುದನ್ನು ತೋರಿಸುತ್ತದೆ, ಮತ್ತು `require_modern` ಅದನ್ನು ಗುರುತಿಸುತ್ತದೆ.

## ಬೆಂಬಲವಿಲ್ಲದ್ದು ಎಂದರೆ ವಿಫಲವಾದದ್ದು ಅಲ್ಲ

ಪೀರ್ ಸಾಮರ್ಥ್ಯವನ್ನು ಪ್ರಕಟಿಸದಿದ್ದಾಗ ಅಥವಾ ಉಪಕರಣವನ್ನು ಪಟ್ಟಿ ಮಾಡದಿದ್ದಾಗ, ಪ್ರಯೋಗಾಲಯ
ವರದಿಗಳು `unsupported` ಮತ್ತು ಏನನ್ನೂ ಕಳುಹಿಸುವುದಿಲ್ಲ. ಒಂದು `failed` ಫಲಿತಾಂಶ ಎಂದರೆ ವಿನಂತಿ
ಕಳುಹಿಸಲಾಗಿದೆ ಮತ್ತು ಏನೋ ತಪ್ಪಾಗಿದೆ: JSON-RPC ದೋಷ, `isError`, ಅಥವಾ ಫಲಿತಾಂಶವು
ಟೂಲ್‌ನ `outputSchema`ಅನ್ನು ಉಲ್ಲಂಘಿಸುತ್ತದೆ. ಈ ಎರಡಕ್ಕೂ ಬೇರೆ ಬೇರೆ ಪರಿಹಾರಗಳು ಬೇಕು. ಬೆಂಬಲವಿಲ್ಲ ಎಂದರೆ ಬೇರೆ ಮಾರ್ಗವನ್ನು ಆರಿಸಬೇಕು.
ವಿಫಲವಾದರೆ, ಕಾರಣವನ್ನು ತನಿಖೆ ಮಾಡಬೇಕು.

ದಿ [ಟೂಲ್‌ಗಳ ವಿವರಣೆ](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
ಸರ್ವರ್‌ಗಳು **ಕಡ್ಡಾಯವಾಗಿ** ಔಟ್‌ಪುಟ್ ಸ್ಕೀಮಾಗೆ ಹೊಂದುವ ರಚನಾತ್ಮಕ ಫಲಿತಾಂಶಗಳನ್ನು ಹಿಂತಿರುಗಿಸಬೇಕು ಎಂದು ಹೇಳುತ್ತದೆ
ಮತ್ತು ಕ್ಲೈಂಟ್‌ಗಳು **ಮಾಡಬೇಕು** ಅವುಗಳನ್ನು ಪರಿಶೀಲಿಸಬೇಕು. SDK 2.3.0 ನಲ್ಲಿ ಪರಿಶೀಲನೆ
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) ನಲ್ಲಿ ನಡೆಯುತ್ತದೆ ಮತ್ತು "ಟೂಲ್‌ನಿಂದ ಹಿಂತಿರುಗಿಸಲಾದ ರಚನಾತ್ಮಕ ವಿಷಯ ಅಮಾನ್ಯವಾಗಿದೆ" ಎಂಬ ದೋಷವನ್ನು ಎಸೆಯುತ್ತದೆ (L1154). ದಿ
ಲ್ಯಾಬ್ ಅದನ್ನು ಹೀಗೆ ವರದಿ ಮಾಡುತ್ತದೆ `failed`, ಎರಡೂ ಯುಗಗಳಲ್ಲಿಯೂ.

| ಪ್ರಕರಣ | ಫಲಿತಾಂಶ | ಪರೀಕ್ಷೆ |
| --- | --- | --- |
| `structuredContent` ಹೊಂದಿಕೆಯಾಗುತ್ತದೆ `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` ಉಲ್ಲಂಘಿಸುತ್ತದೆ `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| resources ಸಾಮರ್ಥ್ಯವಿಲ್ಲದ ಲೆಗಸಿ ಪೀರ್ | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## ಭಾಷಾ ವ್ಯತ್ಯಾಸಗಳು

ಪ್ರತಿ SDKಯಲ್ಲಿಯೂ ಎಲ್ಲೋ 2025-11-25 ಡೀಫಾಲ್ಟ್ ಆಗಿ ಉಳಿದಿದೆ, ಆದ್ದರಿಂದ ಅಪ್‌ಗ್ರೇಡ್ ಮಾಡಿದ ಮಾತ್ರಕ್ಕೆ
ನೀವು ಹಳೆಯ ಆವೃತ್ತಿಯಲ್ಲೇ ಉಳಿಯಬಹುದು. ಏನನ್ನು ಬದಲಾಯಿಸಬೇಕೆಂದು ಈ ಕೋಷ್ಟಕ ತೋರಿಸುತ್ತದೆ. ಪ್ರತಿ ಕಾರ್ಡ್‌ನಲ್ಲಿ
ವಿವರಗಳು ಮತ್ತು ಮೂಲ ಸಾಲುಗಳಿವೆ.

| ಭಾಷೆ | ಹಿಂದೆ (2025-11-25 ಶೈಲಿ) | ನಂತರ (2026-07-28) | ಡೌನ್‌ಗ್ರೇಡ್ ಬಲೆ | ಮೂಲ | ಕಾರ್ಡ್ |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` ಜೊತೆಗೆ `mode="auto"` ಅಥವಾ `mode="2026-07-28"` | HTTP ಮೂಲಕ, `mode="auto"` ಸರಳ 401 ಬಂದಾಗ ಡೌನ್‌ಗ್ರೇಡ್ ಆಗುತ್ತದೆ; pin ಮಾಡಿದರೆ ಯಾವುದೇ probe ಕಳುಹಿಸುವುದಿಲ್ಲ | [v2ಗೆ ವಲಸೆ](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Client, server, ಮತ್ತು core 2.4.0 ಜೊತೆಗೆ `@modelcontextprotocol/node` 2.1.2; `serveStdio()` ಅಥವಾ `createMcpHandler()` ಜೊತೆಗೆ `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | ಡೀಫಾಲ್ಟ್ `connect()` ಇನ್ನೂ 2025 ಹ್ಯಾಂಡ್‌ಶೇಕ್ ಆಗಿದೆ | [2026-07-28 ಬೆಂಬಲ](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | Stateful HTTP; `ProtocolVersion` ಹಿಂದಿನ ಆವೃತ್ತಿಯಲ್ಲೇ ಉಳಿದಿದೆ | `ProtocolVersion = "2026-07-28"` ಸರ್ವರ್ ಮತ್ತು ಕ್ಲೈಂಟ್ ಆಯ್ಕೆಗಳಲ್ಲಿ; `WithHttpTransport(o => o.Stateless = true)` | pin ಮಾಡದ ಕ್ಲೈಂಟ್ 5-ಸೆಕೆಂಡಿನ ನಂತರ ಹಿಂದಿನ ಆವೃತ್ತಿಗೆ ಮರಳುತ್ತದೆ `DiscoverProbeTimeout`, ಇದನ್ನು ತಣ್ಣನೆಯ ಆರಂಭ ತಪ್ಪಿಸಿಕೊಳ್ಳಬಹುದು | [v2.0.0 ಬಿಡುಗಡೆ](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` ಮತ್ತು `.client`, ಲೆಗಸಿ stateless ಸರ್ವರ್ ಸೇರಿ | `io.modelcontextprotocol.modern.server.McpServer` ಮತ್ತು `.modern.client.McpClient`; Spring AI `protocol=MODERN` | ಲೆಗಸಿ stateless ಎಂದರೆ 2026-07-28 ಅಲ್ಲ; ಸೆಟ್ಟಿಂಗ್ ಇಲ್ಲದಿದ್ದರೆ Spring AI ಲೆಗಸಿಯಲ್ಲೇ ಉಳಿಯುತ್ತದೆ | [v2.2.0 ಬಿಡುಗಡೆ](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` ಜೊತೆಗೆ `ClientLifecycleMode::Discover` ಅಥವಾ `Auto`; `with_legacy_session_mode(false)` | `serve()` ಇನ್ನೂ ಚಾಲನೆಯಲ್ಲಿದೆ `initialize` | [rmcp-v3.0.0 ಬಿಡುಗಡೆ](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go ಮತ್ತು Ruby ಈ ಕೋರ್ಸ್‌ನ ಟ್ರ್ಯಾಕ್‌ಗಳಲ್ಲ. ಇವುಗಳ
[Go ಮತ್ತು Ruby ಉಲ್ಲೇಖ ಟಿಪ್ಪಣಿಗಳು](cards/reference-go-ruby.md) Go 1.9.0ರ
`StreamableHTTPOptions.Stateless` ಮತ್ತು Ruby 1.13.0ರ subscription bus ಅನ್ನು ಒಳಗೊಂಡಿವೆ.

> [!NOTE]
> ವ್ಯತ್ಯಾಸಗಳ ಸಾಲುಗಳು ಪ್ರತಿ SDKಯ ಟ್ಯಾಗ್ ಮಾಡಲಾದ ಬಿಡುಗಡೆ ಟಿಪ್ಪಣಿಗಳು ಮತ್ತು ಮೂಲದಿಂದ ಬಂದಿವೆ. ಕೆಳಗಿನ
> ಸಾಮಾನ್ಯ transcript ಅನ್ನು 2026-12-04ರಂದು ಪ್ರತಿಯೊಂದು ಭಾಷೆಯಲ್ಲೂ ಚಾಲನೆ ಮಾಡಲಾಗಿದೆ. ಪ್ರತಿ ಕಾರ್ಡ್‌ನಲ್ಲಿ ಅದರ ಲೇಖಕರು ಇತರ ಯಾವ ತುಣುಕುಗಳನ್ನು ಚಾಲನೆ ಮಾಡಿದ್ದಾರೆಂದು
> ಹೇಳಲಾಗಿದೆ.

### ಒಂದೇ transcript ಬಳಸಿ ಪ್ರತಿಯೊಂದು ಭಾಷೆಯನ್ನು ಪರಿಶೀಲಿಸಿ

ಪ್ರತಿಯೊಂದು ಭಾಷೆಯ stateless core ಸರ್ವರ್ ಒಂದೇ ಒಂಬತ್ತು-ಹಂತದ
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) ಜೊತೆಗೆ
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)ಅನ್ನು ಮರುಚಾಲನೆ ಮಾಡುತ್ತದೆ. ಪ್ರತಿಯೊಂದನ್ನೂ ಹೀಗೆ ಚಾಲನೆ ಮಾಡಿ
`03-GettingStarted/17-stateless-core/solution/<language>`:

| ಭಾಷೆ | ಫೋಲ್ಡರ್ | ಬಿಲ್ಡ್ | Transcript ಪರೀಕ್ಷೆ | ಇಲ್ಲೇ ಚಾಲನೆ ಮಾಡಿ |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | ಹೌದು: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` ನಂತರ `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | ಹೌದು, stdio ತಾತ್ಕಾಲಿಕ ಪರಿಹಾರದೊಂದಿಗೆ (ಕೆಳಗೆ ನೋಡಿ) |
| C# | `dotnet` | `dotnet restore` ನಂತರ `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | ಹೌದು: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | ಹೌದು: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | ಹೌದು: `Ran 1 test`, `OK` |

ಆಜ್ಞೆಗಳಲ್ಲಿ Windows ಮಾರ್ಗಗಳನ್ನು ಬಳಸಲಾಗಿದೆ. macOS ಅಥವಾ Linuxನಲ್ಲಿ, ಫಾರ್ವರ್ಡ್ ಸ್ಲ್ಯಾಶ್‌ಗಳನ್ನು ಬಳಸಿ.
ಎಲ್ಲ ಐದು ಭಾಷೆಗಳಿಗೂ ಮಾದರಿ CI ಒಂದೇ transcript ಅನ್ನು ಚಾಲನೆ ಮಾಡುತ್ತದೆ.

transcript ಒಂದು SDK ವ್ಯತ್ಯಾಸವನ್ನು ಕಂಡುಹಿಡಿದಿದೆ. TypeScript SDK 2.4.0ಯ `serveStdio`
ಮೊದಲ ಆಧುನಿಕ ವಿನಂತಿಯ ನಂತರ ಪ್ರೋಟೋಕಾಲ್ ಆವೃತ್ತಿಯನ್ನು ಪರಿಶೀಲಿಸುವುದನ್ನು ನಿಲ್ಲಿಸುತ್ತದೆ, ಆದ್ದರಿಂದ
ಬೆಂಬಲವಿಲ್ಲದ ಆವೃತ್ತಿಯು ಹಿಂತಿರುಗಿಸುವ ಬದಲು ಸರ್ವರ್‌ಗೆ ತಲುಪಿತು `-32022`. ದಿ
TypeScript ಪರಿಹಾರವು ಪ್ರತಿ ವಿನಂತಿಗೆ ಲೇಬಲ್ ಮಾಡಿದ ಪರಿಶೀಲನೆಯನ್ನು ಸೇರಿಸುತ್ತದೆ. ಈ
[TypeScript ಕಾರ್ಡ್](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
ಅದನ್ನು ವಿವರಿಸುತ್ತದೆ.

ದಿ [ಸಾಮರ್ಥ್ಯಗಳ ಮ್ಯಾಟ್ರಿಕ್ಸ್](capability-matrix.md) ಪ್ರತಿ ವೈಶಿಷ್ಟ್ಯ ಮತ್ತು
ಭಾಷೆಗೆ, ಅದನ್ನು ಸಾಬೀತುಪಡಿಸುವ ಪರೀಕ್ಷೆ, ಬೆಂಬಲವಿಲ್ಲ ಎಂದು ನಿರೀಕ್ಷಿಸಲಾದ ಪ್ರಕರಣಗಳು, ಮತ್ತು ಒಂದು ಕೋಶ UNVERIFIED ಆಗಿರುವ ಕಾರಣವನ್ನು
ಪಟ್ಟಿಮಾಡುತ್ತದೆ.

ಐಚ್ಛಿಕ [ದಿನಾಂಕಿತ ದೂರಸ್ಥ ವೀಕ್ಷಣೆ](remote-observations/README.md) ತೋರಿಸುವುದೇನೆಂದರೆ
ಈ ವ್ಯತ್ಯಾಸ ಏಕೆ ಮುಖ್ಯವೆಂಬುದನ್ನು: ಡಿಸೆಂಬರ್ 5ರಂದು, Microsoft Learn ಆಧುನಿಕ
ಅನ್ವೇಷಣೆಯನ್ನು ನಿರಾಕರಿಸಿತು; ಪ್ರತ್ಯೇಕವಾಗಿ ಆಯ್ಕೆ ಮಾಡಿದ ಲೆಗಸಿ ಸಂಪರ್ಕವು 2025-06-18 ಅನ್ನು ಒಪ್ಪಿಕೊಂಡಿತು.
ಈ ದಾಖಲಿಕೆಗಳು ಕೋರ್ಸ್‌ನ ಜುಲೈ ಗುರಿಯನ್ನು ಬದಲಾಯಿಸುವುದಿಲ್ಲ. ಸಾಮಾನ್ಯ ಲ್ಯಾಬ್ ಆಫ್‌ಲೈನ್‌ನಲ್ಲೇ ಇರುತ್ತದೆ.

## ಶ್ರೇಣಿಗಳು ಮತ್ತು ಟೂಲ್‌ಗಳು ಬೇರೆ ಬೇರೆ ಪ್ರಶ್ನೆಗಳಿಗೆ ಉತ್ತರಿಸುತ್ತವೆ

- **SDK ಶ್ರೇಣಿಗಳು.** ಅಲ್ಲಿರುವ [SDK ಪಟ್ಟಿ](https://modelcontextprotocol.io/docs/sdk),
  Rust ಮತ್ತು Ruby Tier 1, Java Tier 2. ಶ್ರೇಣಿ ಎಂದರೆ ವಿಸ್ತರಣೆಗಳಿಗೆ ಬೆಂಬಲವಿದೆ ಎಂಬ ಭರವಸೆ ಅಲ್ಲ:
  SDK ಶ್ರೇಣಿಗಳ ಪುಟ [Tasks‌ನಂತಹ ವಿಸ್ತರಣೆಗಳು "ಯಾವುದೇ ಶ್ರೇಣಿಗೂ ಕಡ್ಡಾಯವಲ್ಲ" ಎಂದು](https://modelcontextprotocol.io/community/sdk-tiers)
  ಹೇಳುತ್ತದೆ.
- **ಮೂರು ಪರಿಶೀಲನೆಗಳು, ಮೂರು ಪ್ರಶ್ನೆಗಳು.** ಪ್ಯಾಕೇಜ್ ಮರುಸ್ಥಾಪನೆಯು "pin ಮಾಡಿದ
  ಆವೃತ್ತಿಗಳು ಪರಿಹಾರಗೊಳ್ಳುತ್ತವೆಯೇ?" ಎಂಬುದಕ್ಕೆ ಉತ್ತರಿಸುತ್ತದೆ. ಒಂದು [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  ಯಶಸ್ಸು "ಈ ಸರ್ವರ್ ಈ ಒಂದು ಕ್ಲೈಂಟ್‌ಗೆ ಉತ್ತರಿಸಿತೇ?" ಎಂಬುದಕ್ಕೆ ಉತ್ತರಿಸುತ್ತದೆ. ಉತ್ತೀರ್ಣವಾದ
  [ಅಪ್ಸ್ಟ್ರೀಮ್ ಅನುಸರಣೆ](https://github.com/modelcontextprotocol/conformance)
  ಸನ್ನಿವೇಶವು "ಸರ್ವರ್ ಆ ಸನ್ನಿವೇಶ ನಿರೀಕ್ಷಿಸಿದಂತೆ ವರ್ತಿಸುತ್ತದೆಯೇ?" ಎಂಬುದಕ್ಕೆ ಉತ್ತರಿಸುತ್ತದೆ.
  Conformance v0.1.16 ಅನ್ನು 2026-03-27ರಂದು ಪ್ರಕಟಿಸಲಾಯಿತು; ಅದು 2026-07-28
  ಆವೃತ್ತಿಗೂ ಮುಂಚಿನದು. ಆದ್ದರಿಂದ ನೀವು ಗುರಿಯಾಗಿಸಿರುವ ಆವೃತ್ತಿಯನ್ನು ಸನ್ನಿವೇಶ ಒಳಗೊಂಡಿದೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ. ಈ ಮೂರರಲ್ಲಿ ಯಾವುದೂ
  ನಿರ್ದಿಷ್ಟ ಸಂಪರ್ಕವು ಯಾವ ಆವೃತ್ತಿಯನ್ನು ಬಳಸಿತು ಎಂದು ಹೇಳುವುದಿಲ್ಲ. ಅದನ್ನು ಟ್ರೇಸ್
  ತೋರಿಸುತ್ತದೆ.

## ಲ್ಯಾಬ್ ಚಾಲನೆ ಮಾಡಿ

ಇಂದ [`solution/python`](solution/python/README.md), pin ಮಾಡಿದ SDK ಅನ್ನು ಸ್ಥಾಪಿಸಿ
ಮತ್ತು ಮೊದಲು ಆಧುನಿಕ ಪೀರ್ ಅನ್ನು, ನಂತರ ಲೆಗಸಿ ಪೀರ್ ಅನ್ನು ಪ್ರಯತ್ನಿಸಿ:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

ನಿರೀಕ್ಷಿತ ಔಟ್‌ಪುಟ್:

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

ಎರಡನೇ ಆಜ್ಞೆಯು ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿ ಕೋಡ್ 1ರೊಂದಿಗೆ ನಿರ್ಗಮಿಸುತ್ತದೆ. ಈ
[Python ಪರಿಹಾರ](solution/python/README.md) ಇತರ ಪೀರ್‌ಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡುತ್ತದೆ: ಮೌನವಾಗಿರುವ ಒಂದು, ಕಸದ ಡೇಟಾ ನೀಡುವ ಒಂದು, ಮತ್ತು ಅನುಮತಿ ದೋಷದೊಂದಿಗೆ ನಿರಾಕರಿಸುವ ಒಂದು.
ಒಂದು, ಮತ್ತು ಅನುಮತಿ ದೋಷದೊಂದಿಗೆ ನಿರಾಕರಿಸುವ ಒಂದು.

## ಪರಿಶೀಲಿಸಿ

ಇಂದ `solution/python`, ಚಾಲನೆ ಮಾಡಿ:

```powershell
python -W error -m unittest -v test_migration
```

ನಿರೀಕ್ಷಿಸಿ `Ran 25 tests` ಮತ್ತು `OK`. ಈ ಸೂಟ್‌ಗೆ ನೆಟ್‌ವರ್ಕ್ ಅಗತ್ಯವಿಲ್ಲ; ಪರೀಕ್ಷೆಗಳು
ಮೌನ ಪೀರ್‌ಗಾಗಿ ಕಾಯುವಾಗ ನಿದ್ರಿಸುವ ಬದಲು 0.5-ಸೆಕೆಂಡಿನ ಸಮಯ ಮಿತಿಯನ್ನು ಬಳಸುತ್ತವೆ. ಇದು
ಇದನ್ನೂ ಪರಿಶೀಲಿಸುತ್ತದೆ:

- ಬದ್ಧಗೊಳಿಸಿದ before, after, ಮತ್ತು fallback ಟ್ರೇಸ್‌ಗಳು 2025-11-25,
  2026-07-28, ಮತ್ತು ಉದ್ದೇಶಪೂರ್ವಕ fallback ಅನ್ನು ಸಾಬೀತುಪಡಿಸುತ್ತವೆ; ಹೊಸದಾಗಿ ಸೆರೆಹಿಡಿದದ್ದೂ ಅವುಗಳಿಗೆ ಹೊಂದುತ್ತದೆ
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 ಒಂದು `x-mcp-header` annotation ಅನ್ನು `float` ಪ್ಯಾರಾಮೀಟರ್‌ನಲ್ಲಿ
  ನೀವು ಟೂಲ್ ಅನ್ನು ನೋಂದಾಯಿಸುವಾಗ ತಿರಸ್ಕರಿಸುತ್ತದೆ (`test_x_mcp_header_is_validated_at_registration`).
  ದಿ [ಟೂಲ್‌ಗಳ ವಿವರಣೆ](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  annotation ಅನ್ನು integer, string, ಮತ್ತು boolean ಪ್ಯಾರಾಮೀಟರ್‌ಗಳಲ್ಲಿ ಮಾತ್ರ ಅನುಮತಿಸುತ್ತದೆ.

ದಿ [Python ಪರಿಹಾರದ README](solution/python/README.md#verify) ಎಲ್ಲ 25
ಪರೀಕ್ಷೆಗಳು ಏನನ್ನು ಸಾಬೀತುಪಡಿಸುತ್ತವೆ ಎಂದು ವಿವರಿಸುತ್ತದೆ.

## ಮೂಲದ ಮಾಹಿತಿ

- ವಿವರಣೆ 2026-07-28:
  [stdio ಹಿಮ್ಮುಖ ಹೊಂದಾಣಿಕೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [Streamable HTTP ಹಿಮ್ಮುಖ ಹೊಂದಾಣಿಕೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [ಆವೃತ್ತಿಕರಣ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [ಜೀವನಚಕ್ರ](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [ಟೂಲ್‌ಗಳು](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  ಮತ್ತು [ಬದಲಾವಣೆಗಳ ಪಟ್ಟಿ](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, ಮತ್ತು
  `src/mcp/server/mcpserver/tools/base.py`.
  [v2.3.0 ಬಿಡುಗಡೆ ಟಿಪ್ಪಣಿಗಳು](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  ನೋಂದಣಿ ಸಮಯದ `x-mcp-header` ಪರಿಶೀಲನೆಯನ್ನು ವಿವರಿಸುತ್ತವೆ (#3620).
- TypeScript, C#, Java, Rust, Go, ಮತ್ತು Ruby ಮೂಲಗಳನ್ನು ಪ್ರತಿಯೊಂದು
  [ಕಾರ್ಡ್‌ನಲ್ಲಿ ಪಟ್ಟಿ ಮಾಡಲಾಗಿದೆ](#language-deltas).
- ಇದರಲ್ಲಿನ ಸ್ಥಿರಗೊಳಿಸಿದ ಪೀರ್‌ಗಳು `solution/python` ತಮ್ಮ wire bytes ಗಾಗಿ ಪ್ರಮಾಣಿತ ಲೈಬ್ರರಿಯನ್ನು ಮಾತ್ರ ಬಳಸುತ್ತವೆ; ಆದ್ದರಿಂದ SDK ಅಪ್‌ಗ್ರೇಡ್ ಅವು ಕಳುಹಿಸುವುದನ್ನು ಬದಲಾಯಿಸಲಾರದು.
  ಅವು ಕಳುಹಿಸುವುದನ್ನು ಬದಲಾಯಿಸಲಾರದು.

ಗೆ ಹಿಂತಿರುಗಿ [ಮಾಡ್ಯೂಲ್ ಕಲಿಕಾ ಮಾರ್ಗ](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->