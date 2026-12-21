# Java ਮਾਈਗ੍ਰੇਸ਼ਨ ਕਾਰਡ

> ਇਹ ਪਾਠ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

2025-11-25 ਰਿਵਿਜ਼ਨ ਤੋਂ Java MCP ਪੀਅਰ ਨੂੰ
2026-07-28 'ਤੇ ਲਿਜਾਣ ਲਈ ਇਸ ਕਾਰਡ ਦੀ ਵਰਤੋਂ ਕਰੋ। ਇਹ ਸਿਰਫ਼ ਮੁੱਖ-ਵਿਸ਼ੇਸ਼ਤਾ ਸਮਾਨਤਾ ਨੂੰ ਕਵਰ ਕਰਦਾ ਹੈ ਅਤੇ ਇਸ ਵਿੱਚ ਐਕਸਟੈਂਸ਼ਨ ਅਭਿਆਸ ਨਹੀਂ ਹਨ।

## ਲਾਇਬ੍ਰੇਰੀ ਚੁਣੋ

- **ਅਧਿਕਾਰਤ SDK.** MCP Java SDK 2.2.0 ਦੀ ਵਰਤੋਂ ਕਰੋ (`io.modelcontextprotocol.sdk:mcp`).
  2026-07-28 API ਇੱਥੇ ਹੈ `io.modelcontextprotocol.modern.server` (ਐਂਟਰੀ
  ਪੁਆਇੰਟ `McpServer`) ਅਤੇ `io.modelcontextprotocol.modern.client` (ਐਂਟਰੀ ਪੁਆਇੰਟ
  `McpClient`)। ਪੁਰਾਣੇ `io.modelcontextprotocol.server` ਅਤੇ
  `io.modelcontextprotocol.client` ਪੈਕੇਜ ਬਦਲੇ ਨਹੀਂ ਹਨ ਅਤੇ ਹਾਲੇ ਵੀ
  ਪੁਰਾਣੇ ਰਿਵਿਜ਼ਨਾਂ ਨਾਲ ਸੰਚਾਰ ਕਰਦੇ ਹਨ। ਤੁਸੀਂ ਪੈਕੇਜ ਚੁਣ ਕੇ ਪ੍ਰੋਟੋਕੋਲ ਚੁਣਦੇ ਹੋ। ਵੇਖੋ
  [2.2.0 ਰਿਲੀਜ਼ ਨੋਟਸ](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  ਅਤੇ
  [ਆਧੁਨਿਕ ਸਰਵਰ ਗਾਈਡ](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** ਆਧੁਨਿਕ ਪ੍ਰੋਟੋਕੋਲ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਚੁਣੋ। ਇਸ
  ਸੈਟਿੰਗ ਤੋਂ ਬਿਨਾਂ, ਸਰਵਰ ਜਾਂ ਕਨੈਕਸ਼ਨ ਪੁਰਾਣੇ ਪ੍ਰੋਟੋਕੋਲ 'ਤੇ ਹੀ ਰਹਿੰਦਾ ਹੈ:
  - ਸਰਵਰ: `spring.ai.mcp.server.protocol=MODERN`ਵੇਖੋ
    [MCP 2026-07-28 ("ਆਧੁਨਿਕ") ਸਰਵਰ](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - ਕਲਾਇੰਟ: ਹਰ `protocol: MODERN` 'ਤੇ ਸੈੱਟ ਕਰੋ
    `spring.ai.mcp.client.streamable-http.connections.<name>` ਐਂਟਰੀ। ਵੇਖੋ
    [MCP 2026-07-28 ("ਆਧੁਨਿਕ") ਕਨੈਕਸ਼ਨ](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** ਅਧਿਕਾਰਤ MCP SDK ਨਹੀਂ ਹੈ।
  [SDK ਸੂਚੀ](https://modelcontextprotocol.io/docs/sdk) ਦਾ ਨਾਮ ਦਿੰਦੀ ਹੈ
  `modelcontextprotocol/java-sdk` Java ਲਈ। LangChain4j ਦਾ ਨਮੂਨਾ ਇਹ ਨਹੀਂ ਦਿਖਾਉਂਦਾ ਕਿ
  2026-07-28 ਦੇ ਅਨੁਕੂਲ ਹੈ।

## ਪੁਰਾਣਾ ਸਟੇਟਲੈੱਸ, ਜੁਲਾਈ ਵਾਲਾ ਸਟੇਟਲੈੱਸ ਨਹੀਂ ਹੈ

SDK ਦਾ ਪੁਰਾਣਾ ਸਟੇਟਲੈੱਸ ਸਰਵਰ (`McpStatelessSyncServer` ਦੇ ਨਾਲ
`HttpServletStatelessServerTransport`) 2025-11-25 ਅਤੇ ਇਸ ਤੋਂ ਪੁਰਾਣੇ
ਰਿਵਿਜ਼ਨਾਂ ਨਾਲ ਸੰਚਾਰ ਕਰਦਾ ਹੈ। ਇਸਨੂੰ ਸੈਸ਼ਨਾਂ ਤੋਂ ਬਿਨਾਂ ਚਲਾਉਣ ਨਾਲ ਇਹ 2026-07-28 ਸਰਵਰ ਨਹੀਂ ਬਣ ਜਾਂਦਾ।
2.2.0 ਰਿਲੀਜ਼ ਨੋਟਸ ਵਿੱਚ ਨਵਾਂ ਪ੍ਰੋਟੋਕੋਲ ਆਪਣੇ ਵੱਖਰੇ ਪੈਕੇਜ ਵਿੱਚ ਰੱਖਿਆ ਗਿਆ ਹੈ, ਤਾਂ ਜੋ
ਇਸ 'ਆਧੁਨਿਕ, ਸਟੇਟਲੈੱਸ' ਪ੍ਰੋਟੋਕੋਲ ਨੂੰ 'ਪੁਰਾਣੇ, ਸਟੇਟਲੈੱਸ'
ਲਾਗੂਕਰਨ ਤੋਂ ਵੱਖਰਾ ਦਰਸਾਇਆ ਜਾ ਸਕੇ।

## ਕੀ ਬਦਲਦਾ ਹੈ

- ਕੋਈ `initialize` ਹੈਂਡਸ਼ੇਕ ਨਹੀਂ ਹੈ। ਆਧੁਨਿਕ ਸਰਵਰ ਇਸਨੂੰ ਰੱਦ ਕਰਦਾ ਹੈ `initialize`
  ਗੈਰ-ਸਮਰਥਿਤ-ਵਰਜਨ ਗਲਤੀ ਨਾਲ। ਕਲਾਇੰਟ ਕਾਲ ਕਰਦੇ ਹਨ `server/discover`, ਜਾਂ ਸਿੱਧੀ
  ਬੇਨਤੀ ਭੇਜਦੇ ਹਨ।
- ਹਰ ਬੇਨਤੀ ਵਿੱਚ ਪ੍ਰੋਟੋਕੋਲ ਵਰਜਨ, ਕਲਾਇੰਟ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ ਅਤੇ ਕਲਾਇੰਟ ਦੀ
  ਜਾਣਕਾਰੀ ਹੁੰਦੀ ਹੈ `_meta`। ਲਿਫ਼ਾਫ਼ਾ ਨਾ ਹੋਣ 'ਤੇ Invalid Params (`-32602`)ਆਉਂਦਾ ਹੈ, ਅਤੇ
  ਗੈਰ-ਸਮਰਥਿਤ ਵਰਜਨ 'ਤੇ `-32022`.
- ਕੋਈ `Mcp-Session-Id` ਹੈਡਰ ਨਹੀਂ ਹੁੰਦਾ। ਸਥਿਤੀ ਸਰਵਰ ਵੱਲੋਂ ਜਾਰੀ ਕੀਤੇ ਹੈਂਡਲਾਂ ਵਿੱਚ ਰਹਿੰਦੀ ਹੈ
  ਜੋ ਕਾਲਰ ਨਾਲ ਬੱਝੇ ਹੁੰਦੇ ਹਨ।
- HTTP ਕਲਾਇੰਟ ਭੇਜਦੇ ਹਨ `Mcp-Method` ਅਤੇ `Mcp-Name`, ਅਤੇ ਸਰਵਰ ਉਹਨਾਂ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ
  ਬੌਡੀ ਨਾਲ ਮਿਲਾ ਕੇ (`-32020` ਅੰਤਰ ਹੋਣ 'ਤੇ).
- ਸਰਵਰ ਵੱਲੋਂ ਸ਼ੁਰੂ ਕੀਤੀਆਂ ਬੇਨਤੀਆਂ ਦੀ ਥਾਂ ਕਈ ਰਾਊਂਡਾਂ ਵਾਲੀਆਂ ਬੇਨਤੀਆਂ ਆਉਂਦੀਆਂ ਹਨ:
  ਸਰਵਰ ਨਤੀਜਾ ਵਾਪਸ ਕਰਦਾ ਹੈ, ਜਿਸ ਨਾਲ `resultType: "input_required"`ਜੁੜੇ ਹੁੰਦੇ ਹਨ। ਰੂਟਸ,
  ਸੈਂਪਲਿੰਗ ਅਤੇ ਲੌਗਿੰਗ ਨੂੰ
  [ਬਰਤਰਫ਼ ਕੀਤਾ ਗਿਆ ਹੈ](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  ਵੇਖੋ
  [ਚੇਂਜਲੌਗ](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## ਟੀਅਰ ਅਤੇ ਐਕਸਟੈਂਸ਼ਨ

SDK ਸੂਚੀ ਵਿੱਚ Java ਟੀਅਰ 2 'ਤੇ ਹੈ [SDK ਸੂਚੀ](https://modelcontextprotocol.io/docs/sdk).
ਦੇ [SDK ਟੀਅਰ ਪੰਨੇ](https://modelcontextprotocol.io/community/sdk-tiers) 'ਤੇ ਕਿਹਾ ਗਿਆ ਹੈ ਕਿ
ਟੀਅਰ 2 SDKs "ਦੀ ਸਰਗਰਮੀ ਨਾਲ ਦੇਖਭਾਲ ਕੀਤੀ ਜਾਂਦੀ ਹੈ ਅਤੇ ਉਹ ਪੂਰੀ ਵਿਸ਼ੇਸ਼ਤਾ-ਸਮਰਥਨ ਵੱਲ ਕੰਮ ਕਰ ਰਹੇ ਹਨ"। ਕੋਈ ਵੀ ਟੀਅਰ ਐਕਸਟੈਂਸ਼ਨ ਸਮਰਥਨ ਦਾ ਵਾਅਦਾ ਨਹੀਂ ਕਰਦਾ: ਉਸੇ ਪੰਨੇ 'ਤੇ ਕਿਹਾ ਗਿਆ ਹੈ ਕਿ Tasks ਵਰਗੀਆਂ ਪ੍ਰੋਟੋਕੋਲ ਐਕਸਟੈਂਸ਼ਨਾਂ "ਕਿਸੇ ਵੀ ਟੀਅਰ ਲਈ ਲਾਜ਼ਮੀ ਨਹੀਂ ਹਨ"। Java SDK
2.2.0 ਐਕਸਟੈਂਸ਼ਨ ਸਮਰਥਨ ਦਾ ਵਾਅਦਾ ਨਹੀਂ ਕਰਦਾ: ਉਸੇ ਪੰਨੇ 'ਤੇ ਕਿਹਾ ਗਿਆ ਹੈ ਕਿ Tasks ਵਰਗੀਆਂ ਪ੍ਰੋਟੋਕੋਲ ਐਕਸਟੈਂਸ਼ਨਾਂ "ਕਿਸੇ ਵੀ ਟੀਅਰ ਲਈ ਲਾਜ਼ਮੀ ਨਹੀਂ ਹਨ"। Java SDK
2.2.0 ਵਿੱਚ Tasks ਨੂੰ
ਲਈ "ਹਾਲੇ ਸਮਰਥਿਤ ਨਹੀਂ" ਵਜੋਂ ਦਰਸਾਇਆ ਗਿਆ ਹੈ
[ਸਰਵਰ](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
ਅਤੇ ਇਸ ਵਿੱਚ "ਐਕਸਟੈਂਸ਼ਨਾਂ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ Tasks ਵੀ ਸ਼ਾਮਲ ਹਨ" ਦਰਜ ਹੈ
[ਕਲਾਇੰਟ ਲਈ](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
ਇਸ ਕਾਰਡ ਦੇ ਆਧਾਰ 'ਤੇ Java ਦੇ ਐਕਸਟੈਂਸ਼ਨ ਸਮਰਥਨ ਦਾ ਦਾਅਵਾ ਨਾ ਕਰੋ।

## ਸਮਾਨਤਾ ਜਾਂਚ ਚਲਾਓ

ਦਾ Java ਪੋਰਟ
[ਸਟੇਟਲੈੱਸ ਕੋਰ ਪਾਠ](../../17-stateless-core/solution/java/README.md) ਉਹੀ
ਭਾਸ਼ਾ-ਨਿਰਪੱਖ ਟੈਸਟ ਚਲਾਉਂਦਾ ਹੈ ਜੋ Python, TypeScript ਅਤੇ C# ਹੱਲਾਂ ਵਿੱਚ ਹਨ।
Temurin JDK 25.0.5.1+2, Maven 3.9.x ਅਤੇ Python 3.13.17 ਦੀ ਵਰਤੋਂ ਕਰੋ। ਇੱਥੋਂ
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

ਉਮੀਦ ਕਰੋ:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **ਪ੍ਰੋਟੋਕੋਲ ਟੈਸਟ:** `Ran 5 tests` ਅਤੇ `OK`.
- **ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਟੈਸਟ:** `Ran 1 test` ਅਤੇ `OK`। ਟੈਸਟ ਸਾਂਝੇ ਵਾਇਰ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਦੇ ਸਾਰੇ ਨੌਂ ਕਦਮਾਂ ਨੂੰ ਮੁੜ ਚਲਾਉਂਦਾ ਹੈ
  ।

ਇਹ ਜਾਂਚਾਂ ਖੋਜ, ਹਰ-ਬੇਨਤੀ ਲਿਫ਼ਾਫ਼ੇ ਅਤੇ ਵਰਜਨ ਦੀਆਂ ਗਲਤੀਆਂ,
ਨਿਸ਼ਚਿਤ ਟੂਲ ਕ੍ਰਮ ਵਾਲੇ ਕੈਸ਼ ਸੰਕੇਤ, ਅਤੇ ਦੋ ਰੈਪਲਿਕਾਵਾਂ ਵਿੱਚ ਕਾਲਰ ਨਾਲ ਬੱਝੇ ਹੈਂਡਲ ਨੂੰ ਕਵਰ ਕਰਦੀਆਂ ਹਨ।
ਇਹ ਕਈ ਰਾਊਂਡਾਂ ਵਾਲੀਆਂ ਬੇਨਤੀਆਂ,
`subscriptions/listen`, ਸਰੋਤਾਂ ਜਾਂ ਕਿਸੇ ਵੀ ਐਕਸਟੈਂਸ਼ਨ ਨੂੰ ਕਵਰ ਨਹੀਂ ਕਰਦੀਆਂ।

## ਪੁਰਾਣੇ ਪੀਅਰ ਵਾਲਾ ਅਭਿਆਸ ਚਲਾਓ

ਇਹ [Java ਪੁਰਾਣੇ-ਪੀਅਰ ਅਭਿਆਸ](../solution/java/README.md) SDK 2.2.0 ਦੇ
ਆਧੁਨਿਕ ਅਤੇ ਪੁਰਾਣੇ ਕਲਾਇੰਟਾਂ ਨੂੰ ਉਹਨਾਂ ਹੀ ਜੰਮੇ ਹੋਏ Python ਪੀਅਰਾਂ ਨਾਲ ਜੋੜਦਾ ਹੈ ਜਿਨ੍ਹਾਂ ਨੂੰ Python ਹੱਲ ਵਰਤਦਾ ਹੈ, ਅਤੇ ਵਾਇਰ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ।
ਉਹੀ JDK ਅਤੇ Maven, ਅਤੇ Python 3.10 ਜਾਂ ਇਸ ਤੋਂ
ਨਵੇਂ ਵਰਜਨ ਦੀ ਵਰਤੋਂ ਕਰੋ `python`। ਇੱਥੋਂ
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

ਉਮੀਦ ਕਰੋ `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`। ਟੈਸਟਾਂ ਨੇ
SDK 2.2.0 ਬਾਰੇ ਇਹ ਵੇਖਿਆ:

- **ਆਪਣੇ ਆਪ ਕੋਈ ਫਾਲਬੈਕ ਨਹੀਂ ਹੁੰਦਾ.** ਆਧੁਨਿਕ ਕਲਾਇੰਟ ਕਦੇ ਵੀ ਇਹ ਨਹੀਂ ਭੇਜਦਾ
  `initialize`, ਅਤੇ ਪੁਰਾਣਾ ਕਲਾਇੰਟ ਹਮੇਸ਼ਾ ਭੇਜਦਾ ਹੈ। ਪੈਕੇਜ ਚੁਣਨਾ ਹੀ
  ਯੁੱਗ ਚੁਣਨਾ ਹੈ, ਇਸ ਲਈ ਹੱਲ ਸਿਰਫ਼ ਤੁਹਾਡੇ ਚੋਣ ਕਰਕੇ ਹੀ ਫਾਲਬੈਕ ਕਰਦਾ ਹੈ।
- **ਆਧੁਨਿਕ ਕਲਾਇੰਟ ਆਪਣੇ ਆਪ ਜਾਂਚ ਨਹੀਂ ਕਰਦਾ.** ਪਹਿਲਾਂ `discover()` ਕਾਲ ਕਰੋ।
  ਇਸ ਤੋਂ ਬਿਨਾਂ, ਇੱਕ `tools/call` 2025-11-25 ਪੀਅਰ ਨੂੰ ਬੇਨਤੀ ਬਿਨਾਂ ਕਿਸੇ ਗਲਤੀ ਦੇ ਸਫਲ ਹੋ ਜਾਂਦੀ ਹੈ,
  ਕਿਉਂਕਿ ਕਲਾਇੰਟ ਗੈਰ-ਮੌਜੂਦ `resultType` ਨੂੰ ਪੂਰਾ ਮੰਨਦਾ ਹੈ। ਸਿਰਫ਼ ਟ੍ਰੇਸ
  ਗਾਰਡ ਹੀ ਇਸਨੂੰ ਫੜਦਾ ਹੈ।
- **ਆਧੁਨਿਕ ਕਲਾਇੰਟ ਜਾਂਚ ਨਹੀਂ ਕਰਦਾ `structuredContent`** ਦੇ ਖ਼ਿਲਾਫ਼
  `outputSchema`। ਹੱਲ SDK ਦੇ
  `JsonSchemaValidator`ਨਾਲ ਜਾਂਚ ਕਰਦਾ ਹੈ। ਪੁਰਾਣਾ ਕਲਾਇੰਟ ਸਿਰਫ਼ ਉਦੋਂ ਜਾਂਚ ਕਰਦਾ ਹੈ ਜਦੋਂ ਤੁਸੀਂ ਕਾਲ ਕਰਦੇ ਹੋ
  `enableCallToolSchemaCaching(true)`.
- **HTTP 401 ਅਤੇ 403 ਇਸ ਤਰ੍ਹਾਂ ਮਿਲਦੇ ਹਨ `McpHttpStatusException`** ਸਟੇਟਸ,
  ਹੈਡਰਾਂ ਅਤੇ ਬੌਡੀ ਸਮੇਤ, ਇਸ ਲਈ `WWW-Authenticate` ਚੈਲੈਂਜ ਕਾਇਮ ਰਹਿੰਦਾ ਹੈ।
  ਹੱਲ ਕਦੇ ਵੀ `initialize` ਉਹਨਾਂ ਤੋਂ ਬਾਅਦ ਨਹੀਂ ਭੇਜਦਾ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->