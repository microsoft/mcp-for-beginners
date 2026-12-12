# ನವೆಂಬರ್‌ನ ಪೀರ್‌ಗೆ ವಲಸೆ ಮಾಡಿ, ಯಾವ ಪ್ರೋಟೋಕಾಲ್ ಚಾಲಿತವಾಯಿತು ಎಂಬುದನ್ನು ಸಾಬೀತುಪಡಿಸಿ

> ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸುವುದು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

SDK ಅನ್ನು ಅಪ್‌ಗ್ರೇಡ್ ಮಾಡುವುದರಿಂದ ನಿಮ್ಮ ಸಂಪರ್ಕವು ಯಾವ ಪ್ರೋಟೋಕಾಲ್ ಬಳಸುತ್ತದೆ ಎಂಬುದು ತಿಳಿಯುವುದಿಲ್ಲ. ಒಂದು
2026-07-28 ಗಾಗಿ ನಿರ್ಮಿಸಿದ ಕ್ಲೈಂಟ್ ಹಳೆಯ
ಸರ್ವರ್‌ನೊಂದಿಗೆ 2025-11-25 ಬಳಸಿ ಸಂವಹನ ನಡೆಸಬಹುದು; ಆದರೂ ಯಾವುದೇ ದೋಷ ಸಂಭವಿಸುವುದಿಲ್ಲ. ಈ ಲ್ಯಾಬ್‌ನಲ್ಲಿ, ನೀವು ಹಳೆಯ ಮತ್ತು ಹೊಸ ಪೀರ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿ, ಅನುಮತಿಸಿದಾಗ ಮಾತ್ರ
ನವೆಂಬರ್ ಪರಿಷ್ಕರಣೆಗೆ ಹಿಂತಿರುಗಿ, ಯಾವ ಪರಿಷ್ಕರಣೆ ಚಾಲಿತವಾಯಿತು ಎಂಬುದನ್ನು ಸಾಬೀತುಪಡಿಸುವ
ವೈರ್ ಟ್ರೇಸ್ ದಾಖಲಿಸುತ್ತೀರಿ.

ಇದನ್ನು, “ನಿಮಗೆ ಹೊಸ
ಉಪಭಾಷೆ ಮಾತನಾಡಲು ಬರುತ್ತದೆಯೇ?” ಎಂದು ಕೇಳುವ ಮೂಲಕ ಆರಂಭಿಸುವ ಫೋನ್ ಕರೆ ಎಂದು ಭಾವಿಸಿ. ಅವರು ಅದರಲ್ಲಿ ಉತ್ತರಿಸಿದರೆ, ಮುಂದುವರಿಯಿರಿ. “ಹೌದು, ಆದರೆ ಈ
ಆವೃತ್ತಿಗಳಲ್ಲಿ ಮಾತ್ರ” ಎಂದರೆ, ಅವುಗಳಲ್ಲಿ ಒಂದನ್ನು ಆಯ್ಕೆಮಾಡಿ ಹೊಸ ಉಪಭಾಷೆಯನ್ನೇ ಬಳಸಿ. ಅವರಿಗೆ
ಗೊಂದಲವಾದರೆ ಅಥವಾ ಉತ್ತರಿಸದಿದ್ದರೆ, ಅನುಮತಿ ಇದ್ದರೆ ಮಾತ್ರ ಹಳೆಯ ಉಪಭಾಷೆಗೆ
ಬದಲಾಯಿಸಿ. “ಈ ಸಂಖ್ಯೆಗೆ ಕರೆ ಮಾಡಲು ನಿಮಗೆ ಅನುಮತಿಯಿಲ್ಲ” ಎಂದರೆ, ನೀವು
ಉಪಭಾಷೆಯನ್ನು ಬದಲಾಯಿಸುವುದಿಲ್ಲ. ಹೋಗಿ ಅನುಮತಿ ಪಡೆದುಕೊಳ್ಳಿ.

## ಕಲಿಕೆಯ ಉದ್ದೇಶಗಳು

- ವೈರ್‌ನಲ್ಲಿ 2025-11-25 ಸಂಪರ್ಕವನ್ನು 2026-07-28 ಸಂಪರ್ಕದೊಂದಿಗೆ ಹೋಲಿಸಿ.
- ಇದರಿಂದ ಪರಿಶೀಲಿಸಿ `server/discover` ಮತ್ತು ನಿರ್ದಿಷ್ಟತೆಯಲ್ಲಿ ವ್ಯಾಖ್ಯಾನಿಸಲಾದ ಪ್ರತಿಯೊಂದು ಫಲಿತಾಂಶವನ್ನೂ ನಿರ್ವಹಿಸಿ.
- ಡೌನ್‌ಗ್ರೇಡ್ ಮಾಡುವ ಬದಲು, 2026-07-28 ಅಗತ್ಯವಿರುವ ಕ್ಲೈಂಟ್ ಸ್ಪಷ್ಟವಾಗಿ ವಿಫಲವಾಗುವಂತೆ ಮಾಡಿ.
- ಅನುಮತಿ ದೋಷಗಳನ್ನು ನಿಮ್ಮ ಹಿಂತಿರುಗುವ ತರ್ಕದಿಂದ ಹೊರಗಿಡಿ.
- ಬೆಂಬಲವಿಲ್ಲದ ವೈಶಿಷ್ಟ್ಯವನ್ನು ವಿಫಲವಾದ ವೈಶಿಷ್ಟ್ಯಕ್ಕಿಂತ ವಿಭಿನ್ನವಾಗಿ ವರದಿ ಮಾಡಿ.
- Python, TypeScript, C ಗಾಗಿ ವಲಸೆ ಬದಲಾವಣೆಗಳನ್ನು ಕಂಡುಹಿಡಿದು#, Java ಮತ್ತು Rust ಗಳಿಗಾಗಿ,
  ಪ್ರತಿಯೊಂದನ್ನೂ ಒಂದು ಸಾಮಾನ್ಯ ವೈರ್ ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್‌ನೊಂದಿಗೆ ಪರಿಶೀಲಿಸಿ.

## ಪೂರ್ವಾಪೇಕ್ಷೆಗಳು

ಮೊದಲು ಪೂರ್ಣಗೊಳಿಸಿ [ಸ್ಥಿತಿರಹಿತ ವಿನಂತಿಗಳು ಮತ್ತು ಸ್ಪಷ್ಟ ಹ್ಯಾಂಡಲ್‌ಗಳು](../17-stateless-core/README.md)
ಮೊದಲು. ಇದು ಪರಿಚಯಿಸುತ್ತದೆ `server/discover`, ಪ್ರತಿ ವಿನಂತಿಗೆ `_meta`, ಮತ್ತು ಹಂಚಿಕೊಂಡಿರುವ
ಈ ಲ್ಯಾಬ್ ಮರುಬಳಕೆ ಮಾಡುವ ವೈರ್ ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್.

| ಭಾಷೆ | ರನ್‌ಟೈಮ್ | ಪಿನ್ ಮಾಡಿದ SDK | ಸೂಚನೆಗಳು |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python ಪರಿಹಾರ](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [TypeScript ಪರಿಹಾರ](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [C# ಪರಿಹಾರ](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Rust ಪರಿಹಾರ](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Java ಪರಿಹಾರ](solution/java/README.md) |

ಈ ಲ್ಯಾಬ್ ಆಫ್‌ಲೈನ್‌ನಲ್ಲಿ ನಡೆಯುತ್ತದೆ. ಪ್ರತಿಯೊಂದು ಪೀರ್ ಸ್ಥಳೀಯ ಪ್ರಕ್ರಿಯೆಯಾಗಿದ್ದು, ಕ್ಲೌಡ್ ಸಂಪನ್ಮೂಲಗಳಾಗಲಿ
ಪ್ರಮಾಣೀಕರಣ ವಿವರಗಳಾಗಲಿ ಅಗತ್ಯವಿಲ್ಲ. ಮುಖ್ಯ ಟ್ರ್ಯಾಕ್ Python ಆಗಿದೆ; ಸ್ಥಿರಗೊಳಿಸಿದ Python ಪೀರ್‌ಗಳು
ಇದರಲ್ಲಿರುವ [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) ಎಲ್ಲಾ ಭಾಷೆಗಳಿಗೂ ಸೇವೆ ಒದಗಿಸುತ್ತವೆ. TypeScript,
C#, Rust ಮತ್ತು Java ಪರಿಹಾರಗಳು ತಮ್ಮದೇ SDK ಬಳಸಿ ಅದೇ ಪೀರ್‌ಗಳನ್ನು ನಿಯಂತ್ರಿಸಿ, ತಮ್ಮದೇ ಟ್ರೇಸ್ ದಾಖಲಿಸುತ್ತವೆ.
Java SDK 2.2.0 ನಲ್ಲಿ ಸ್ವಯಂಚಾಲಿತ ಹಿಂತಿರುಗುವಿಕೆ ಇಲ್ಲ; ಆದ್ದರಿಂದ Java
ಪರಿಹಾರವು ಡೌನ್‌ಗ್ರೇಡ್ ಅನ್ನು ಸ್ಪಷ್ಟ ಆಯ್ಕೆಯನ್ನಾಗಿ ಮಾಡುತ್ತದೆ. ಪ್ರತಿಯೊಂದು ಭಾಷೆಗೂ ಒಂದು
[ವಲಸೆ ಕಾರ್ಡ್](#language-deltas)ಸಿಗುತ್ತದೆ. Go ಕೇವಲ ಉಲ್ಲೇಖ ಟಿಪ್ಪಣಿ.

## ಪರಿಷ್ಕರಣೆಗಳ ನಡುವೆ ಏನು ಬದಲಾಗಿದೆ

ಇದರಲ್ಲಿರುವ [2026-07-28 ಬದಲಾವಣೆಗಳ ದಾಖಲೆ](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
ಇವುಗಳನ್ನು ತೆಗೆದುಹಾಕುತ್ತದೆ: `initialize` ಹ್ಯಾಂಡ್‌ಶೇಕ್ ಮತ್ತು ಸೆಷನ್‌ಗಳು (SEP-2575, SEP-2567). ಇವು
ವೈರ್‌ನಲ್ಲಿ ನೀವು ಕಾಣಬಹುದಾದ ಬದಲಾವಣೆಗಳ ಸಾಲುಗಳು:

| | 2025-11-25 (ಮೊದಲು) | 2026-07-28 (ನಂತರ) |
| --- | --- | --- |
| ಆರಂಭಿಸುವುದು | `initialize`, ನಂತರ `notifications/initialized` | ಐಚ್ಛಿಕ `server/discover` ಪರಿಶೀಲನೆ |
| ಆವೃತ್ತಿಯ ಸ್ಥಾನ | ಹ್ಯಾಂಡ್‌ಶೇಕ್‌ನಲ್ಲಿ, ಪ್ರತಿ ಸಂಪರ್ಕಕ್ಕೆ ಒಮ್ಮೆ | ಇದರಲ್ಲಿ `_meta` ಪ್ರತಿ ವಿನಂತಿಯಲ್ಲೂ |
| ಸರ್ವರ್ ಗುರುತು | `serverInfo` ನಲ್ಲಿ `initialize` ಫಲಿತಾಂಶ | `io.modelcontextprotocol/serverInfo` ಫಲಿತಾಂಶದಲ್ಲಿ `_meta` |
| ಸ್ಥಿತಿ | ಪ್ರತಿ ಸಂಪರ್ಕಕ್ಕೆ ಒಂದು ಸೆಷನ್ (`Mcp-Session-Id` HTTP ಮೇಲೆ) | ಯಾವುದೂ ಇಲ್ಲ; ಪ್ರತಿಯೊಂದು ವಿನಂತಿಯೂ ಸ್ವತಂತ್ರ ([ಜೀವನಚಕ್ರ](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| ಫಲಿತಾಂಶಗಳು | ಸರಳ ಫಲಿತಾಂಶ ಆಬ್ಜೆಕ್ಟ್‌ಗಳು | ಇವುಗಳನ್ನು ಹೊತ್ತುಕೊಂಡಿರುತ್ತವೆ `resultType`, ಉದಾಹರಣೆಗೆ `"complete"` (SEP-2322); ಪಟ್ಟಿ ಫಲಿತಾಂಶಗಳಲ್ಲಿಯೂ ಇವು ಇರುತ್ತವೆ `ttlMs` ಮತ್ತು `cacheScope` (SEP-2549) |
| ಆವೃತ್ತಿ ಹೊಂದಿಕೆಯಾಗದಿರುವುದು | ಸರ್ವರ್ ತನ್ನ ಉತ್ತರದಲ್ಲಿ ಆವೃತ್ತಿಯನ್ನು ಆಯ್ಕೆಮಾಡುತ್ತದೆ | `-32022` `UnsupportedProtocolVersionError` ಜೊತೆಗೆ `data.supported` ([ಆವೃತ್ತಿ ನಿರ್ವಹಣೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

Python ನಲ್ಲಿ ಸರ್ವರ್ ಬದಲಾವಣೆ ಚಿಕ್ಕದಾಗಿದೆ. `MCPServer` ಇದನ್ನು ಬದಲಿಸುತ್ತದೆ `FastMCP`, ಮತ್ತು
ಅದೇ ಪ್ರಕ್ರಿಯೆ ಇನ್ನೂ ಹಳೆಯ ಕ್ಲೈಂಟ್‌ನ ಹ್ಯಾಂಡ್‌ಶೇಕ್ ಸ್ವೀಕರಿಸುತ್ತದೆ. ಅದಕ್ಕಾಗಿಯೇ ಒಂದೇ ಸರ್ವರ್
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py), ಕೆಳಗಿನ ಮೊದಲು ಮತ್ತು ನಂತರದ ಟ್ರೇಸ್‌ಗಳನ್ನು ಸೃಷ್ಟಿಸಿತು:
ಮತ್ತು ನಂತರದ ಟ್ರೇಸ್‌ಗಳು:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

ಡೌನ್‌ಗ್ರೇಡ್‌ಗಳು ಅಡಗಿರುವುದು ಕ್ಲೈಂಟ್ ಬದಲಾವಣೆಯಲ್ಲೇ. ಕೈಯಿಂದ ನಿರ್ಮಿಸಿದ ಲೇಯರ್‌ಗಳು ಇನ್ನೂ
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

ಪೂರ್ಣ ಮೊದಲು ಮತ್ತು ನಂತರದ ವಿವರಗಳು, [Python ಕಾರ್ಡ್‌ನಲ್ಲಿ](cards/python.md) ಇವೆ; ಅದರಲ್ಲಿ
ಮೋಡ್‌ಗಳ ಕೋಷ್ಟಕ ಮತ್ತು ದಾಖಲಿಸಿದ ಟ್ರೇಸ್‌ಗಳಿವೆ.

## ವೈರ್ ಓದಿ: ಮೊದಲು, ನಂತರ ಮತ್ತು ಹಿಂತಿರುಗುವಿಕೆ

ಇದು ಲ್ಯಾಬ್‌ನ ಟಿಪ್ಪಣಿಗಳಿರುವ ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್. ಇದನ್ನು ಕಮಿಟ್ ಮಾಡಲಾದ ಮೂರು
ಟ್ರೇಸ್‌ಗಳಿಂದ [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces)ರಚಿಸಲಾಗಿದೆ. ಪ್ರತಿಯೊಂದು `→` ಅಥವಾ `←`
ಸಾಲು ಒಂದು JSON-RPC ಸಂದೇಶವಾಗಿದ್ದು, ಸಂಕ್ಷಿಪ್ತಗೊಳಿಸಲಾಗಿದೆ; `…` ಕ್ಷೇತ್ರಗಳನ್ನು ಕಡಿತಗೊಳಿಸಿದ ಸ್ಥಳಗಳನ್ನು ಸೂಚಿಸುತ್ತದೆ.
`→` ಕ್ಲೈಂಟ್‌ನಿಂದ ಸರ್ವರ್‌ಗೆ ಹೋಗುವ ಸಂದೇಶ; `←` ಸರ್ವರ್‌ನಿಂದ ಕ್ಲೈಂಟ್‌ಗೆ ಹೋಗುವ ಸಂದೇಶ.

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

ಟ್ರೇಸ್ ಫೈಲ್‌ಗಳಲ್ಲಿ `event` ಅಂತಹ ದಾಖಲೆಗಳೂ ಇವೆ: `probe` ಮತ್ತು `negotiated`.
ಅವು ಕ್ಲೈಂಟ್‌ನ ಟಿಪ್ಪಣಿಗಳು, ವೈರ್ ಸಂದೇಶಗಳಲ್ಲ. `prove_revision()` ಅವುಗಳನ್ನು ನಿರ್ಲಕ್ಷಿಸಿ
ಸಂದೇಶಗಳನ್ನು ಮಾತ್ರ ಆಧರಿಸಿ ಯುಗವನ್ನು ನಿರ್ಧರಿಸುತ್ತದೆ.

> [!TIP]
> ಈ ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್ ಓದಲು ಮಾತ್ರ. ಯಂತ್ರದಿಂದ ಪರಿಶೀಲಿಸಲ್ಪಡುವ ಆವೃತ್ತಿ
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) ಇದರಲ್ಲಿದೆ
> ಸ್ಥಿತಿರಹಿತ ಕೋರ್ ಪಾಠದಲ್ಲಿ. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> ಯಾವುದೇ ಭಾಷೆಯ ಸರ್ವರ್ ವಿರುದ್ಧ ಇದನ್ನು ಮರುಚಲಾಯಿಸುತ್ತದೆ; ಇದನ್ನು ಇಲ್ಲಿ ತೋರಿಸಲಾಗಿದೆ:
> [ಪ್ರತಿಯೊಂದು ಭಾಷೆಯನ್ನೂ ಒಂದೇ ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್‌ನೊಂದಿಗೆ ಪರಿಶೀಲಿಸಿ](#check-every-language-against-one-transcript).

## ಯಾವಾಗ ಹಿಂತಿರುಗಬೇಕು ಎಂದು ನಿರ್ಧರಿಸಿ

ಇದರಲ್ಲಿನ [stdio ಹಿಮ್ಮುಖ-ಹೊಂದಾಣಿಕೆ ನಿಯಮಗಳು](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
ಎರಡೂ ಯುಗಗಳನ್ನು ಬೆಂಬಲಿಸುವ ಕ್ಲೈಂಟ್ **ಮಾಡಬೇಕು** ಇದರಿಂದ ಪರಿಶೀಲಿಸಿ `server/discover`
ಬೇರೆ ಯಾವುದೇ ವಿನಂತಿಗೂ ಮೊದಲು. ಫಲಿತಾಂಶವು ಯುಗವನ್ನು ನಿರ್ಧರಿಸುತ್ತದೆ:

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

ಹಿಂತಿರುಗುವಿಕೆ **ಕೂಡಬಾರದು** ಒಂದೇ ನಿರ್ದಿಷ್ಟ ದೋಷ ಕೋಡ್‌ಗೆ ಆಧಾರಿತವಾಗಿರಲು; ಏಕೆಂದರೆ ಹಳೆಯ
ಸರ್ವರ್‌ಗಳು ತಿಳಿಯದ, ಪೂರ್ವ-`initialize` ವಿನಂತಿಗೆ “ಅನುಷ್ಠಾನ-ನಿರ್ಧರಿತ
ದೋಷಗಳನ್ನು (ಸಾಮಾನ್ಯವಾಗಿ `-32601` ಅಥವಾ `-32602`) ಯಾವ ಉತ್ತರವನ್ನೂ ನೀಡದೆ” ಪ್ರತಿಕ್ರಿಯಿಸುತ್ತವೆ
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### ಫಲಿತಾಂಶಗಳು

| ಪರಿಶೀಲನೆಯ ಫಲಿತಾಂಶ | ನಿರ್ದಿಷ್ಟತೆಯ ತೀರ್ಪು | ಈ ಲ್ಯಾಬ್‌ನ `negotiate()` | SDK 2.3.0 `mode="auto"` | ಪರೀಕ್ಷೆ |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | ಆಧುನಿಕ. ಇದರಿಂದ ಆವೃತ್ತಿಯನ್ನು ಆಯ್ಕೆಮಾಡಿ `supportedVersions`. | ಆಧುನಿಕ | ಆಧುನಿಕ | `test_discover_success_runs_modern` |
| (b) `-32022` ಪರಸ್ಪರ ಒಪ್ಪಿಗೆಯ ಆವೃತ್ತಿಯೊಂದಿಗೆ | ಆಧುನಿಕ. ಪಟ್ಟಿ ಮಾಡಲಾದ ಆವೃತ್ತಿಯನ್ನು ಬಳಸಿ; ಹಿಂತಿರುಗಬೇಡಿ. | ಆ ಆವೃತ್ತಿಯಲ್ಲಿ ಒಮ್ಮೆ ಮರುಪ್ರಯತ್ನಿಸುತ್ತದೆ | ಒಮ್ಮೆ ಮರುಪ್ರಯತ್ನಿಸುತ್ತದೆ | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, ಪರಸ್ಪರ ಒಪ್ಪಿಗೆಯ ಆವೃತ್ತಿ ಇಲ್ಲ | ಆಧುನಿಕ. ಹಿಂತಿರುಗಬೇಡಿ. | `NoMutualVersionError` | ಇದಾದರೆ ದೋಷ ಎಸೆಯುತ್ತದೆ `supported` ಆಧುನಿಕ ಆವೃತ್ತಿಗಳನ್ನು ಮಾತ್ರ ಪಟ್ಟಿ ಮಾಡುತ್ತದೆ; ಇಲ್ಲದಿದ್ದರೆ ಹಿಂತಿರುಗುತ್ತದೆ | `test_no_mutual_version_never_falls_back` |
| `-32020` ಅಥವಾ `-32021` | ಗುರುತಿಸಲಾದ ಆಧುನಿಕ ದೋಷಗಳು ಆಧುನಿಕ ಸರ್ವರ್ ಅನ್ನು ಗುರುತಿಸುತ್ತವೆ | `ModernPeerError` | ಹಿಂತಿರುಗುತ್ತದೆ | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, ಬೇರೆ ದೋಷ, ಅಥವಾ `DiscoverResult` | ಪರಿಣಾಮವಲ್ಲದ ಫಲಿತಾಂಶ | ಹಳೆಯದು. ಹಿಂತಿರುಗಿ. | ಅನುಮತಿ ಇದ್ದರೆ ಮಾತ್ರ ಹಿಂತಿರುಗುತ್ತದೆ | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) ಸಮಯ ಮಿತಿಯೊಳಗೆ ಉತ್ತರ ಇಲ್ಲ | ಹಳೆಯದು. ಹಿಂತಿರುಗಿ. | ಅನುಮತಿ ಇದ್ದರೆ ಮಾತ್ರ ಹಿಂತಿರುಗುತ್ತದೆ; ಸಮಯ ಮಿತಿಯನ್ನು ಹೊಂದಿಸಬಹುದು | 10 ಸೆಕೆಂಡುಗಳ ನಂತರ ಹಿಂತಿರುಗುತ್ತದೆ | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| ಅನುಮತಿ ದೋಷ (`-32010`, ಈ ಲ್ಯಾಬ್ ಬಳಸುವ ಅನುಷ್ಠಾನ-ನಿರ್ಧರಿತ ಕೋಡ್) | ಅಕ್ಷರಶಃ ನೋಡಿದರೆ, “ಬೇರೆ ಯಾವುದೇ ದೋಷ”; ಆದ್ದರಿಂದ ಹಳೆಯದು | `PermissionDeniedError`; ಎಂದಿಗೂ ಹಿಂತಿರುಗುವುದಿಲ್ಲ | ಹಿಂತಿರುಗುತ್ತದೆ | `test_permission_error_on_the_probe_never_falls_back` |

SDK ಅಂಕಣದ ಮಾಹಿತಿ ಬಂದಿದೆ `negotiate_auto` ಇದರಲ್ಲಿ
`mcp/client/_probe.py` (L52-114). ಪರಸ್ಪರ ಒಪ್ಪಿಗೆಯಿದ್ದರೆ SDK ಮರುಪ್ರಯತ್ನಿಸುತ್ತದೆ `-32022` (L72-77)
ಮತ್ತು ಕಳುಹಿಸುತ್ತದೆ `initialize` ಉಳಿದ ಪ್ರತಿಯೊಂದು JSON-RPC ದೋಷಕ್ಕೂ (L80-81). ಅದರ ಪರಿಶೀಲನೆಯ
ಸಮಯ ಮಿತಿ `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

ಅನುಮತಿ ಸಾಲು ನಿರ್ದಿಷ್ಟತೆಯ ಅಕ್ಷರಶಃ ನಿಯಮದಿಂದ ಲ್ಯಾಬ್ ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿ ಮಾಡುವ ಒಂದು ವ್ಯತ್ಯಾಸ. ಈ
ಲ್ಯಾಬ್‌ನಲ್ಲಿ
[ಆವೃತ್ತಿ ನಿರ್ವಹಣೆ ಪುಟ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
ಗುರುತಿಸಲಾದ ಆಧುನಿಕ ದೋಷವಲ್ಲದ ಯಾವುದೂ “ಹಳೆಯ
ಸರ್ವರ್ ಅನ್ನು ಗುರುತಿಸುತ್ತದೆ” ಎಂದು ಹೇಳುತ್ತದೆ. ಅನುಮತಿ ದೋಷವು ಎರಡೂ ದಿಕ್ಕಿನಲ್ಲಿಯೂ ಸಾಕ್ಷಿಯಲ್ಲ ಎಂದು ಲ್ಯಾಬ್ ಪರಿಗಣಿಸಿ
ನಿಲ್ಲಿಸುತ್ತದೆ. ಕ್ಲೈಂಟ್‌ಗೆ ಇದು ಯಾವಾಗಲೂ ಮುಕ್ತ ಆಯ್ಕೆ: ಇಲ್ಲಿ ಆಧುನಿಕ-ಮಾತ್ರ ಕ್ಲೈಂಟ್ ಹೇಗಿದ್ದರೂ
ವಿಫಲವಾಗುತ್ತದೆ; ಅನುಮತಿಯಿಲ್ಲದೆ ಕಳುಹಿಸಿದ `initialize` ದೋಷವು
ಅನುಮತಿ ಸಮಸ್ಯೆಯನ್ನು ಪರಿಹರಿಸುವುದಿಲ್ಲ.

### Streamable HTTP ಫಲಿತಾಂಶಗಳು

HTTP ನಲ್ಲಿ, ಎರಡೂ ಯುಗಗಳನ್ನು ಬೆಂಬಲಿಸುವ ಕ್ಲೈಂಟ್ **ಮಾಡಬಹುದು** ಮೊದಲು ಆಧುನಿಕ ವಿನಂತಿಯನ್ನು ಪ್ರಯತ್ನಿಸಲು. ಇದರಲ್ಲಿ
`400 Bad Request`, ಅದು **ಮಾಡಬೇಕು** ವಿಷಯವನ್ನು ಪರಿಶೀಲಿಸಲು: ಗುರುತಿಸಲಾದ ಆಧುನಿಕ ದೋಷವಿದ್ದರೆ
ವಿನಂತಿಯನ್ನು ಮರುಪ್ರಯತ್ನಿಸಬೇಕು ಅಥವಾ ಸರಿಪಡಿಸಬೇಕು; ಖಾಲಿ ಅಥವಾ ಗುರುತಿಸಲಾಗದ ವಿಷಯವಿದ್ದರೆ
ಹಿಂತಿರುಗಬೇಕು
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| ಪ್ರತಿಕ್ರಿಯೆ | ಈ ಲ್ಯಾಬ್ | ಪರೀಕ್ಷೆ |
| --- | --- | --- |
| ಖಾಲಿ ವಿಷಯದೊಂದಿಗೆ 400 | ಹಳೆಯದಾಗಿರುವ ಸಾಧ್ಯತೆ. ಅನುಮತಿ ಇದ್ದರೆ ಮಾತ್ರ ಹಿಂತಿರುಗುತ್ತದೆ. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 ಅಥವಾ 403 | `PermissionDeniedError`, ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಅನುಮತಿ ಇದ್ದರೂ ಸಹ | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx ಅಥವಾ ಸಮಯ ಮಿತಿ | `PeerUnavailableError`. ಸೇವೆ ಸ್ಥಗಿತವಾಗಿರುವುದು ಯುಗದ ಸಾಕ್ಷಿಯಲ್ಲ. | ನೀತಿ ಕೋಡ್‌ನಲ್ಲಿ ಒಳಗೊಂಡಿದೆ; ಸ್ಥಿರಗೊಳಿಸಿದ ಪೀರ್ ಇಲ್ಲ |

HTTP ನಿಯಮವು `400` ವಿಷಯಗಳ ಬಗ್ಗೆ. ಒಂದು `401` ಅಥವಾ `403` ಇವುಗಳಿಂದ ಬರುತ್ತದೆ
[ಅಧಿಕಾರೀಕರಣ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
ಆವೃತ್ತಿ ನಿರ್ವಹಣೆಯಿಂದಲ್ಲ; ಆದ್ದರಿಂದ ಲ್ಯಾಬ್ ಅದನ್ನು ಎಂದಿಗೂ ಯುಗದ ಸೂಚನೆ ಎಂದು ಪರಿಗಣಿಸುವುದಿಲ್ಲ. TypeScript SDK ಯ
ಪರಿಶೀಲನಾ ನೀತಿಯೂ ಇದೇ ನಿರ್ಧಾರ ಮಾಡುತ್ತದೆ. SDK 2.3.0 ನ `mode="auto"` ಹಾಗಲ್ಲ: HTTP ಮೂಲಕ,
ಸರಳ 401 ಅನ್ನು JSON-RPC ದೋಷವನ್ನಾಗಿ ಪರಿವರ್ತಿಸಿ ಕ್ಲೈಂಟ್ ಡೌನ್‌ಗ್ರೇಡ್ ಆಗುವಂತೆ ಮಾಡುತ್ತದೆ.
`test_sdk_auto_mode_downgrades_on_a_bare_401` ಆ ನಡವಳಿಕೆಯನ್ನು ದಾಖಲಿಸುತ್ತದೆ; ಹೀಗಾಗಿ
ಲ್ಯಾಬ್ ಅದನ್ನು ಏಕೆ ಸುತ್ತುವರಿಯುತ್ತದೆ ಎಂಬುದನ್ನು ನೀವು ನೋಡಬಹುದು.

> [!IMPORTANT]
> ಟೋಕನ್ ಇಲ್ಲದಿರುವುದರಿಂದ ಉಂಟಾಗುವ ಡೌನ್‌ಗ್ರೇಡ್ ನಿಜವಾದ ಸಮಸ್ಯೆಯನ್ನು ಮರೆಮಾಡುತ್ತದೆ. ಕ್ಲೈಂಟ್
> 2025-11-25 ಮೂಲಕ ಸಂಪರ್ಕಿಸಿ ನಂತರ ವಿಫಲವಾಗುತ್ತದೆ, ಇಲ್ಲವೇ ಕಡಿಮೆ ವೈಶಿಷ್ಟ್ಯಗಳೊಂದಿಗೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ; ಆದರೆ
> ಯಾರೂ ಪ್ರಮಾಣೀಕರಣ ವಿವರಗಳನ್ನು ಪರಿಶೀಲಿಸುವುದಿಲ್ಲ. ಯುಗವನ್ನು ಪರಿಗಣಿಸುವ ಮೊದಲು
> ಅನುಮತಿ ದೋಷಗಳನ್ನು ಎಬ್ಬಿಸಿ.

## ಮೌನ ಡೌನ್‌ಗ್ರೇಡ್ ವಿಫಲವಾಗುವಂತೆ ಮಾಡಿ

ನಿರ್ದಿಷ್ಟತೆಯ ಹೊಂದಾಣಿಕೆ ಮ್ಯಾಟ್ರಿಕ್ಸ್ ಪ್ರಕಾರ, ಆಧುನಿಕ-ಮಾತ್ರ ಕ್ಲೈಂಟ್ ಹಳೆಯ
ಸರ್ವರ್ ವಿರುದ್ಧ ವಿಫಲವಾಗುತ್ತದೆ; ಮತ್ತು ಕ್ಲೈಂಟ್ **ಮಾಡಬೇಕು** ಮೊದಲು ಪರಿಶೀಲಿಸಿ, ಹೀಗಾಗಿ ಅದು
ನಿರ್ಣಾಯಕವಾಗಿ ವಿಫಲವಾಗಿ “ಬಳಕೆದಾರರಿಗೆ ಕ್ರಮ ಕೈಗೊಳ್ಳಬಹುದಾದ ದೋಷವನ್ನು ತೋರಿಸುತ್ತದೆ”
([ಆವೃತ್ತಿ ನಿರ್ವಹಣೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
ಲ್ಯಾಬ್ ಇದನ್ನು ಎರಡು ಬಾರಿ ಜಾರಿಗೊಳಿಸುತ್ತದೆ:

1. **ಸಂಪರ್ಕಿಸುವಾಗ.** `negotiate(allow_legacy=False)` ದೋಷ ಎಸೆಯುತ್ತದೆ
   `DowngradeRefusedError` ಪರಿಶೀಲನೆಯು ಹಳೆಯದಾಗಿದೆ ಎಂದು ತಿಳಿಸಿದಾಗ.
2. **ಟ್ರೇಸ್‌ನಿಂದ.** `require_modern(records)` ದೋಷ ಎಸೆಯುತ್ತದೆ `SilentDowngradeError`
   ವೈರ್‌ನಲ್ಲಿ ಯಶಸ್ವಿಯಾದ `server/discover` ಇದೆ ಮತ್ತು ನಂತರದ ಪ್ರತಿಯೊಂದು
   ವಿನಂತಿಯೂ `2026-07-28` ಅನ್ನು ಒಳಗೊಂಡಿದೆ ಎಂದು ತೋರದಿದ್ದರೆ `_meta`. ಇದನ್ನು CI ಗಾರ್ಡ್ ಆಗಿ ಬಳಸಿ.

`test_client_requiring_modern_fails_loudly_on_old_peer` ಎರಡನ್ನೂ ಒಳಗೊಂಡಿದೆ.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` ತೋರಿಸುತ್ತದೆ
ಎರಡನೇ ಗಾರ್ಡ್ ಏಕೆ ಮುಖ್ಯ ಎಂಬುದನ್ನು: `Client(mode="2026-07-28")` ಪರಿಶೀಲನೆ ಕಳುಹಿಸುವುದಿಲ್ಲ; ಆದ್ದರಿಂದ
ಹಳೆಯ ಪೀರ್ ಮೊದಲು `tools/call` ಚಲಾಯಿಸುತ್ತದೆ, ನಂತರ SDK ಉತ್ತರವನ್ನು ತಿರಸ್ಕರಿಸುತ್ತದೆ. ಟ್ರೇಸ್
ಕರೆ ಚಲಾಯಿತೆಂದು ತೋರಿಸುತ್ತದೆ, ಮತ್ತು `require_modern` ಅದನ್ನು ಗುರುತಿಸುತ್ತದೆ.

## ಬೆಂಬಲವಿಲ್ಲದ್ದು ಎಂದರೆ ವಿಫಲವಾದದ್ದು ಅಲ್ಲ

ಪೀರ್ ಸಾಮರ್ಥ್ಯವನ್ನು ಪ್ರಕಟಿಸದಿದ್ದಾಗ ಅಥವಾ ಒಂದು ಟೂಲ್ ಅನ್ನು ಪಟ್ಟಿ ಮಾಡದಿದ್ದಾಗ, ಲ್ಯಾಬ್
ವರದಿ ಮಾಡುತ್ತದೆ `unsupported` ಮತ್ತು ಏನನ್ನೂ ಕಳುಹಿಸುವುದಿಲ್ಲ. ಒಂದು `failed` ಫಲಿತಾಂಶ ಎಂದರೆ ವಿನಂತಿಯನ್ನು
ಕಳುಹಿಸಲಾಗಿದೆ ಮತ್ತು ಏನೋ ತಪ್ಪಾಗಿದೆ ಎಂದರ್ಥ: JSON-RPC ದೋಷ, `isError`ಅಥವಾ ಫಲಿತಾಂಶವು
ಟೂಲ್‌ನ `outputSchema`ಅನ್ನು ಉಲ್ಲಂಘಿಸುತ್ತದೆ. ಈ ಎರಡಕ್ಕೂ ಬೇರೆಬೇರೆ ಪರಿಹಾರಗಳು ಬೇಕು. ಬೆಂಬಲಿತವಲ್ಲ
ಎಂದರೆ ನೀವು ಬೇರೆ ಮಾರ್ಗವನ್ನು ಆರಿಸಿಕೊಳ್ಳಬೇಕು. ವಿಫಲವಾಗಿದೆ ಎಂದರೆ ನೀವು ತನಿಖೆ ಮಾಡಬೇಕು.

ದ [tools specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
ಸರ್ವರ್‌ಗಳು **ಕಡ್ಡಾಯವಾಗಿ** ಔಟ್‌ಪುಟ್‌ಗೆ ಅನುಗುಣವಾಗಿರುವ ರಚನಾತ್ಮಕ ಫಲಿತಾಂಶಗಳನ್ನು ಹಿಂತಿರುಗಿಸಬೇಕು ಎಂದು ಹೇಳುತ್ತದೆ
ಮತ್ತು ಕ್ಲೈಂಟ್‌ಗಳು **ಮಾಡುವುದು ಸೂಕ್ತ** ಅವುಗಳನ್ನು ಪರಿಶೀಲಿಸಬೇಕು. SDK 2.3.0 ನಲ್ಲಿ ಪರಿಶೀಲನೆ ನಡೆಯುವುದು
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) ನಲ್ಲಿ, ಮತ್ತು "ಟೂಲ್ ಹಿಂತಿರುಗಿಸಿದ ರಚನಾತ್ಮಕ ವಿಷಯ ಅಮಾನ್ಯವಾಗಿದೆ" ಎಂಬ ದೋಷವನ್ನು ಉಂಟುಮಾಡುತ್ತದೆ (L1154).
ಲ್ಯಾಬ್ ಇದನ್ನು ಹೀಗೆ ವರದಿ ಮಾಡುತ್ತದೆ `failed`, ಎರಡೂ ಅವಧಿಗಳಲ್ಲೂ.

| ಪ್ರಕರಣ | ಫಲಿತಾಂಶ | ಪರೀಕ್ಷೆ |
| --- | --- | --- |
| `structuredContent` ಹೊಂದಿಕೆಯಾಗುತ್ತದೆ `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` ಉಲ್ಲಂಘಿಸುತ್ತದೆ `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| resources ಸಾಮರ್ಥ್ಯವಿಲ್ಲದ ಹಳೆಯ ಪೀರ್ | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## ಭಾಷಾ ವ್ಯತ್ಯಾಸಗಳು

ಪ್ರತಿ SDKಯಲ್ಲೂ ಎಲ್ಲೋ ಒಂದು ಕಡೆ 2025-11-25 ಡೀಫಾಲ್ಟ್ ಆಗಿ ಉಳಿದಿದೆ; ಆದ್ದರಿಂದ ಅಪ್‌ಗ್ರೇಡ್ ಮಾತ್ರ ಮಾಡಿದರೆ
ನೀವು ಹಳೆಯ ಆವೃತ್ತಿಯಲ್ಲೇ ಉಳಿಯಬಹುದು. ಏನನ್ನು ಬದಲಾಯಿಸಬೇಕೆಂದು ಈ ಕೋಷ್ಟಕ ತೋರಿಸುತ್ತದೆ. ಪ್ರತಿ ಕಾರ್ಡ್‌ನಲ್ಲಿ
ವಿವರಗಳು ಮತ್ತು ಮೂಲ ಸಾಲುಗಳಿವೆ.

| ಭಾಷೆ | ಹಿಂದೆ (2025-11-25 ಶೈಲಿ) | ನಂತರ (2026-07-28) | ಡೌನ್‌ಗ್ರೇಡ್‌ನ ಅಪಾಯ | ಮೂಲ | ಕಾರ್ಡ್ |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` ಜೊತೆಗೆ `mode="auto"` ಅಥವಾ `mode="2026-07-28"` | HTTP ಮೂಲಕ, `mode="auto"` ಸರಳ 401 ಬಂದಾಗ ಡೌನ್‌ಗ್ರೇಡ್ ಆಗುತ್ತದೆ; ಆವೃತ್ತಿಯನ್ನು ನಿಗದಿಪಡಿಸಿದರೆ ಯಾವುದೇ ಪ್ರೋಬ್ ಕಳುಹಿಸುವುದಿಲ್ಲ | [v2ಗೆ ವಲಸೆ](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | ಕ್ಲೈಂಟ್, ಸರ್ವರ್ ಮತ್ತು ಕೋರ್ 2.4.0 ಜೊತೆಗೆ `@modelcontextprotocol/node` 2.1.2; `serveStdio()` ಅಥವಾ `createMcpHandler()` ಜೊತೆಗೆ `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | ಡೀಫಾಲ್ಟ್ `connect()` ಇನ್ನೂ 2025ರ ಹ್ಯಾಂಡ್‌ಶೇಕ್ ಆಗಿದೆ | [2026-07-28ಕ್ಕೆ ಬೆಂಬಲ](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | ಸ್ಟೇಟ್‌ಫುಲ್ HTTP; `ProtocolVersion` ಹಿಂದಿನ ಆವೃತ್ತಿಯಲ್ಲೇ ಉಳಿದಿದೆ | `ProtocolVersion = "2026-07-28"` ಸರ್ವರ್ ಮತ್ತು ಕ್ಲೈಂಟ್ ಆಯ್ಕೆಗಳಲ್ಲಿ; `WithHttpTransport(o => o.Stateless = true)` | ಆವೃತ್ತಿ ನಿಗದಿಪಡಿಸದ ಕ್ಲೈಂಟ್ 5-ಸೆಕೆಂಡ್ ನಂತರ ಹಿಂದಿನ ಆವೃತ್ತಿಗೆ ಮರಳುತ್ತದೆ `DiscoverProbeTimeout`, ಚಳಿ ಪ್ರಾರಂಭದಲ್ಲಿ ಇದು ತಪ್ಪಿಹೋಗಬಹುದು | [v2.0.0 ಬಿಡುಗಡೆ](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` ಮತ್ತು `.client`, ಹಳೆಯ ಸ್ಟೇಟ್‌ಲೆಸ್ ಸರ್ವರ್ ಸೇರಿದಂತೆ | `io.modelcontextprotocol.modern.server.McpServer` ಮತ್ತು `.modern.client.McpClient`; Spring AI `protocol=MODERN` | ಹಳೆಯ ಸ್ಟೇಟ್‌ಲೆಸ್ ಆವೃತ್ತಿಯು 2026-07-28 ಅಲ್ಲ; ಸೆಟ್ಟಿಂಗ್ ಇಲ್ಲದೆ Spring AI ಹಳೆಯ ಆವೃತ್ತಿಯಲ್ಲೇ ಉಳಿಯುತ್ತದೆ | [v2.2.0 ಬಿಡುಗಡೆ](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` ಜೊತೆಗೆ `ClientLifecycleMode::Discover` ಅಥವಾ `Auto`; `with_legacy_session_mode(false)` | `serve()` ಇನ್ನೂ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ `initialize` | [rmcp-v3.0.0 ಬಿಡುಗಡೆ](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go ಮತ್ತು Ruby ಈ ಕೋರ್ಸ್‌ನಲ್ಲಿನ ಭಾಷಾ ಮಾರ್ಗಗಳಲ್ಲ. ಈ
[Go ಮತ್ತು Ruby ಉಲ್ಲೇಖ ಟಿಪ್ಪಣಿಗಳು](cards/reference-go-ruby.md) Go 1.9.0ರ
`StreamableHTTPOptions.Stateless` ಮತ್ತು Ruby 1.13.0ರ subscription bus ಅನ್ನು ಒಳಗೊಂಡಿವೆ.

> [!NOTE]
> ವ್ಯತ್ಯಾಸಗಳ ಸಾಲುಗಳು ಪ್ರತಿ SDKಯ ಟ್ಯಾಗ್ ಮಾಡಿದ ಬಿಡುಗಡೆ ಟಿಪ್ಪಣಿಗಳು ಮತ್ತು ಮೂಲದಿಂದ ಬಂದಿವೆ. ಕೆಳಗಿನ
> ಸಾಮಾನ್ಯ ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್ ಅನ್ನು 2026-12-04ರಂದು ಪ್ರತಿಯೊಂದು ಭಾಷೆಯಲ್ಲೂ ಚಲಾಯಿಸಲಾಯಿತು. ಪ್ರತಿ ಕಾರ್ಡ್‌ನಲ್ಲಿ ಅದರ ಲೇಖಕರು ಚಲಾಯಿಸಿದ ಇತರ ಸ್ನಿಪೆಟ್‌ಗಳ ವಿವರ
> ಇದೆ.

### ಪ್ರತಿ ಭಾಷೆಯನ್ನು ಒಂದೇ ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್‌ನೊಂದಿಗೆ ಪರಿಶೀಲಿಸಿ

ಪ್ರತಿಯೊಂದು ಭಾಷೆಯ ಸ್ಟೇಟ್‌ಲೆಸ್ ಕೋರ್ ಸರ್ವರ್ ಅದೇ ಒಂಬತ್ತು ಹಂತಗಳ
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) ನೊಂದಿಗೆ
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)ಮರುಚಲಾಯಿಸುತ್ತದೆ. ಪ್ರತಿಯೊಂದನ್ನೂ ಹೀಗೆ ಚಲಾಯಿಸಿ
`03-GettingStarted/17-stateless-core/solution/<language>`:

| ಭಾಷೆ | ಫೋಲ್ಡರ್ | ಬಿಲ್ಡ್ | ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್ ಪರೀಕ್ಷೆ | ಇಲ್ಲಿ ಚಲಾಯಿಸಿ |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | ಹೌದು: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` ನಂತರ `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | ಹೌದು, stdio ಪರಿಹಾರದೊಂದಿಗೆ (ಕೆಳಗೆ ನೋಡಿ) |
| C# | `dotnet` | `dotnet restore` ನಂತರ `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | ಹೌದು: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | ಹೌದು: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | ಹೌದು: `Ran 1 test`, `OK` |

ಆಜ್ಞೆಗಳು Windows ಮಾರ್ಗಗಳನ್ನು ಬಳಸುತ್ತವೆ. macOS ಅಥವಾ Linux ನಲ್ಲಿ ಫಾರ್ವರ್ಡ್ ಸ್ಲ್ಯಾಶ್‌ಗಳನ್ನು ಬಳಸಿ.
ನಮೂನಾ CI ಎಲ್ಲಾ ಐದು ಭಾಷೆಗಳಿಗೂ ಒಂದೇ ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್ ಅನ್ನು ಚಲಾಯಿಸುತ್ತದೆ.

ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್ ಒಂದು SDK ವ್ಯತ್ಯಾಸವನ್ನು ಕಂಡುಹಿಡಿದಿದೆ. TypeScript SDK 2.4.0ರ `serveStdio`
ಮೊದಲ ಆಧುನಿಕ ವಿನಂತಿಯ ನಂತರ ಪ್ರೋಟೋಕಾಲ್ ಆವೃತ್ತಿಯನ್ನು ಪರಿಶೀಲಿಸುವುದನ್ನು ನಿಲ್ಲಿಸುತ್ತದೆ; ಹೀಗಾಗಿ
ಬೆಂಬಲಿಸದ ಆವೃತ್ತಿಯು ಹಿಂತಿರುಗಿಸುವ ಬದಲು ಸರ್ವರ್‌ಗೆ ತಲುಪಿತು `-32022`.
TypeScript ಪರಿಹಾರವು ಪ್ರತಿ ವಿನಂತಿಗೆ ಲೇಬಲ್ ಹೊಂದಿರುವ ಪರಿಶೀಲನೆಯನ್ನು ಸೇರಿಸುತ್ತದೆ. ಇದನ್ನು
[TypeScript ಕಾರ್ಡ್](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
ವಿವರಿಸುತ್ತದೆ.

ದ [ಸಾಮರ್ಥ್ಯಗಳ ಮ್ಯಾಟ್ರಿಕ್ಸ್](capability-matrix.md) ಪ್ರತಿಯೊಂದು ವೈಶಿಷ್ಟ್ಯ ಮತ್ತು
ಭಾಷೆಗೆ, ಅದನ್ನು ಸಾಬೀತುಪಡಿಸುವ ಪರೀಕ್ಷೆ, ಬೆಂಬಲಿತವಲ್ಲ ಎಂದು ನಿರೀಕ್ಷಿಸಲಾದ ಪ್ರಕರಣಗಳು
ಮತ್ತು ಒಂದು ಕೋಶವು UNVERIFIED ಆಗಿರುವ ಕಾರಣವನ್ನು ಪಟ್ಟಿ ಮಾಡುತ್ತದೆ.

ಐಚ್ಛಿಕ [ದಿನಾಂಕ ಹೊಂದಿದ ದೂರಸ್ಥ ವೀಕ್ಷಣೆ](remote-observations/README.md) ತೋರಿಸುವುದೇನೆಂದರೆ
ಈ ವ್ಯತ್ಯಾಸ ಏಕೆ ಮುಖ್ಯ ಎಂಬುದನ್ನು: ಡಿಸೆಂಬರ್ 5ರಂದು Microsoft Learn ಆಧುನಿಕ
ಹುಡುಕಾಟವನ್ನು ನಿರಾಕರಿಸಿತು; ಆದರೆ ಪ್ರತ್ಯೇಕವಾಗಿ ಆಯ್ಕೆ ಮಾಡಿದ ಹಳೆಯ ಸಂಪರ್ಕವು 2025-06-18 ಅನ್ನು ಒಪ್ಪಿಕೊಂಡಿತು.
ಈ ಕ್ಯಾಪ್ಚರ್‌ಗಳು ಕೋರ್ಸ್‌ನ ಜುಲೈ ಗುರಿಯನ್ನು ಬದಲಾಯಿಸುವುದಿಲ್ಲ. ಸಾಮಾನ್ಯ ಲ್ಯಾಬ್ ಆಫ್‌ಲೈನ್‌ನಲ್ಲೇ ಇರುತ್ತದೆ.

## ಶ್ರೇಣಿಗಳು ಮತ್ತು ಟೂಲ್‌ಗಳು ವಿಭಿನ್ನ ಪ್ರಶ್ನೆಗಳಿಗೆ ಉತ್ತರಿಸುತ್ತವೆ

- **SDK ಶ್ರೇಣಿಗಳು.** ನಲ್ಲಿ [SDK ಪಟ್ಟಿ](https://modelcontextprotocol.io/docs/sdk),
  Rust ಮತ್ತು Ruby ಶ್ರೇಣಿ 1ರಲ್ಲಿವೆ; Java ಶ್ರೇಣಿ 2ರಲ್ಲಿದೆ. ಶ್ರೇಣಿಯು
  ವಿಸ್ತರಣೆಗಳ ಬೆಂಬಲವನ್ನು ಖಚಿತಪಡಿಸುವುದಿಲ್ಲ: [SDK ಶ್ರೇಣಿಗಳ ಪುಟ](https://modelcontextprotocol.io/community/sdk-tiers)
  Tasks ನಂತಹ ವಿಸ್ತರಣೆಗಳು "ಯಾವುದೇ ಶ್ರೇಣಿಗೂ ಕಡ್ಡಾಯವಲ್ಲ" ಎಂದು ಹೇಳುತ್ತದೆ.
- **ಮೂರು ಪರಿಶೀಲನೆಗಳು, ಮೂರು ಪ್ರಶ್ನೆಗಳು.** ಪ್ಯಾಕೇಜ್ ಮರುಸ್ಥಾಪನೆಯು "ನಿಗದಿಪಡಿಸಿದ
  ಆವೃತ್ತಿಗಳು ಹೊಂದಿಕೆಯಾಗುತ್ತವೆಯೇ?" ಎಂಬುದಕ್ಕೆ ಉತ್ತರಿಸುತ್ತದೆ. ಒಂದು [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  ಯಶಸ್ಸು "ಈ ಸರ್ವರ್ ಈ ಒಂದು ಕ್ಲೈಂಟ್‌ಗೆ ಉತ್ತರಿಸಿತೇ?" ಎಂಬುದಕ್ಕೆ ಉತ್ತರಿಸುತ್ತದೆ. ಉತ್ತೀರ್ಣವಾದ
  [ಅಪ್‌ಸ್ಟ್ರೀಮ್ ಅನುಸರಣಾ](https://github.com/modelcontextprotocol/conformance)
  ಸನ್ನಿವೇಶವು "ಸರ್ವರ್ ಆ ಸನ್ನಿವೇಶದ ನಿರೀಕ್ಷೆಯಂತೆ ವರ್ತಿಸುತ್ತದೆಯೇ?" ಎಂಬುದಕ್ಕೆ ಉತ್ತರಿಸುತ್ತದೆ.
  Conformance v0.1.16 ಅನ್ನು 2026-03-27ರಂದು, 2026-07-28ರ
  ಆವೃತ್ತಿಗೆ ಮುನ್ನ ಪ್ರಕಟಿಸಲಾಯಿತು; ಆದ್ದರಿಂದ ನೀವು ಗುರಿಯಾಗಿಸಿಕೊಂಡ ಆವೃತ್ತಿಯನ್ನು ಸನ್ನಿವೇಶ ಒಳಗೊಂಡಿದೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ. ಈ ಮೂರರಲ್ಲಿ ಯಾವುದೂ
  ನಿರ್ದಿಷ್ಟ ಸಂಪರ್ಕವು ಯಾವ ಆವೃತ್ತಿಯನ್ನು ಬಳಸಿತು ಎಂದು ತಿಳಿಸುವುದಿಲ್ಲ. ಅದನ್ನು ಟ್ರೇಸ್
  ತಿಳಿಸುತ್ತದೆ.

## ಲ್ಯಾಬ್ ಚಲಾಯಿಸಿ

ಇಂದ [`solution/python`](solution/python/README.md), ನಿಗದಿಪಡಿಸಿದ SDK ಅನ್ನು ಸ್ಥಾಪಿಸಿ
ಆಧುನಿಕ ಪೀರ್ ಅನ್ನು ಪ್ರಯತ್ನಿಸಿ, ನಂತರ ಹಳೆಯದನ್ನು ಪ್ರಯತ್ನಿಸಿ:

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

ಎರಡನೇ ಆಜ್ಞೆಯು ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿ ಕೋಡ್ 1ರೊಂದಿಗೆ ನಿರ್ಗಮಿಸುತ್ತದೆ.
[Python ಪರಿಹಾರ](solution/python/README.md) ಇತರ ಪೀರ್‌ಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡುತ್ತದೆ: ಮೌನವಾಗಿರುವ
ಒಂದು, ಕಸದ ದತ್ತಾಂಶ ಕಳುಹಿಸುವ ಒಂದು ಮತ್ತು ಅನುಮತಿ ದೋಷದೊಂದಿಗೆ ನಿರಾಕರಿಸುವ ಒಂದು.

## ಪರಿಶೀಲಿಸಿ

ಇಂದ `solution/python`, ಚಲಾಯಿಸಿ:

```powershell
python -W error -m unittest -v test_migration
```

ನಿರೀಕ್ಷಿಸಿ `Ran 25 tests` ಮತ್ತು `OK`. ಸೂಟ್‌ಗೆ ನೆಟ್‌ವರ್ಕ್ ಅಗತ್ಯವಿಲ್ಲ; ಪರೀಕ್ಷೆಗಳು
ಮೌನವಾಗಿರುವ ಪೀರ್‌ಗಾಗಿ ಕಾಯುವಾಗ ನಿದ್ರಿಸುವ ಬದಲು 0.5-ಸೆಕೆಂಡ್ ಕಾಲಮಿತಿಯಲ್ಲಿ ಉತ್ತೀರ್ಣವಾಗುತ್ತವೆ. ಇದು
ಇದನ್ನೂ ಪರಿಶೀಲಿಸುತ್ತದೆ:

- ಕಮಿಟ್ ಮಾಡಿರುವ ಹಿಂದಿನ, ನಂತರದ ಮತ್ತು ಫಾಲ್‌ಬ್ಯಾಕ್ ಟ್ರೇಸ್‌ಗಳು 2025-11-25,
  2026-07-28 ಮತ್ತು ಉದ್ದೇಶಪೂರ್ವಕ ಫಾಲ್‌ಬ್ಯಾಕ್ ಅನ್ನು ಸಾಬೀತುಪಡಿಸುತ್ತವೆ; ಹೊಸ ಕ್ಯಾಪ್ಚರ್ ಅವುಗಳಿಗೆ ಹೊಂದಿಕೆಯಾಗುತ್ತದೆ
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 ಒಂದು `x-mcp-header` ಅನೋಟೇಶನ್ ಅನ್ನು `float` ಪ್ಯಾರಾಮೀಟರ್‌ನಲ್ಲಿ ಬಳಸುವುದನ್ನು ನಿರಾಕರಿಸುತ್ತದೆ;
  ನೀವು ಟೂಲ್ ಅನ್ನು ನೋಂದಾಯಿಸುವಾಗ (`test_x_mcp_header_is_validated_at_registration`).
  ದ [tools specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  ಅನೋಟೇಶನ್ ಅನ್ನು ಪೂರ್ಣಾಂಕ, ಸ್ಟ್ರಿಂಗ್ ಮತ್ತು ಬೂಲಿಯನ್ ಪ್ಯಾರಾಮೀಟರ್‌ಗಳಲ್ಲಿ ಮಾತ್ರ ಅನುಮತಿಸುತ್ತದೆ.

ದ [Python ಪರಿಹಾರದ README](solution/python/README.md#verify) ಎಲ್ಲಾ 25
ಪರೀಕ್ಷೆಗಳು ಏನನ್ನು ಸಾಬೀತುಪಡಿಸುತ್ತವೆ ಎಂದು ತಿಳಿಸುತ್ತದೆ.

## ಮೂಲದ ವಿವರಗಳು

- ವಿಶೇಷಣ 2026-07-28:
  [stdio ಹಿಂದಿನ ಆವೃತ್ತಿಯ ಹೊಂದಾಣಿಕೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [Streamable HTTP ಹಿಂದಿನ ಆವೃತ್ತಿಯ ಹೊಂದಾಣಿಕೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [ಆವೃತ್ತಿ ನಿರ್ವಹಣೆ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [ಜೀವನಚಕ್ರ](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [ಟೂಲ್‌ಗಳು](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  ಮತ್ತು [ಬದಲಾವಣೆಗಳ ಪಟ್ಟಿ](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, ಮತ್ತು
  `src/mcp/server/mcpserver/tools/base.py`.
  [v2.3.0 ಬಿಡುಗಡೆ ಟಿಪ್ಪಣಿಗಳು](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  ನೋಂದಣಿ ಸಮಯದ `x-mcp-header` ಪರಿಶೀಲನೆಯನ್ನು ವಿವರಿಸುತ್ತವೆ (#3620).
- TypeScript, C#, Java, Rust, Go ಮತ್ತು Ruby ಮೂಲಗಳನ್ನು ಪ್ರತಿ
  [ಕಾರ್ಡ್‌ನಲ್ಲಿ](#language-deltas).
- ನಲ್ಲಿರುವ ಸ್ಥಿರಗೊಳಿಸಿದ ಪೀರ್‌ಗಳು `solution/python` ತಮ್ಮ ವೈರ್ ಬೈಟ್‌ಗಳಿಗಾಗಿ ಪ್ರಮಾಣಿತ ಲೈಬ್ರರಿಯನ್ನು ಮಾತ್ರ ಬಳಸುತ್ತವೆ; ಆದ್ದರಿಂದ SDK ಅಪ್‌ಗ್ರೇಡ್ ಅವು ಕಳುಹಿಸುವುದನ್ನು ಬದಲಾಯಿಸಲಾರದು.
  ತಮ್ಮ

ಗೆ ಹಿಂತಿರುಗಿ [ಮಾಡ್ಯೂಲ್ ಕಲಿಕಾ ಮಾರ್ಗ](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->