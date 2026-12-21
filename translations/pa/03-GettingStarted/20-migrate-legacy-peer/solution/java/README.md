# Java ਵਿੱਚ ਪੁਰਾਣੇ-ਪੀਅਰ ਦੀ ਕਸਰਤ

> ਇਹ ਪਾਠ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP ਨਿਰਧਾਰਨ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ਇਹ ਪਾਠ ਦੀ ਪੁਰਾਣੇ-ਪੀਅਰ/ਆਧੁਨਿਕ-ਪੀਅਰ ਵਾਲੀ ਕਸਰਤ ਦਾ Java ਸੰਸਕਰਣ ਹੈ। ਤੁਸੀਂ
ਅਧਿਕਾਰਤ
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
ਨੂੰ ਉਹਨਾਂ ਹੀ ਸਥਿਰ ਪੀਅਰਾਂ ਨਾਲ ਜੋੜਦੇ ਹੋ ਜਿਨ੍ਹਾਂ ਨੂੰ [Python ਹੱਲ](../python/README.md) ਵਰਤਦਾ ਹੈ,
ਫਿਰ ਵਾਇਰ ਤੋਂ ਸਾਬਤ ਕਰਦੇ ਹੋ ਕਿ ਕਿਹੜਾ ਪ੍ਰੋਟੋਕੋਲ ਰੀਵਿਜ਼ਨ ਚੱਲਿਆ। ਇਸ ਵਿੱਚ ਸਿਰਫ਼ ਮੁੱਖ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਸ਼ਾਮਲ ਹਨ
। Java ਲਈ ਕੋਈ ਐਕਸਟੈਂਸ਼ਨ ਕਸਰਤਾਂ ਨਹੀਂ ਹਨ।

Java SDK 2.2.0 ਵਿੱਚ ਆਪਣੇ ਆਪ ਫਾਲਬੈਕ ਨਹੀਂ ਹੁੰਦਾ। ਇਸਦਾ ਆਧੁਨਿਕ ਕਲਾਇੰਟ
(`io.modelcontextprotocol.modern.client`) ਸਿਰਫ਼ 2026-07-28 ਬੋਲਦਾ ਹੈ ਅਤੇ ਕਦੇ ਨਹੀਂ
ਭੇਜਦਾ `initialize`। ਇਸਦਾ ਪੁਰਾਤਨ ਕਲਾਇੰਟ (`io.modelcontextprotocol.client`)
2025 ਦੇ ਰੀਵਿਜ਼ਨਾਂ ਨਾਲ ਸੰਚਾਰ ਕਰਦਾ ਹੈ ਅਤੇ ਹਮੇਸ਼ਾ ਇਸ ਨਾਲ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ `initialize`। ਇਨ੍ਹਾਂ ਵਿੱਚੋਂ ਕੋਈ ਵੀ ਦੂਜੇ ਉੱਤੇ
ਸਵਿੱਚ ਨਹੀਂ ਕਰਦਾ। ਇਸ ਲਈ ਇਹ ਹੱਲ ਡਾਊਨਗ੍ਰੇਡ ਨੂੰ ਸਪਸ਼ਟ,
ਚੋਣਵਾਂ ਵਿਕਲਪ ਬਣਾਉਂਦਾ ਹੈ, ਅਤੇ ਟੈਸਟ ਦਿਖਾਉਂਦੇ ਹਨ ਕਿ 2026-07-28 ਦੀ ਲੋੜ ਵਾਲਾ ਕਲਾਇੰਟ
ਚੁੱਪਚਾਪ 2025-11-25 ਚਲਾਉਣ ਦੀ ਬਜਾਏ ਪੁਰਾਣੇ ਪੀਅਰ ਉੱਤੇ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਅਸਫਲ ਹੁੰਦਾ ਹੈ।

ਪਹਿਲਾਂ [ਪਾਠ](../../README.md) ਅਤੇ
[Java ਮਾਈਗ੍ਰੇਸ਼ਨ ਕਾਰਡ](../../cards/java.md) ਪੜ੍ਹੋ। ਇਹ ਉਹ ਨਿਯਮ ਸਮਝਾਉਂਦੇ ਹਨ ਜਿਨ੍ਹਾਂ ਦੀ ਇਹ
ਟੈਸਟ-ਸੂਟ ਜਾਂਚ ਕਰਦੀ ਹੈ।

## ਪੂਰਵ-ਲੋੜਾਂ

- Temurin JDK 25 (25.0.5.1+2 ਨਾਲ ਜਾਂਚਿਆ ਗਿਆ) ਅਤੇ Maven 3.9.x (ਜਾਂਚਿਆ ਗਿਆ
  3.9.11).
- ਤੁਹਾਡੇ ਕੋਲ Python 3.10 ਜਾਂ ਇਸ ਤੋਂ ਨਵਾਂ `PATH` ਦੇ ਤੌਰ 'ਤੇ `python`। ਪੀਅਰ ਸਿਰਫ਼
  Python ਦੀ ਮਿਆਰੀ ਲਾਇਬ੍ਰੇਰੀ ਵਰਤਦੇ ਹਨ, ਇਸ ਲਈ ਉਹਨਾਂ ਲਈ ਤੁਹਾਨੂੰ ਕੁਝ ਵੀ ਇੰਸਟਾਲ ਕਰਨ ਦੀ ਲੋੜ ਨਹੀਂ। ਜੇ ਤੁਹਾਡੇ
  ਇੰਟਰਪ੍ਰੀਟਰ ਦਾ ਕੋਈ ਹੋਰ ਨਾਮ ਹੈ, ਤਾਂ ਇਹ ਸੈੱਟ ਕਰੋ `PYTHON` ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ, ਉਦਾਹਰਨ
  ਲਈ `$env:PYTHON = "python3"`.

ਪ੍ਰੋਜੈਕਟ ਲੌਗਾਂ ਲਈ `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 ਅਤੇ JUnit 6.1.3 ਨੂੰ ਪਿੰਨ ਕਰਦਾ ਹੈ।

## ਟੈਸਟ ਚਲਾਓ

ਇਸ ਫੋਲਡਰ ਤੋਂ:

```powershell
mvn -B -ntp verify
```

ਉਮੀਦ ਕਰੋ `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` ਅਤੇ
`BUILD SUCCESS` ਲਗਭਗ 20 ਸਕਿੰਟਾਂ ਵਿੱਚ। ਹਰ ਟੈਸਟ ਆਪਣੀ ਪੀਅਰ ਪ੍ਰਕਿਰਿਆ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ
ਅਤੇ ਟੈਸਟ ਖ਼ਤਮ ਹੋਣ 'ਤੇ ਇਸਨੂੰ ਰੋਕ ਦਿੰਦਾ ਹੈ। ਇੱਕ ਕਲਾਸ ਚਲਾਉਣ ਲਈ, ਇਹ ਜੋੜੋ
`-Dtest=SilentDowngradeTest`.

ਚਲਾਉਣ ਦੌਰਾਨ SDK ਦੀਆਂ ਕੁਝ ਲੌਗ ਲਾਈਨਾਂ ਜਾਣ-ਬੁੱਝ ਕੇ ਵੀ ਛਪਦੀਆਂ ਹਨ। ਇਹ ਉਮੀਦ ਅਨੁਸਾਰ ਹਨ:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: ਇੱਕ ਪੁਰਾਤਨ ਪੀਅਰ ਨੇ ਜਾਂਚ ਦਾ ਜਵਾਬ ਦਿੱਤਾ `{}`.
- `Ignoring a malformed message from the server` ਅਤੇ
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  ਕੂੜਾ-ਕਰਕਟ ਪੀਅਰ, ਜਿਵੇਂ ਪਹਿਲਾਂ ਆਧੁਨਿਕ ਅਤੇ ਫਿਰ ਪੁਰਾਤਨ ਟ੍ਰਾਂਸਪੋਰਟ ਨੇ ਵੇਖਿਆ।
- `Tool call result validation failed`: ਪੁਰਾਤਨ ਕਲਾਇੰਟ ਨੇ ਰੱਦ ਕੀਤਾ
  `--bad-output`.
- `MCP server process failed with code 1`: Windows ਇਹ ਐਗਜ਼ਿਟ ਕੋਡ ਦੱਸਦਾ ਹੈ
  ਜਦੋਂ ਪੁਰਾਤਨ ਕਲਾਇੰਟ ਪੀਅਰ ਨੂੰ ਰੋਕਦਾ ਹੈ।

## ਟੈਸਟ-ਸੂਟ ਕਿਵੇਂ ਕੰਮ ਕਰਦੀ ਹੈ

ਟੈਸਟ-ਸੂਟ ਵਿੱਚ MCP ਸਰਵਰ ਸ਼ਾਮਲ ਨਹੀਂ ਹੈ। ਟੈਸਟ Python ਪੀਅਰਾਂ ਨੂੰ ਸ਼ੁਰੂ ਕਰਦੇ ਹਨ
ਇਸ ਤੋਂ `../python` ਦੀ ਵਰਤੋਂ ਕਰਕੇ `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| ਪੀਅਰ | ਇਹ ਕੀ ਹੈ |
| --- | --- |
| `auth_error_peer.py` | ਇੱਕ ਸਖ਼ਤ 2026-07-28 stdio ਸਰਵਰ। `get_forecast` ਨੂੰ ਲਾਜ਼ਮੀ ਕਰਦਾ ਹੈ `WEATHER_TOKEN=let-me-in`, ਨਹੀਂ ਤਾਂ ਇਹ ਵਾਪਸ ਕਰਦਾ ਹੈ `-32010`। ਇਹ ਜਵਾਬ ਦਿੰਦਾ ਹੈ `initialize` ਨਾਲ `-32022`। ਟੋਕਨ ਨਾਲ, ਇਹ ਆਧੁਨਿਕ ਪੀਅਰ ਹੈ। |
| `legacy_peer.py` | ਇੱਕ ਸਥਿਰ 2025-11-25 stdio ਸਰਵਰ। `--discover-error` ਇਹ ਚੁਣਦਾ ਹੈ ਕਿ ਜਵਾਬ ਕਿਵੇਂ ਦੇਣਾ ਹੈ `server/discover`: `-32601`, `-32602`, `-32000`, `{}`, ਜਾਂ ਚੁੱਪ ਰਹਿੰਦਾ ਹੈ। |
| `broken_peer.py` | ਇੱਕ ਮ੍ਰਿਤ ਪੀਅਰ ਜੋ ਚੁੱਪ ਰਹਿੰਦਾ ਹੈ ਜਾਂ ਕੂੜਾ ਡਾਟਾ ਲਿਖਦਾ ਹੈ। |
| `http_peer.py` | ਇੱਕ ਸਥਿਰ 2025-11-25 Streamable HTTP ਸਰਵਰ ਜੋ ਜਵਾਬ ਦਿੰਦਾ ਹੈ `server/discover` 400, 401, ਜਾਂ 403 ਨਾਲ। |
<!-- markdownlint-enable MD013 -->

ਵਿੱਚ ਕਲਾਸਾਂ `src/main/java/com/microsoft/mcp/sample/migration` ਲੈਬ ਦਾ ਕੰਮ ਕਰਦੀਆਂ ਹਨ:
ਲੈਬ ਦਾ ਕੰਮ ਕਰਦੀਆਂ ਹਨ:

- `Negotiator` ਕਨੈਕਸ਼ਨ ਨੀਤੀ ਹੈ। ਇਹ ਆਧੁਨਿਕ ਕਲਾਇੰਟ ਰਾਹੀਂ ਜਾਂਚ ਕਰਦਾ ਹੈ `server/discover`
  ਅਤੇ ਜਵਾਬ ਤੋਂ ਯੁੱਗ ਦਾ ਫ਼ੈਸਲਾ ਕਰਦਾ ਹੈ। ਇਹ
  ਸਿਰਫ਼ ਉਦੋਂ ਪੁਰਾਤਨ ਕਲਾਇੰਟ ਵੱਲ `Options.allowLegacy()` ਮੁੜਦਾ ਹੈ ਜਦੋਂ ਇਹ true ਹੋਵੇ।
  `Options.strict()` ਕਦੇ ਫਾਲਬੈਕ ਨਹੀਂ ਕਰਦਾ।
- `RecordingTransport` ਅਤੇ `RecordingLegacyTransport` SDK ਦੇ ਆਪਣੇ
  ਟ੍ਰਾਂਸਪੋਰਟਾਂ ਨੂੰ ਲਪੇਟਦੇ ਹਨ ਅਤੇ ਹਰ JSON-RPC ਸੁਨੇਹੇ ਨੂੰ ਇੱਕ ਵਿੱਚ ਦਰਜ ਕਰਦੇ ਹਨ `WireTrace`.
- `RevisionProof.prove()` ਸਿਰਫ਼ ਟ੍ਰੇਸ ਤੋਂ ਫ਼ੈਸਲਾ ਕਰਦਾ ਹੈ ਕਿ ਕਿਹੜਾ ਰੀਵਿਜ਼ਨ ਚੱਲਿਆ।
  `requireModern()` ਇੱਕ `SilentDowngrade` ਸਫਲ
  ਹੋਣ ਤੱਕ ਅਪਵਾਦ ਸੁੱਟਦਾ ਹੈ `server/discover` ਅਤੇ ਹਰ ਬਾਅਦ ਦੀ ਬੇਨਤੀ ਵਿੱਚ ਇਹ ਸ਼ਾਮਲ ਹੋਵੇ `2026-07-28`
  ਵਿੱਚ `_meta`। ਇਸਨੂੰ CI ਗਾਰਡ ਵਜੋਂ ਵਰਤੋ।
- `Exercise.tryTool()` ਅਤੇ `tryResources()` ਵਾਪਸ ਕਰਦੇ ਹਨ `Outcome`:
  `unsupported` ਜਦੋਂ ਪੀਅਰ ਕਿਸੇ ਸਮਰੱਥਾ ਦਾ ਇਸ਼ਤਿਹਾਰ ਨਹੀਂ ਦਿੰਦਾ ਜਾਂ ਕੋਈ ਟੂਲ ਸੂਚੀਬੱਧ ਨਹੀਂ ਕਰਦਾ
  (ਕੋਈ ਸੁਨੇਹਾ ਨਹੀਂ ਭੇਜਿਆ ਜਾਂਦਾ), `failed` ਜਦੋਂ ਬੇਨਤੀ ਭੇਜੀ ਗਈ ਅਤੇ ਅਸਫਲ ਹੋਈ, ਜਾਂ `ok`.
- `NegotiationException` ਵਿੱਚ ਨੀਤੀ ਦੇ ਹਰ ਨਤੀਜੇ ਲਈ ਇੱਕ ਸਬਕਲਾਸ ਹੈ:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, ਅਤੇ `SilentDowngrade`। ਟੈਸਟ ਸਿਰਫ਼ ਇਹ ਨਹੀਂ, ਸਗੋਂ ਕਿਸਮ ਦੀ ਜਾਂਚ ਕਰਦੇ ਹਨ
  ਕਿ ਕੁਝ ਅਸਫਲ ਹੋਇਆ ਸੀ।

### ਵਾਇਰ ਕਿਵੇਂ ਦਰਜ ਹੁੰਦੀ ਹੈ

ਦੋਵੇਂ SDK ਕਲਾਇੰਟ ਇੱਕ ਟ੍ਰਾਂਸਪੋਰਟ ਲੈਂਦੇ ਹਨ ਜੋ ਤੁਸੀਂ ਬਣਾਕੇ ਪਾਸ ਕਰਦੇ ਹੋ। ਆਧੁਨਿਕ
`McpClientTransport` ਦਾ ਇੱਕ ਤਰੀਕਾ ਹੈ, `exchange()`ਇਸ ਲਈ `RecordingTransport`
ਬੇਨਤੀ ਨੂੰ ਅਸਲ ਟ੍ਰਾਂਸਪੋਰਟ ਤੱਕ ਪਹੁੰਚਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਹਰ ਬੇਨਤੀ ਦਰਜ ਕਰਦਾ ਹੈ, ਅਤੇ
ਵਾਪਸ ਆਉਣ ਵਾਲਾ ਹਰ ਸੁਨੇਹਾ ਦਰਜ ਕਰਦਾ ਹੈ। `RecordingLegacyTransport` ਇਹ
ਪੁਰਾਤਨ ਕਲਾਇੰਟ ਦੇ `sendMessage()` ਅਤੇ `connect()` ਤਰੀਕਿਆਂ ਲਈ ਵੀ ਇਹੀ ਕਰਦਾ ਹੈ।

ਕਲਾਇੰਟ ਵੱਲੋਂ ਭੇਜਿਆ ਹਰ ਸੁਨੇਹਾ ਇਸ ਰੈਪਰ ਵਿੱਚੋਂ ਲੰਘਦਾ ਹੈ, ਇਸ ਲਈ ਭੇਜੇ ਗਏ
ਤਰੀਕਿਆਂ ਦੀ ਸੂਚੀ ਪੂਰੀ ਹੈ। ਜਦੋਂ ਕੋਈ ਟੈਸਟ ਇਹ ਪੁਸ਼ਟੀ ਕਰਦਾ ਹੈ ਕਿ ਕਲਾਇੰਟ ਨੇ ਬਿਲਕੁਲ
`server/discover`, `tools/list`, ਅਤੇ `tools/call`ਭੇਜਿਆ, ਤਾਂ ਇਹ ਸਾਬਤ ਹੁੰਦਾ ਹੈ ਕਿ ਕੋਈ
`initialize` ਨਹੀਂ ਭੇਜਿਆ ਗਿਆ। ਪੀਅਰ ਦਾ ਸਹਿਯੋਗ ਕਰਨਾ ਲਾਜ਼ਮੀ ਨਹੀਂ।

## ਹਰ ਟੈਸਟ ਕੀ ਸਾਬਤ ਕਰਦਾ ਹੈ

ਟੈਸਟਾਂ ਦੇ ਨਾਮ ਇਸ ਤਰ੍ਹਾਂ ਦਿਖਾਏ ਗਏ ਹਨ `Class.method`। ਹਰ ਕਲਾਸ Python ਦੀ ਉਸ ਕਲਾਸ ਨਾਲ ਮੇਲ ਖਾਂਦੀ ਹੈ
ਵਿੱਚ [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) ਜਿਸਦਾ ਨਾਮ ਇਸ ਨਾਲ ਖ਼ਤਮ ਹੁੰਦਾ ਹੈ
`Tests` ਦੀ ਬਜਾਏ `Test`। ਉਦਾਹਰਨ ਲਈ, `StdioCompatibilityTest` ਇਸ ਨਾਲ ਮੇਲ ਖਾਂਦੀ ਹੈ
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| ਟੈਸਟ | ਇਹ ਕੀ ਸਾਬਤ ਕਰਦਾ ਹੈ | ਨਿਯਮ |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | ਆਧੁਨਿਕ ਪੀਅਰ ਦੇ ਖ਼ਿਲਾਫ਼, ਇੱਕ ਸਖ਼ਤ ਕਲਾਇੰਟ ਇਹ ਗੱਲਬਾਤ ਕਰਦਾ ਹੈ `2026-07-28`। ਕਲਾਇੰਟ ਬਿਲਕੁਲ ਇਹ ਭੇਜਦਾ ਹੈ `server/discover`, `tools/list`, `tools/call`, ਇਸ ਲਈ ਕੋਈ `initialize`. `structuredContent` ਨਾਲ ਮੇਲ ਖਾਂਦਾ ਹੈ `outputSchema`, ਅਤੇ `requireModern()` ਸਫਲ ਹੁੰਦਾ ਹੈ। | ਦੋਵੇਂ ਯੁੱਗਾਂ ਨਾਲ ਕੰਮ ਕਰਨ ਵਾਲਾ ਕਲਾਇੰਟ "**ਕਰਨਾ ਚਾਹੀਦਾ ਹੈ** ਇਸ ਨਾਲ ਜਾਂਚ ਕਰਨੀ `server/discover` ਹੋਰ ਕੋਈ ਵੀ ਬੇਨਤੀ ਭੇਜਣ ਤੋਂ ਪਹਿਲਾਂ" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | ਇੱਕ `-32022` ਦੀ ਸੂਚੀ ਦਿੰਦਾ ਹੈ `2026-07-28` SDK ਨੂੰ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕਰਨ ਲਈ ਮਜਬੂਰ ਕਰਦਾ ਹੈ `server/discover` ਇੱਕ ਵਾਰ। ਨਤੀਜਾ ਆਧੁਨਿਕ ਹੁੰਦਾ ਹੈ, ਫਾਲਬੈਕ ਤੋਂ ਬਿਨਾਂ, ਭਾਵੇਂ ਪੁਰਾਤਨ ਮੋਡ ਦੀ ਇਜਾਜ਼ਤ ਹੋਵੇ। ਸਟੱਬ ਟ੍ਰਾਂਸਪੋਰਟ ਵਰਤਦਾ ਹੈ। | ਕਲਾਇੰਟ **ਕਰਨਾ ਚਾਹੀਦਾ ਹੈ** ਵਿੱਚੋਂ ਆਪਸੀ ਤੌਰ 'ਤੇ ਸਮਰਥਿਤ ਸੰਸਕਰਣ ਚੁਣਨਾ `supported` ਸੂਚੀ ਅਤੇ ਬੇਨਤੀ ਦੁਬਾਰਾ ਅਜ਼ਮਾਉਣੀ" ([ਸੰਸਕਰਣ ਨਿਰਧਾਰਨ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | ਇੱਕ `-32022` ਜੋ ਸਿਰਫ਼ ਇਹ ਸੂਚੀਬੱਧ ਕਰਦਾ ਹੈ `2099-01-01` ਅਪਵਾਦ ਸੁੱਟਦਾ ਹੈ `NoMutualVersion`, ਭਾਵੇਂ ਪੁਰਾਤਨ ਮੋਡ ਦੀ ਇਜਾਜ਼ਤ ਹੋਵੇ। ਸਟੱਬ ਵਰਤਦਾ ਹੈ। | ਸੰਸਕਰਣ ਨਿਰਧਾਰਨ: "ਜੇ ਕੋਈ ਅਨੁਕੂਲ ਸੰਸਕਰਣ ਮੌਜੂਦ ਨਾ ਹੋਵੇ ਤਾਂ ਵਰਤੋਂਕਾਰ ਨੂੰ ਗ਼ਲਤੀ ਦਿਖਾਓ"; stdio: "ਨਾ **ਕਰੋ** ਵੱਲ ਫਾਲਬੈਕ `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` ਅਤੇ `-32021` ਅਪਵਾਦ ਸੁੱਟਦਾ ਹੈ `ModernPeer`। ਸਟੱਬ ਵਰਤਦਾ ਹੈ। | "ਪਛਾਣੀ ਗਈ ਆਧੁਨਿਕ JSON-RPC ਗ਼ਲਤੀ ... ਇੱਕ ਆਧੁਨਿਕ ਸਰਵਰ ਦੀ ਪਛਾਣ ਕਰਦੀ ਹੈ" ([ਸੰਸਕਰਣ ਨਿਰਧਾਰਨ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`, ਅਤੇ `{}` ਸਾਰੇ ਫਾਲਬੈਕ ਕਰਦੇ ਹਨ `initialize` ਉਸ ਵੇਲੇ `2025-11-25` ਜਦੋਂ ਪੁਰਾਤਨ ਮੋਡ ਦੀ ਇਜਾਜ਼ਤ ਹੋਵੇ। ਟ੍ਰੇਸ `server/discover`, `initialize`, `notifications/initialized`, `tools/list`ਹੁੰਦੀ ਹੈ, ਅਤੇ `requireModern()` ਇਸਨੂੰ ਰੱਦ ਕਰਦਾ ਹੈ ਕਿਉਂਕਿ ਇਹ `legacy`. | ਫਾਲਬੈਕ **ਨਹੀਂ** ਕਿਸੇ ਇੱਕ ਖ਼ਾਸ ਗ਼ਲਤੀ ਕੋਡ 'ਤੇ ਨਿਰਭਰ ਹੋਣਾ ਚਾਹੀਦਾ" (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | 1-ਸਕਿੰਟ ਦੀ ਜਾਂਚ ਦੀ ਮਿਆਦ ਵਿੱਚ ਜਵਾਬ ਨਾ ਮਿਲਣ 'ਤੇ, ਇਜਾਜ਼ਤ ਹੋਣ ਦੀ ਸੂਰਤ ਵਿੱਚ ਫਾਲਬੈਕ ਹੁੰਦਾ ਹੈ। ਸਖ਼ਤ ਕਲਾਇੰਟ ਅਪਵਾਦ ਸੁੱਟਦਾ ਹੈ `DowngradeRefused` ("ਸਰਵਰ ਦੀ/1s ਵਿੱਚ ਖੋਜ ਲਈ ਕੋਈ ਜਵਾਬ ਨਹੀਂ") ਇਸ ਦੀ ਬਜਾਏ। | "ਵਾਜਬ ਸਮਾਂ-ਸੀਮਾ ਅੰਦਰ ਜਵਾਬ ਨਹੀਂ ਦਿੰਦਾ: ਸਰਵਰ ਪੁਰਾਤਨ ਹੈ" (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | ਚੁੱਪ ਜਾਂ ਕੂੜਾ ਡਾਟਾ ਦੇਣ ਵਾਲਾ ਪੀਅਰ ਅਪਵਾਦ ਸੁੱਟਦਾ ਹੈ `PeerUnavailable` 7 ਸਕਿੰਟਾਂ ਦੇ ਅੰਦਰ, ਫਾਲਬੈਕ ਤੋਂ ਬਾਅਦ ਵੀ। ਟ੍ਰੇਸ `unproven`. | ਅਭਿਆਸ: ਹਰ ਉਡੀਕ ਦੀ ਸਮਾਂ-ਸੀਮਾ ਰੱਖੋ |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | ਇੱਕ ਸਖ਼ਤ ਕਲਾਇੰਟ `legacy_peer` (`-32601` ਅਤੇ `-32000`) ਅਪਵਾਦ ਸੁੱਟਦਾ ਹੈ `DowngradeRefused` ਇਸ ਸੁਨੇਹੇ ਨਾਲ "ਸਰਵਰ/ਦੀ ਖੋਜ -32601 ਨਾਲ ਅਸਫਲ ਹੋਈ (ਤਰੀਕਾ ਨਹੀਂ ਮਿਲਿਆ)। ਪੀਅਰ 2025-11-25 ਸਰਵਰ ਹੋ ਸਕਦਾ ਹੈ, ਪਰ ਇਸ ਕਲਾਇੰਟ ਨੂੰ 2026-07-28 ਦੀ ਲੋੜ ਹੈ ਅਤੇ ਇਹ initialize ਕਰਨ ਲਈ ਫਾਲਬੈਕ ਨਹੀਂ ਕਰੇਗਾ।" ਸਿਰਫ਼ `server/discover` ਭੇਜਿਆ ਗਿਆ। | ਪੁਰਾਤਨ ਸਰਵਰ ਦੇ ਖ਼ਿਲਾਫ਼ ਆਧੁਨਿਕ ਕਲਾਇੰਟ: "stdio ਉੱਤੇ, ਕਲਾਇੰਟਾਂ ਨੂੰ **ਕਰਨਾ ਚਾਹੀਦਾ ਹੈ** ਭੇਜਣਾ `server/discover` ਤਾਂ ਜੋ ਨਿਸ਼ਚਿਤ ਤੌਰ 'ਤੇ ਅਸਫਲ ਹੋਵੇ; ਫਿਰ ਕਲਾਇੰਟ ਵਰਤੋਂਕਾਰ ਨੂੰ ਕਾਰਵਾਈਯੋਗ ਗ਼ਲਤੀ ਦਿਖਾਉਂਦਾ ਹੈ" ([ਸੰਸਕਰਣ ਨਿਰਧਾਰਨ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | ਇੱਕ ਸਧਾਰਨ ਆਧੁਨਿਕ ਕਲਾਇੰਟ, ਬਿਨਾਂ ਜਾਂਚ ਦੇ, ਭੇਜਦਾ ਹੈ `tools/call` ਨੂੰ `legacy_peer`। ਪੀਅਰ ਇਸਨੂੰ 2025 ਦੇ ਨਿਯਮਾਂ ਅਧੀਨ ਚਲਾਉਂਦਾ ਹੈ, ਅਤੇ SDK ਬਿਨਾਂ ਕਿਸੇ ਗ਼ਲਤੀ ਦੇ ਮੌਸਮ-ਅਨੁਮਾਨ ਵਾਪਸ ਕਰਦਾ ਹੈ। ਸਿਰਫ਼ `requireModern()` ਧਿਆਨ ਦਿੰਦਾ ਹੈ: "ਟ੍ਰੇਸ ਵਿੱਚ ਅਪ੍ਰਮਾਣਿਤ ਦਿਖਦਾ ਹੈ: ਬੇਨਤੀਆਂ ਦੇ ਜਵਾਬ ਮਿਲੇ, ਪਰ ਕੋਈ ਹੈਂਡਸ਼ੇਕ ਜਾਂ ਖੋਜ ਸਫਲ ਨਹੀਂ ਹੋਈ"। | "ਜਾਂਚ ਕਰਨਾ ਹਾਲੇ ਵੀ **ਸਿਫ਼ਾਰਸ਼ੀ ਹੈ**: ਕੁਝ ਪੁਰਾਤਨ ਸਰਵਰ ... ਯੁੱਗ-ਅਸਪਸ਼ਟ ਵਿਧੀ ਨੂੰ ਪ੍ਰਕਿਰਿਆ ਵਿੱਚ ਲਿਆ ਸਕਦੇ ਹਨ (ਜਿਵੇਂ `tools/call`) ਪੁਰਾਤਨ ਅਰਥ-ਵਿਵਸਥਾ ਅਧੀਨ" (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | SDK ਦਾ ਪੁਰਾਤਨ ਕਲਾਇੰਟ ਭੇਜਦਾ ਹੈ `initialize` ਅਤੇ `notifications/initialized` ਅਤੇ ਇਸਨੂੰ ਪ੍ਰਾਪਤ ਹੁੰਦਾ ਹੈ `2025-11-25`। ਤੁਹਾਨੂੰ 2025 ਵਾਲਾ ਵਰਤਾਅ ਸਿਰਫ਼ ਉਹ ਪੈਕੇਜ ਚੁਣਨ ਨਾਲ ਮਿਲਦਾ ਹੈ। `requireModern()` ਫਿਰ ਵੀ ਟ੍ਰੇਸ ਨੂੰ ਅਪ੍ਰਮਾਣਿਤ ਕਹਿ ਕੇ ਰੱਦ ਕਰਦਾ ਹੈ `legacy`. | ਅਭਿਆਸ: ਡਾਊਨਗ੍ਰੇਡ ਨੂੰ ਸਪਸ਼ਟ ਚੋਣ ਬਣਾਓ |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | ਇੱਕ ਟ੍ਰੇਸ ਜਿੱਥੇ ਦੋਵੇਂ `server/discover` ਅਤੇ `initialize` ਸਫਲ ਹੋਏ, ਇਹ ਸਾਬਤ ਕਰਦਾ ਹੈ `conflict`, ਅਤੇ `requireModern()` ਇਸਨੂੰ ਰੱਦ ਕਰਦਾ ਹੈ। | ਅਭਿਆਸ: ਲੈਬ ਦਾ ਟ੍ਰੇਸ ਗਾਰਡ |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` ਜਾਂਚ ਉੱਤੇ (`--guard-discover`) ਅਪਵਾਦ ਸੁੱਟਦਾ ਹੈ `PermissionDenied`, ਭਾਵੇਂ ਪੁਰਾਤਨ ਮੋਡ ਦੀ ਇਜਾਜ਼ਤ ਹੋਵੇ। | ਨਿਰਧਾਰਨ ਦੇ ਸ਼ਾਬਦਿਕ ਅਰਥ ਤੋਂ ਲੈਬ ਦਾ ਜਾਣ-ਬੁੱਝ ਕੇ ਕੀਤਾ ਗਿਆ ਵੱਖਰਾ ਵਰਤਾਅ; ਵੇਖੋ [ਫਾਲਬੈਕ ਕਦੋਂ ਕਰਨਾ ਹੈ, ਇਹ ਤੈਅ ਕਰੋ](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | ਟੋਕਨ ਤੋਂ ਬਿਨਾਂ, ਯੁੱਗ ਆਧੁਨਿਕ ਹੀ ਰਹਿੰਦਾ ਹੈ ਅਤੇ `get_forecast` ਹੈ `failed` ਇਸ ਸੁਨੇਹੇ ਨਾਲ "JSON-RPC ਗ਼ਲਤੀ -32010: ਇਜਾਜ਼ਤ ਨਹੀਂ: ਇਹ ਸੈੱਟ ਕਰੋ WEATHER_TOKEN". `requireModern()` ਫਿਰ ਵੀ ਸਫਲ ਹੁੰਦਾ ਹੈ। | ਅਭਿਆਸ: ਪ੍ਰਮਾਣ-ਪੱਤਰ ਠੀਕ ਕਰੋ, ਕਦੇ ਡਾਊਨਗ੍ਰੇਡ ਨਾ ਕਰੋ |
| `PermissionTest.http401And403NeverTriggerDowngrade` | ਜਾਂਚ ਉੱਤੇ HTTP 401 ਅਤੇ 403 ਅਪਵਾਦ ਸੁੱਟਦੇ ਹਨ `PermissionDenied`, ਅਤੇ ਸਿਰਫ਼ `server/discover` ਭੇਜਿਆ ਗਿਆ। SDK ਦਾ `McpHttpStatusException` ਨੂੰ ਬਰਕਰਾਰ ਰੱਖਦਾ ਹੈ `WWW-Authenticate` ਚੈਲੈਂਜ (`resource_metadata=` ਜਾਂ `insufficient_scope`). | ਅਭਿਆਸ: 401 ਅਤੇ 403 ਇਸ ਤੋਂ ਆਉਂਦੇ ਹਨ [ਅਧਿਕਾਰ-ਜਾਂਚ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), ਨਾ ਕਿ ਸੰਸਕਰਣ ਨਿਰਧਾਰਨ ਤੋਂ |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | ਇੱਕ ਖਾਲੀ 400 ਕਾਰਨ ਸਖ਼ਤ ਕਲਾਇੰਟ ਅਪਵਾਦ ਸੁੱਟਦਾ ਹੈ `DowngradeRefused`। ਜਦੋਂ ਲੈਗੇਸੀ ਦੀ ਇਜਾਜ਼ਤ ਹੁੰਦੀ ਹੈ, ਤਾਂ ਲੈਗੇਸੀ HTTP ਕਲਾਇੰਟ ਉਸੇ URL 'ਤੇ ਫ਼ਾਲਬੈਕ ਕਰਦਾ ਹੈ, ਅਤੇ `get_forecast` ਬਿਨਾਂ ਕਿਸੇ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਦੇ ਵੀ ਕੰਮ ਕਰਦਾ ਹੈ। ਇਸੇ ਕਰਕੇ ਫ਼ਾਲਬੈਕ ਚੋਣਵਾਂ ਹੈ। | " `400 Bad Request`'ਤੇ, ਕਲਾਇੰਟ **ਜ਼ਰੂਰ** ਫ਼ਾਲਬੈਕ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਜਵਾਬ ਦੀ ਬਾਡੀ ਦੀ ਜਾਂਚ ਕਰੇ"; "ਜੇ ਬਾਡੀ ਖਾਲੀ ਹੋਵੇ ਜਾਂ ਪਛਾਣਯੋਗ ਆਧੁਨਿਕ JSON-RPC ਗਲਤੀ ਨਾ ਹੋਵੇ, ਤਾਂ ਫ਼ਾਲਬੈਕ ਕਰੋ `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | ਵੈਧ `structuredContent` ਹੈ `ok` ਦੋਹਾਂ ਦੌਰਾਂ ਵਿੱਚ। | "ਸਰਵਰਾਂ ਨੂੰ **ਲਾਜ਼ਮੀ ਹੈ ਕਿ ਉਹ** ਇਸ ਸਕੀਮਾ ਅਨੁਸਾਰ ਢਾਂਚਾਬੱਧ ਨਤੀਜੇ ਦੇਣ" ([ਟੂਲਾਂ](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | ਨਾਲ `--bad-output`ਆਧੁਨਿਕ ਕਲਾਇੰਟ ਖ਼ਰਾਬ ਸਮੱਗਰੀ ਬਿਨਾਂ ਜਾਂਚੇ ਵਾਪਸ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ `Exercise` ਇਸਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ ਅਤੇ ਰਿਪੋਰਟ ਕਰਦਾ ਹੈ `failed` ("Invalid structured content: ...")। ਲੈਗੇਸੀ ਕਲਾਇੰਟ ਇਸਨੂੰ ਖ਼ੁਦ ਰੱਦ ਕਰਦਾ ਹੈ ("Tool call result validation failed")। ਖ਼ਰਾਬ ਸਮੱਗਰੀ ਵਾਇਰ 'ਤੇ ਮੌਜੂਦ ਹੈ, ਇਸ ਲਈ ਟੂਲ ਚੱਲਿਆ ਸੀ। | "ਕਲਾਇੰਟਾਂ ਨੂੰ **ਚਾਹੀਦਾ ਹੈ ਕਿ ਉਹ** ਢਾਂਚਾਬੱਧ ਨਤੀਜਿਆਂ ਦੀ ਇਸ ਸਕੀਮਾ ਅਨੁਸਾਰ ਜਾਂਚ ਕਰਨ" (ਟੂਲਾਂ ਲਈ) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | ਦੋਹਾਂ ਦੌਰਾਂ ਵਿੱਚ, `resources` ਅਤੇ `get_alerts` ਟੂਲ `unsupported`ਹਨ। ਕਨੈਕਟ ਕਰਨ ਤੋਂ ਬਾਅਦ ਭੇਜੀ ਜਾਣ ਵਾਲੀ ਇਕੱਲੀ ਬੇਨਤੀ ਹੈ `tools/list`; ਨਾ ਤਾਂ `resources/list` ਅਤੇ ਨਾ ਹੀ `tools/call` ਭੇਜਿਆ ਜਾਂਦਾ ਹੈ। | ਅਮਲੀ ਸਬਕ: ਅਸਮਰਥਿਤ ਅਤੇ ਅਸਫਲ ਲਈ ਵੱਖਰੇ ਹੱਲ ਚਾਹੀਦੇ ਹਨ; ਵੇਖੋ [ਅਸਮਰਥਿਤ ਦਾ ਮਤਲਬ ਅਸਫਲ ਨਹੀਂ](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Java ਦਾ ਟ੍ਰੇਸ ਗਾਰਡ, `../python/traces`: `before` ਵਿੱਚ ਦਿੱਤੇ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟਾਂ ਲਈ, Python ਵਾਲੇ ਨਾਲ ਸਹਿਮਤ ਹੈ `legacy` 'ਤੇ `2025-11-25`, `after` ਪਾਸ ਹੁੰਦਾ ਹੈ `requireModern()` ਬਿਨਾਂ ਕਿਸੇ `initialize`ਦੇ, ਅਤੇ `fallback` ਹੈ `legacy` ਇੱਕ `-32601` ਪ੍ਰੋਬ ਜਵਾਬ ਤੋਂ ਬਾਅਦ। | ਅਮਲੀ ਸਬਕ: ਹਰ ਭਾਸ਼ਾ ਨੂੰ ਇੱਕੋ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਦੇ ਮੁਕਾਬਲੇ ਜਾਂਚੋ |
<!-- markdownlint-enable MD013 -->

## ਦੇਖਿਆ ਗਿਆ SDK ਵਿਹਾਰ

ਇਹ 2026-12-05 ਨੂੰ Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11, ਅਤੇ Windows 'ਤੇ Python 3.13.14 ਨਾਲ ਕੀਤੇ ਟੈਸਟ ਰਨਾਂ ਤੋਂ ਮਿਲੇ ਹਨ।

- **ਆਪਣੇ ਆਪ ਫ਼ਾਲਬੈਕ ਨਹੀਂ ਹੁੰਦਾ.** ਆਧੁਨਿਕ ਕਲਾਇੰਟ ਕਦੇ ਵੀ `initialize`ਨਹੀਂ ਭੇਜਦਾ, ਅਤੇ
  ਤੁਸੀਂ ਇਸਦੀ ਵਰਜਨ-ਸੂਚੀ ਨਹੀਂ ਬਦਲ ਸਕਦੇ: `protocolVersions()` ਬਿਲਡਰ ਵਿਧੀ
  ਪੈਕੇਜ-ਪ੍ਰਾਈਵੇਟ ਹੈ (`McpClient.java` L165)ਅਤੇ ਸੂਚੀ ਦਾ ਡਿਫ਼ਾਲਟ ਹੈ
  `[2026-07-28]` (L91)। ਲੈਗੇਸੀ ਕਲਾਇੰਟ ਹਮੇਸ਼ਾ `initialize`ਭੇਜਦਾ ਹੈ।
  ਦੋਹਾਂ ਦੌਰਾਂ ਦਾ ਸਮਰਥਨ ਕਰਨ ਲਈ, ਤੁਹਾਡਾ ਕੋਡ ਕਲਾਇੰਟ ਚੁਣਦਾ ਹੈ, ਜਿਵੇਂ `Negotiator` ਕਰਦਾ ਹੈ।
- **ਆਪਣੇ ਆਪ ਪ੍ਰੋਬ ਨਹੀਂ ਹੁੰਦੀ.** ਆਧੁਨਿਕ ਕਲਾਇੰਟ ਕਾਲ ਕਰਦਾ ਹੈ `server/discover` ਸਿਰਫ਼ ਉਦੋਂ ਜਦੋਂ
  ਤੁਸੀਂ ਕਾਲ ਕਰਦੇ ਹੋ `discover()`। ਇਸ ਤੋਂ ਬਿਨਾਂ, ਕਿਸੇ ਪੁਰਾਣੇ ਪੀਅਰ ਨੂੰ ਕੀਤੀ ਕਾਲ ਸਫਲ ਹੋ ਸਕਦੀ ਹੈ
  ਚੁੱਪਚਾਪ, ਜਿਵੇਂ `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` ਦਿਖਾਉਂਦਾ ਹੈ।
- **ਗੈਰ-ਮੌਜੂਦ `resultType` ਦੇ ਬਰਾਬਰ ਮੰਨਿਆ ਜਾਂਦਾ ਹੈ `complete`.** 2025 ਦੇ ਜਵਾਬ ਵਿੱਚ
  `resultType`ਨਹੀਂ ਹੈ, ਅਤੇ ਆਧੁਨਿਕ ਕਲਾਇੰਟ ਇਸਨੂੰ ਸਵੀਕਾਰ ਕਰਦਾ ਹੈ।
  [ਪਾਠ 18 ਦੀ Java README](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  ਇਸੇ ਘਾਟ ਦਾ ਵਰਣਨ ਕਰਦੀ ਹੈ।
- **ਇੱਕ `{}` ਜਵਾਬ ਨੂੰ `DiscoverResult`.** ਵਜੋਂ ਡੀਕੋਡ ਕੀਤਾ ਜਾਂਦਾ ਹੈ। SDK ਡਿਫ਼ਾਲਟ ਮੁੱਲ ਭਰਦਾ ਹੈ
  ਅਤੇ ਚੇਤਾਵਨੀ ਲੌਗ ਕਰਦਾ ਹੈ। `Negotiator` ਕੱਚੇ ਜਵਾਬ ਵਿੱਚ
  `supportedVersions`ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ `{}` ਨੂੰ ਲੈਗੇਸੀ ਮੰਨਿਆ ਜਾਂਦਾ ਹੈ।
- **ਆਧੁਨਿਕ ਕਲਾਇੰਟ ਜਾਂਚ ਨਹੀਂ ਕਰਦਾ `outputSchema`.** `Exercise` ਜਾਂਚ ਕਰਦਾ ਹੈ
  `structuredContent` SDK ਦੇ ਆਪਣੇ `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **ਲੈਗੇਸੀ ਕਲਾਇੰਟ ਜਾਂਚ ਕਰਦਾ ਹੈ `outputSchema`** ਜਦੋਂ ਤੁਸੀਂ ਚਾਲੂ ਕਰਦੇ ਹੋ
  `enableCallToolSchemaCaching(true)`। ਫਿਰ ਇਹ ਅਪਵਾਦ ਸੁੱਟਦਾ ਹੈ
  `IllegalArgumentException` ("Tool call result validation failed")।
  ਕੈਸ਼ਿੰਗ ਚਾਲੂ ਹੋਣ 'ਤੇ, ਇਹ `tools/list` ਅੰਦਰ `initialize()`ਵੀ ਭੇਜਦਾ ਹੈ, ਇਸੇ ਕਰਕੇ
  ਫ਼ਾਲਬੈਕ ਟ੍ਰੇਸ ਦਾ ਅੰਤ ਹੁੰਦਾ ਹੈ `tools/list`.
- **`-32022` ਇੱਕ ਵਾਰ ਫਿਰ ਕੋਸ਼ਿਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ** ਕਲਾਇੰਟ ਦੇ ਵਰਜਨਾਂ ਵਿੱਚੋਂ ਪਹਿਲੇ ਵਰਜਨ ਨਾਲ, ਜਿਸ ਵਿੱਚ
  ਗਲਤੀ ਦੀ `supported` ਸੂਚੀ ਸ਼ਾਮਲ ਹੁੰਦੀ ਹੈ। ਨਹੀਂ ਤਾਂ ਕਲਾਇੰਟ ਅਪਵਾਦ ਸੁੱਟਦਾ ਹੈ
  `McpException`. `-32021` ਦੇ ਰੂਪ ਵਿੱਚ ਆਉਂਦਾ ਹੈ `McpMissingClientCapabilityException`,
  ਦਾ ਇੱਕ ਸਬਕਲਾਸ `McpException`.
- **HTTP ਗਲਤੀਆਂ ਆਪਣੇ ਵੇਰਵੇ ਕਾਇਮ ਰੱਖਦੀਆਂ ਹਨ.** `McpHttpStatusException` ਕੋਲ ਹੈ
  `statusCode()`, `headers()`ਅਤੇ `body()`, ਇਸ ਲਈ ਤੁਸੀਂ ਪੜ੍ਹ ਸਕਦੇ ਹੋ
  `WWW-Authenticate` ਚੈਲੈਂਜ ਅਤੇ ਪ੍ਰਮਾਣੀਕਰਨ ਪ੍ਰਵਾਹ ਸ਼ੁਰੂ ਕਰ ਸਕਦੇ ਹੋ।
- **ਆਧੁਨਿਕ stdio ਟ੍ਰਾਂਸਪੋਰਟ ਉਹ ਲਾਈਨਾਂ ਛੱਡ ਦਿੰਦਾ ਹੈ ਜੋ JSON-RPC ਨਹੀਂ ਹੁੰਦੀਆਂ**, ਇਸ ਲਈ
  ਕੂੜਾ-ਕਰਕਟ ਪੀਅਰ ਚੁੱਪ ਰਹਿਣ ਵਾਲੇ ਪੀਅਰ ਵਰਗਾ ਲੱਗਦਾ ਹੈ: ਪ੍ਰੋਬ ਦਾ ਅੰਤ ਹੁੰਦਾ ਹੈ
  `McpTimeoutException`.
- **stdio ਫ਼ਾਲਬੈਕ ਪੀਅਰ ਨੂੰ ਮੁੜ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ.** ਦੋਵੇਂ ਕਲਾਇੰਟ ਇੱਕੋ
  ਟ੍ਰਾਂਸਪੋਰਟ ਸਾਂਝਾ ਨਹੀਂ ਕਰਦੇ, ਇਸ ਲਈ ਲੈਗੇਸੀ ਕਲਾਇੰਟ ਨਵੀਂ ਪ੍ਰਕਿਰਿਆ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ। HTTP ਰਾਹੀਂ, ਇਹ
  URL ਮੁੜ ਵਰਤਦਾ ਹੈ।

## ਉਮੀਦ ਮੁਤਾਬਕ ਅਸਮਰਥਿਤ

ਇਹ ਉਹ ਚੀਜ਼ਾਂ ਹਨ ਜੋ Java SDK 2.2.0 ਪੇਸ਼ ਨਹੀਂ ਕਰਦਾ। ਟੈਸਟਾਂ ਵਿੱਚ ਇਹਨਾਂ ਨੂੰ
ਅਸਫਲਤਾਵਾਂ ਦੀ ਥਾਂ ਉਮੀਦ ਮੁਤਾਬਕ ਨਤੀਜੇ ਮੰਨਿਆ ਜਾਂਦਾ ਹੈ:

- **ਆਪਣੇ ਆਪ ਦੋਹਾਂ ਦੌਰਾਂ ਵਾਲਾ ਮੋਡ.** Python ਦਾ `mode="auto"` ਅਤੇ TypeScript ਦਾ
  `versionNegotiation: { mode: 'auto' }` ਦਾ Java ਵਿੱਚ ਕੋਈ ਸਮਕੱਖ ਨਹੀਂ;
  ਸਬੂਤ ਇੱਥੇ ਹੈ [ਦੇਖਿਆ ਗਿਆ SDK ਵਿਹਾਰ](#observed-sdk-behavior)। ਇਸ ਲਈ
  Python ਦੇ `test_sdk_auto_mode_downgrades_on_a_bare_401` ਦਾ Java ਵਿੱਚ ਕੋਈ
  ਸਮਕੱਖ ਨਹੀਂ: ਡਾਊਨਗ੍ਰੇਡ ਕਰਨ ਲਈ ਕੋਈ ਆਟੋ ਮੋਡ ਨਹੀਂ ਹੈ।
- **ਆਧੁਨਿਕ ਕਲਾਇੰਟ 'ਤੇ ਪ੍ਰੋਟੋਕੋਲ ਵਰਜਨ ਚੁਣਨਾ.**
- **ਆਧੁਨਿਕ ਕਲਾਇੰਟ 'ਤੇ ਆਉਟਪੁੱਟ-ਸਕੀਮਾ ਦੀ ਜਾਂਚ.** `Exercise` ਇਹ ਕਰਦਾ ਹੈ।
- **ਗੈਰ-ਮੌਜੂਦ `resultType`.** ਨੂੰ ਰੱਦ ਕਰਨਾ। ਡੀਕੋਡ ਕੀਤਾ ਨਤੀਜਾ ਇਹ ਨਹੀਂ ਦੱਸਦਾ
  ਕਿ ਫ਼ੀਲਡ ਗੈਰ-ਮੌਜੂਦ ਸੀ ਜਾਂ ਨਹੀਂ, ਇਸ ਲਈ ਟ੍ਰੇਸ ਗਾਰਡ ਹੀ ਇਕੱਲੀ ਜਾਂਚ ਹੈ।
- **ਐਕਸਟੈਂਸ਼ਨਾਂ, Tasks ਸਮੇਤ.** ਵੇਖੋ
  [ਕਾਰਡ](../../cards/java.md#tier-and-extensions).

## LangChain4j ਨਹੀਂ, ਅਧਿਕਾਰਤ SDK

ਇਹ ਟੈਸਟ ਸੂਟ ਵਰਤਦਾ ਹੈ `io.modelcontextprotocol.sdk:mcp`ਅਧਿਕਾਰਤ Java SDK, ਜੋ
'ਤੇ ਮੌਜੂਦ ਹੈ [SDK ਸੂਚੀ](https://modelcontextprotocol.io/docs/sdk)। LangChain4j
ਅਧਿਕਾਰਤ MCP SDK ਨਹੀਂ ਹੈ, ਅਤੇ LangChain4j ਦਾ ਨਮੂਨਾ 2026-07-28 ਦੀ ਅਨੁਕੂਲਤਾ ਨਹੀਂ ਦਿਖਾਉਂਦਾ।
Spring AI 2.1.0 ਅਧਿਕਾਰਤ SDK 'ਤੇ ਬਣਿਆ ਹੈ, ਪਰ ਇਹ ਲੈਗੇਸੀ ਪ੍ਰੋਟੋਕੋਲ 'ਤੇ ਹੀ ਰਹਿੰਦਾ ਹੈ, ਜਦ ਤੱਕ ਤੁਸੀਂ
ਸੈੱਟ ਨਹੀਂ ਕਰਦੇ; ਵੇਖੋ `protocol: MODERN`ਕਾਰਡ
[।](../../cards/java.md#choose-the-library).

## ਤਸਦੀਕ ਨਹੀਂ ਕੀਤੀ ਗਈ

- **ਨਮੂਨਾ CI.** ਫੋਲਡਰ ਦਰਜ ਹੈ `.github/samples.json`ਵਿੱਚ, ਅਤੇ
  `python .github/scripts/samples_ci.py --run` ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਪਾਸ ਹੋਇਆ (19 ਟੈਸਟ).
  ਇਹ ਹਾਲੇ GitHub Actions ਵਿੱਚ ਨਹੀਂ ਚੱਲਿਆ। Maven ਜੌਬ ਨੂੰ ਪੀਅਰ ਸ਼ੁਰੂ ਕਰਨ ਲਈ
  ਰਨਰ 'ਤੇ Python ਦੀ ਲੋੜ ਹੈ।
- **macOS ਅਤੇ Linux.** ਸਿਰਫ਼ Windows 'ਤੇ ਚਲਾਇਆ ਗਿਆ। ਪੀਅਰ ਅਤੇ ਟਾਈਮਆਉਟ OS 'ਤੇ
  ਨਿਰਭਰ ਨਹੀਂ ਕਰਦੇ, ਪਰ ਲੌਗ ਲਾਈਨਾਂ ਵੱਖਰੀਆਂ ਹੋ ਸਕਦੀਆਂ ਹਨ।
- **Spring AI `protocol: MODERN`.** ਇਹ ਟੈਸਟ ਸੂਟ ਸਿੱਧਾ SDK ਵਰਤਦਾ ਹੈ।
- **`-32022`, `-32020`, ਅਤੇ `-32021` ਅਸਲ ਪੀਅਰ ਤੋਂ.** ਕੋਈ ਵੀ ਸਥਿਰ ਪੀਅਰ
  ਉਹਨਾਂ ਨੂੰ ਨਹੀਂ ਭੇਜਦਾ, ਇਸ ਲਈ ਇਹ ਟੈਸਟ ਸਟੱਬ ਟ੍ਰਾਂਸਪੋਰਟ ਵਰਤਦੇ ਹਨ।
- **HTTP 5xx, 405, 3xx, ਅਤੇ HTTP ਟਾਈਮਆਉਟ.** `Negotiator` ਉਹਨਾਂ ਨੂੰ
  ਸੇਵਾ-ਬੰਦ ਹਾਲਤ (`PeerUnavailable`)ਮੰਨਦਾ ਹੈ, ਪਰ ਕੋਈ ਸਥਿਰ ਪੀਅਰ ਉਹਨਾਂ ਨੂੰ ਨਹੀਂ ਭੇਜਦਾ, ਇਸ ਲਈ ਕੋਈ ਟੈਸਟ
  ਉਹਨਾਂ ਨੂੰ ਕਵਰ ਨਹੀਂ ਕਰਦਾ।
- **ਟ੍ਰੇਸ ਵਿੱਚ ਕੂੜਾ ਲਾਈਨ.** ਆਧੁਨਿਕ stdio ਟ੍ਰਾਂਸਪੋਰਟ ਇਸਨੂੰ ਛੱਡ ਦਿੰਦਾ ਹੈ
  ਇਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿ `RecordingTransport` ਇਸਨੂੰ ਵੇਖੇ, ਇਸ ਲਈ ਟ੍ਰੇਸ ਇਸਨੂੰ ਨਹੀਂ ਦਿਖਾ ਸਕਦਾ।
- **`modern_peer.py`.** ਇਸ ਲਈ Python SDK ਦੀ ਲੋੜ ਹੈ। ਇਹ ਟੈਸਟ ਸੂਟ ਵਰਤਦਾ ਹੈ
  ਸਟੈਂਡਰਡ ਲਾਇਬ੍ਰੇਰੀ `auth_error_peer.py` ਨੂੰ ਆਧੁਨਿਕ ਪੀਅਰ ਵਜੋਂ ਟੋਕਨ ਨਾਲ, ਇਸ ਲਈ
  ਤੁਹਾਨੂੰ Python ਲਈ ਕੁਝ ਵੀ ਇੰਸਟਾਲ ਕਰਨ ਦੀ ਲੋੜ ਨਹੀਂ।
- **Python ਦੀਆਂ ਹੋਰ ਜਾਂਚਾਂ.** `RegistrationTests` Python ਸਰਵਰ ਦੀ
  `x-mcp-header` ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਜਾਂਚਦੀਆਂ ਹਨ, ਅਤੇ
  `test_fresh_captures_match_the_committed_traces` ਟ੍ਰਾਂਸਕ੍ਰਿਪਟਾਂ ਮੁੜ ਰਿਕਾਰਡ ਕਰਦੀਆਂ ਹਨ
  Python SDK ਨਾਲ। ਇਹ ਟੈਸਟ ਸੂਟ ਸਿਰਫ਼ ਕਲਾਇੰਟ ਪਾਸੇ ਦਾ ਹੈ ਅਤੇ ਇਸ ਵਿੱਚ ਦੋਵੇਂ ਨਹੀਂ ਹਨ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->