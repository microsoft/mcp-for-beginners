# Java ਨਾਲ ਸਟੇਟਲੈੱਸ ਕੋਰ

> ਇਹ ਪਾਠ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ਖੋਜ, ਹਰ ਬੇਨਤੀ ਦਾ ਮੈਟਾਡਾਟਾ, ਸਪਸ਼ਟ ਹੈਂਡਲ ਅਤੇ ਰਿਪਲਿਕਾਵਾਂ ਵਿਚਕਾਰ
ਅਧਿਕਾਰਕ MCP Java SDK ਨਾਲ ਅਧਿਕਾਰਕਰਨ ਸਿੱਖੋ।
[ਪਾਠ ਅਤੇ ਸਿਰਫ਼ ਲੋਕਲ ਪਛਾਣ ਬਾਰੇ ਚੇਤਾਵਨੀ](../../README.md) HTTP
ਮੋਡ ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ।

ਇਹ ਪੋਰਟ ਸਿਰਫ਼ SDK ਦਾ ਆਧੁਨਿਕ API ਵਰਤਦਾ ਹੈ, `io.modelcontextprotocol.modern`। ਇਹ
ਪੁਰਾਣੇ `io.modelcontextprotocol.server` ਅਤੇ
`io.modelcontextprotocol.client` ਪੈਕੇਜ ਜਾਂ Spring ਨਹੀਂ ਵਰਤਦਾ। ਇਹ Python,
TypeScript ਅਤੇ C# ਹੱਲਾਂ ਵਾਂਗ ਵਰਤਾਅ ਕਰਦਾ ਹੈ ਅਤੇ ਉਹੀ ਭਾਸ਼ਾ-ਨਿਰਪੱਖ ਟੈਸਟ ਪਾਸ ਕਰਦਾ ਹੈ।

## ਲੋੜੀਂਦੀਆਂ ਚੀਜ਼ਾਂ ਅਤੇ ਸੈੱਟਅੱਪ

ਸਟੈਂਡਰਡ-ਲਾਇਬ੍ਰੇਰੀ ਟੈਸਟ ਰਨਰਾਂ ਲਈ Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x ਅਤੇ Python 3.13.17 ਵਰਤੋ।
ਇਸ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ:

```powershell
mvn -B -ntp clean verify
```

ਇਹ ਕੰਪਾਇਲ ਕਰਦਾ ਹੈ `--release 25`, ਤਿੰਨ JUnit ਟੈਸਟ ਚਲਾਉਂਦਾ ਹੈ ਅਤੇ ਦੋ
ਚਲਾਉਣਯੋਗ JAR ਬਣਾਉਂਦਾ ਹੈ: `target\server.jar` ਅਤੇ `target\client.jar`। ਕੰਪਾਇਲੇਸ਼ਨ
ਚੇਤਾਵਨੀਆਂ ਨੂੰ ਗਲਤੀਆਂ ਮੰਨਦੀ ਹੈ।

ਨਿਰਧਾਰਤ ਵਰਜਨ ਇਹ ਹਨ:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` ਅਤੇ Jackson 3 JSON
  ਮੈਪਰ).
- `tomcat-embed-core` 11.0.29, ਉਹ ਸਰਵਲੈਟ ਕੰਟੇਨਰ ਜੋ SDK ਦਾ
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20, ਜੋ stderr 'ਤੇ ਲੌਗ ਕਰਦਾ ਹੈ ਤਾਂ ਜੋ STDIO ਸਾਫ਼ ਰਹੇ।
- JUnit 6.1.3।

SDK ਆਪਣੇ ਨਾਲ `reactor-core` 3.9.0-RC1 ਲਿਆਉਂਦਾ ਹੈ, ਜੋ ਉਹ ਵਰਜਨ ਹੈ
`mcp-core` ਜਿਸ ਨੂੰ 2.2.0 ਘੋਸ਼ਿਤ ਕਰਦਾ ਹੈ। ਇਹ ਨਮੂਨਾ ਇਸਨੂੰ ਓਵਰਰਾਈਡ ਨਹੀਂ ਕਰਦਾ।

ਸਰੋਤ ਫ਼ਾਈਲਾਂ ਇੱਥੇ ਹਨ `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` ਵਿੱਚ ਦੋ ਟੂਲ ਅਤੇ ਸਾਂਝਾ ਬਾਸਕਟ ਸਟੋਰ ਹੈ:
  ਕਾਲਰ ਨਾਲ ਬੱਝੇ ਸਰਵਰ-ਜਾਰੀ ਹੈਂਡਲ, 300 ਸਕਿੰਟ ਦੀ ਮਿਆਦ ਅਤੇ
  100 ਬਾਸਕਟਾਂ ਦੀ ਹੱਦ।
- `StatelessServer.java` STDIO 'ਤੇ ਇੱਕ SDK `McpServer` ਚਲਾਉਂਦਾ ਹੈ, ਜਾਂ `--http`
  ਗੇਟਵੇ ਦੇ ਪਿੱਛੇ ਦੋ Tomcat ਰਿਪਲਿਕਾਵਾਂ ਚਲਾਉਂਦਾ ਹੈ।
- `LocalBoundary.java` Origin, Host ਅਤੇ
  ਟੋਕਨ ਦੀ ਜਾਂਚ ਕਰਨ ਵਾਲਾ ਸਰਵਲੈਟ ਫ਼ਿਲਟਰ ਹੈ। ਇਹ ਟ੍ਰਾਂਸਪੋਰਟ
  ਸੰਦਰਭ ਰਾਹੀਂ ਕਾਲਰ ਨੂੰ SDK ਤੱਕ ਪਹੁੰਚਾਉਂਦਾ ਹੈ।
- `Gateway.java` ਇੱਕ ਰਾਊਂਡ-ਰੌਬਿਨ HTTP ਗੇਟਵੇ ਹੈ ਜੋ `X-Replica` ਹੈਡਰ
  ਹਰ ਜਵਾਬ ਵਿੱਚ ਜੋੜਦਾ ਹੈ।
- `StatelessClient.java` SDK ਕਲਾਇੰਟ ਹੈ: ਖੋਜ, ਅਸਮਰਥਿਤ ਵਰਜਨ ਦੀ
  ਜਾਂਚ, ਕੈਸ਼ ਸੰਕੇਤ ਅਤੇ ਇੱਕ ਹੈਂਡਲ ਜੋ ਦੂਜੀ ਰਿਪਲਿਕਾ 'ਤੇ ਵੀ ਜਾਰੀ ਰਹਿੰਦਾ ਹੈ।

## ਚਲਾਓ

```powershell
java -jar target\client.jar
```

ਕਲਾਇੰਟ `target\server.jar` ਨੂੰ STDIO ਰਾਹੀਂ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ ਅਤੇ ਇਹ ਪ੍ਰਿੰਟ ਕਰਦਾ ਹੈ:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

ਕਲਾਇੰਟ ਰਿਵਿਜ਼ਨ ਨਿਰਧਾਰਤ ਕਰਦਾ ਹੈ ਅਤੇ ਅਸਲ ਖੋਜ ਕਰਦਾ ਹੈ, ਬਿਨਾਂ ਕਿਸੇ ਪੁਰਾਣੇ
ਫਾਲਬੈਕ ਦੇ।

HTTP ਲਈ, ਇਹ ਸਰਵਰ ਚੱਲਦਾ ਰਹਿਣ ਦਿਓ:

```powershell
java -jar target\server.jar --http
```

ਇਹ ਪ੍ਰਿੰਟ ਕਰਦਾ ਹੈ `{"url":"http://127.0.0.1:8017/mcp"}`। ਵਰਤੋ `--port 0` ਚੁਣਨ ਲਈ
ਖਾਲੀ ਪੋਰਟ। ਕਿਸੇ ਹੋਰ ਟਰਮੀਨਲ ਵਿੱਚ:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

ਉਮੀਦ ਕਰੋ `Created on A; continued on B` (ਜਾਂ `B` ਫਿਰ `A`) ਅਤੇ
`Documents: guide`। Ctrl+C ਨਾਲ ਸਰਵਰ ਬੰਦ ਕਰੋ।

## ਪੁਸ਼ਟੀ ਕਰੋ

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
$inspector = "@modelcontextprotocol/inspector@2.18.0"
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/list java -jar target\server.jar
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/call --tool-name create_basket java -jar target\server.jar
```

ਉਮੀਦ ਕਰੋ:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **ਪ੍ਰੋਟੋਕੋਲ ਟੈਸਟ:** ਪੰਜ ਟੈਸਟ ਪਾਸ ਹੋਏ।
- **ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਟੈਸਟ:** ਇੱਕ ਟੈਸਟ ਜੋ
  ਸਾਂਝੇ ਵਾਇਰ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਦੇ ਸਾਰੇ ਨੌਂ ਕਦਮ ਦੁਹਰਾਉਂਦਾ ਹੈ।
- **ਇੰਸਪੈਕਟਰ:** ਤਰਤੀਬ ਅਨੁਸਾਰ ਸੂਚੀਬੱਧ ਦੋ ਟੂਲ: `create_basket` ਫਿਰ
  `add_document`.

ਟੈਸਟ ਆਪਣੇ ਸਰਵਰ ਖੁਦ ਸ਼ੁਰੂ ਅਤੇ ਬੰਦ ਕਰਦੇ ਹਨ। API ਦੇ ਸਰੋਤ ਅਤੇ ਸਬੂਤ ਦੀਆਂ
ਹੱਦਾਂ [ਪਾਠ](../../README.md#inspector-and-source-provenance).

## ਇੱਥੇ Java SDK ਕੀ ਕਰਦਾ ਹੈ ਅਤੇ ਕੀ ਨਹੀਂ

SDK ਪ੍ਰੋਟੋਕੋਲ ਦੇ ਮੁੱਖ ਹਿੱਸੇ ਸੰਭਾਲਦਾ ਹੈ। ਇਹ ਨਮੂਨਾ ਇਨ੍ਹਾਂ ਲਈ ਇਸ 'ਤੇ ਨਿਰਭਰ ਕਰਦਾ ਹੈ:

- `server/discover` ਅਤੇ ਹਰ ਬੇਨਤੀ ਦਾ `_meta` ਐਨਵਲਪ। ਜਿਸ ਬੇਨਤੀ ਵਿੱਚ
  `_meta` ਨਹੀਂ ਹੁੰਦਾ, ਉਸ ਨੂੰ Invalid Params (`-32602`)ਮਿਲਦਾ ਹੈ। ਅਸਮਰਥਿਤ ਵਰਜਨ ਲਈ
  `-32022`ਮਿਲਦਾ ਹੈ, ਜਿਸ ਵਿੱਚ ਸਮਰਥਿਤ ਵਰਜਨ ਸੂਚੀਬੱਧ ਹੁੰਦੇ ਹਨ `data.supported`.
- ਕੈਸ਼ ਸੰਕੇਤ। `ToolsFeature.ofSync` ਮੂਲ ਰੂਪ ਵਿੱਚ `tools/list` ਨੂੰ `ttlMs=0` ਅਤੇ
  `cacheScope=private`। ਰਿਪੋਜ਼ਟਰੀ ਟੂਲਾਂ ਨੂੰ ਨਿਸ਼ਚਿਤ ਕ੍ਰਮ ਵਿੱਚ ਵਾਪਸ ਕਰਦੀ ਹੈ।
- ਜਾਂਚਣਾ ਕਿ `Mcp-Method` ਅਤੇ `Mcp-Name` ਹੈਡਰ ਬਾਡੀ ਨਾਲ ਮੇਲ ਖਾਂਦੇ ਹਨ, ਅਤੇ
  `-32020` ਮੇਲ ਨਾ ਹੋਣ 'ਤੇ।
- ਹਰ ਟੂਲ ਦੀ ਇਨਪੁੱਟ
  ਅਤੇ ਆਉਟਪੁੱਟ ਸਕੀਮਾਵਾਂ ਦੇ ਮੁਕਾਬਲੇ ਟੂਲ ਆਰਗੂਮੈਂਟਾਂ ਅਤੇ ਸੰਰਚਿਤ ਨਤੀਜਿਆਂ ਦੀ ਪੁਸ਼ਟੀ ਕਰਨਾ।
- ਰਾਹੀਂ Host ਹੈਡਰ ਦੀਆਂ ਜਾਂਚਾਂ `DefaultServerTransportSecurityValidator`.
- HTTP ਉੱਤੇ ਕੋਈ ਸੈਸ਼ਨ ਹੈਡਰ ਨਹੀਂ। ਹਰ ਬੇਨਤੀ ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਸੰਭਾਲੀ ਜਾਂਦੀ ਹੈ, ਇਸ ਲਈ
  ਗੇਟਵੇ ਇਸਨੂੰ ਕਿਸੇ ਵੀ ਰਿਪਲਿਕਾ ਵੱਲ ਭੇਜ ਸਕਦਾ ਹੈ।

ਨਮੂਨਾ ਕੁਝ ਚੀਜ਼ਾਂ ਖੁਦ ਜੋੜਦਾ ਹੈ ਅਤੇ ਕੁਝ ਹਿੱਸੇ ਲਾਗੂ ਨਹੀਂ ਕੀਤੇ ਗਏ:

- **Origin ਦੀ ਪੁਸ਼ਟੀ.** ਪਾਠ ਸਿਰਫ਼ `http` Origin ਸਵੀਕਾਰ ਕਰਦਾ ਹੈ
  `localhost` ਜਾਂ `127.0.0.1`; ਖਾਲੀ ਅਤੇ ਗੈਰ-ਲੂਪਬੈਕ Origin ਨੂੰ 403 ਮਿਲਦਾ ਹੈ।
- **ਕਾਲਰ ਦੀ ਪਛਾਣ.** ਬੇਅਰਰ-ਟੋਕਨ ਤੋਂ ਕਾਲਰ ਤੱਕ ਮੈਪਿੰਗ ਨਮੂਨੇ ਦਾ ਕੋਡ ਹੈ ਅਤੇ
  ਸਿਰਫ਼ ਦੋ ਦਸਤਾਵੇਜ਼ੀ ਲੋਕਲ ਸਿਖਲਾਈ ਟੋਕਨ ਸਵੀਕਾਰ ਕਰਦਾ ਹੈ। SDK ਉਹ
  `contextExtractor` ਹੁੱਕ ਦਿੰਦਾ ਹੈ ਜੋ ਕਾਲਰ ਨੂੰ ਟੂਲਾਂ ਤੱਕ ਪਹੁੰਚਾਉਂਦਾ ਹੈ। STDIO ਉੱਤੇ
  ਕੋਈ ਹੈਡਰ ਨਹੀਂ ਹੁੰਦੇ, ਇਸ ਲਈ ਕਾਲਰ `local-process`.
- **ਅਸਮਰਥਿਤ ਵਰਜਨ ਦੀ ਜਾਂਚ.** SDK ਕਲਾਇੰਟ ਹਮੇਸ਼ਾ ਆਪਣਾ ਪ੍ਰੋਟੋਕੋਲ
  ਵਰਜਨ ਭੇਜਦਾ ਹੈ। ਕਲਾਇੰਟ `1900-01-01` ਬੇਨਤੀ ਐਨਵਲਪ ਹੱਥੀਂ ਬਣਾਉਂਦਾ ਹੈ ਅਤੇ
  ਇਸਨੂੰ SDK ਟ੍ਰਾਂਸਪੋਰਟ ਦੇ `exchange` ਤਰੀਕੇ ਰਾਹੀਂ ਭੇਜਦਾ ਹੈ।
- **ਰਿਪਲਿਕਾਵਾਂ ਅਤੇ ਗੇਟਵੇ.** ਦੋਵੇਂ ਰਿਪਲਿਕਾਵਾਂ ਇੱਕ JVM ਵਿੱਚ ਚੱਲਦੀਆਂ ਹਨ ਅਤੇ ਬਾਸਕਟ
  ਸਟੋਰ ਅਤੇ ਬਹੁ-ਰਾਊਂਡ-ਟ੍ਰਿਪ ਬੇਨਤੀ ਦੀ ਸਥਿਤੀ ਨੂੰ ਸੀਲ ਕਰਨ ਵਾਲੀ ਕੁੰਜੀ ਸਾਂਝੀ ਕਰਦੀਆਂ ਹਨ। ਵੱਖਰੀਆਂ
  ਪ੍ਰਕਿਰਿਆਵਾਂ ਦੇ ਸਮੂਹ ਲਈ ਡਾਟਾਬੇਸ ਅਤੇ ਸੰਰਚਿਤ ਸਾਂਝੀ ਕੁੰਜੀ ਦੀ ਲੋੜ ਹੋਵੇਗੀ।
  ਗੇਟਵੇ ਨਮੂਨੇ ਦਾ ਕੋਡ ਹੈ, SDK ਦਾ ਹਿੱਸਾ ਨਹੀਂ।
- **ਜਿਸਦੀ ਜਾਂਚ ਨਹੀਂ ਕੀਤੀ ਗਈ.** ਬਹੁ-ਰਾਊਂਡ-ਟ੍ਰਿਪ ਬੇਨਤੀਆਂ (`input_required`),
  `subscriptions/listen`, ਅਤੇ ਸਰੋਤ SDK ਵੱਲੋਂ ਸਮਰਥਿਤ ਹਨ ਪਰ ਇਸ ਪਾਠ
  ਵਿੱਚ ਵਰਤੇ ਨਹੀਂ ਗਏ, ਇਸ ਲਈ ਟੈਸਟ ਉਨ੍ਹਾਂ ਦੀ ਜਾਂਚ ਨਹੀਂ ਕਰਦੇ।
- **ਸਮਰਥਿਤ ਨਹੀਂ.** Java SDK 2.2.0 Tasks ਐਕਸਟੈਂਸ਼ਨ ਦਾ ਸਮਰਥਨ ਨਹੀਂ ਕਰਦਾ
  ([ਸਰਵਰ](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [ਕਲਾਇੰਟ](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  ਇਹ ਨਮੂਨਾ ਐਕਸਟੈਂਸ਼ਨ ਸਮਰਥਨ ਦਾ ਕੋਈ ਦਾਅਵਾ ਨਹੀਂ ਕਰਦਾ।
- **API ਦੀ ਸਥਿਰਤਾ.** 3.0 ਤੱਕ ਛੋਟੀਆਂ ਰਿਲੀਜ਼ਾਂ ਵਿੱਚ ਆਧੁਨਿਕ API ਬਦਲ ਸਕਦਾ ਹੈ।
- **ਅਸਥਾਈ ਡਾਇਰੈਕਟਰੀਆਂ.** Tomcat ਹੇਠਾਂ ਖਾਲੀ ਅਸਥਾਈ ਡਾਇਰੈਕਟਰੀਆਂ ਬਣਾਉਂਦਾ ਹੈ
  `%TEMP%\mcp-for-beginners-17-java`। ਚਲਾਉਣ ਤੋਂ ਬਾਅਦ ਤੁਸੀਂ ਉਨ੍ਹਾਂ ਨੂੰ ਮਿਟਾ ਸਕਦੇ ਹੋ।

## ਮਾਈਗ੍ਰੇਸ਼ਨ ਵਿੱਚ ਫ਼ਰਕ

ਇਹ 2025-11-25 ਰਿਵਿਜ਼ਨ ਲਈ ਲਿਖੇ Java ਸਰਵਰ ਤੋਂ ਹੋਏ ਬਦਲਾਅ ਹਨ।
ਸਰੋਤ:
[Java SDK 2.2.0 ਰਿਲੀਜ਼ ਨੋਟਸ](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP ਸਰਵਰ (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP ਕਲਾਇੰਟ (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
ਅਤੇ [ਸਪੈਸੀਫਿਕੇਸ਼ਨ ਚੇਂਜਲੌਗ](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
2.x ਲੜੀ ਦੇ ਅੰਦਰ API ਬਦਲਾਵਾਂ ਲਈ ਵੇਖੋ
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **API ਦੀ ਚੋਣ.** 2025-11-25 ਦੇ ਦੌਰ ਦਾ ਸਰਵਰ ਪੁਰਾਣਾ
  `io.modelcontextprotocol.server.McpServer`ਵਰਤਦਾ ਹੈ। ਇਹ ਸਰਵਰ
  `io.modelcontextprotocol.modern.server.McpServer`ਵਰਤਦਾ ਹੈ। ਤੁਸੀਂ ਪ੍ਰੋਟੋਕੋਲ ਦੀ ਚੋਣ
  ਪੈਕੇਜ ਚੁਣ ਕੇ ਕਰਦੇ ਹੋ; ਕੁਝ ਵੀ ਆਪਣੇ ਆਪ ਨਹੀਂ ਬਦਲਦਾ।
- **ਹੈਂਡਸ਼ੇਕ.** ਅਤੇ `initialize` ਦਾ `notifications/initialized` ਅਦਾਨ-ਪ੍ਰਦਾਨ
  ਖਤਮ ਹੋ ਗਿਆ ਹੈ। ਆਧੁਨਿਕ ਸਰਵਰ `initialize` ਨੂੰ ਅਸਮਰਥਿਤ-ਵਰਜਨ
  ਗਲਤੀ ਨਾਲ ਰੱਦ ਕਰਦਾ ਹੈ। ਕਲਾਇੰਟ ਕਾਲ ਕਰਦੇ ਹਨ `server/discover`, ਜਾਂ ਸਿੱਧੀ ਬੇਨਤੀ ਭੇਜਦੇ ਹਨ।
- **ਸਮਰੱਥਾਵਾਂ ਅਤੇ ਵਰਜਨ.** ਇਹ ਹਰ ਕਨੈਕਸ਼ਨ ਲਈ ਇੱਕ ਵਾਰ ਨੈਗੋਸ਼ੀਏਟ ਕੀਤੇ ਜਾਂਦੇ ਸਨ। ਹੁਣ
  ਹਰ ਬੇਨਤੀ ਵਿੱਚ ਇਹ `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`ਰਾਹੀਂ ਹੁੰਦੇ ਹਨ, ਅਤੇ
  `clientInfo`).
- **ਸੈਸ਼ਨ.** ਕੋਈ `Mcp-Session-Id` ਹੈਡਰ ਨਹੀਂ ਅਤੇ ਸੈਸ਼ਨ-ਪੱਧਰ ਦੀ ਕੋਈ ਸਥਿਤੀ ਨਹੀਂ।
  ਸਰਵਰ ਕੋਈ ਸੈਸ਼ਨ ਹੈਡਰ ਨਹੀਂ ਭੇਜਦਾ। ਸਥਿਤੀ ਕਾਲਰ ਨਾਲ ਬੱਝੇ ਸਰਵਰ-ਜਾਰੀ ਹੈਂਡਲਾਂ ਵਿੱਚ ਰਹਿੰਦੀ ਹੈ।
  ।
- **HTTP ਹੈਡਰ.** ਕਲਾਇੰਟ ਭੇਜਦੇ ਹਨ `Mcp-Method` ਅਤੇ `Mcp-Name`, ਅਤੇ ਸਰਵਰ
  ਇਨ੍ਹਾਂ ਦੀ ਬਾਡੀ ਨਾਲ ਤੁਲਨਾ ਕਰਕੇ ਜਾਂਚ ਕਰਦਾ ਹੈ।
- **ਕੈਟਾਲੌਗ.** ਸਰਵਰ 'ਤੇ ਰਜਿਸਟਰ ਕੀਤੀਆਂ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਦੀ ਥਾਂ
  ਉਹ ਰਿਪੋਜ਼ਟਰੀਆਂ ਆਉਂਦੀਆਂ ਹਨ ਜੋ ਤੁਸੀਂ ਲਾਗੂ ਕਰਦੇ ਹੋ, ਜਿਵੇਂ `McpSyncToolRepository`, ਕੈਸ਼
  ਸੰਕੇਤਾਂ ਸਮੇਤ।
- **ਸਰਵਰ ਤੋਂ ਕਲਾਇੰਟ ਤੱਕ ਦੀਆਂ ਬੇਨਤੀਆਂ.** ਸੈਂਪਲਿੰਗ, ਐਲੀਸੀਟੇਸ਼ਨ, ਰੂਟਸ ਅਤੇ ਪਿੰਗ ਦੀ ਥਾਂ
  ਨਤੀਜੇ ਆਉਂਦੇ ਹਨ। `input_required` ਰੂਟਸ, ਸੈਂਪਲਿੰਗ ਅਤੇ ਲੌਗਿੰਗ ਨੂੰ
  ਪੁਰਾਣਾ ਕਰਾਰ ਦਿੱਤਾ ਗਿਆ ਹੈ।

ਪੁਰਾਣਾ ਸਟੇਟਲੈੱਸ ਵਿਕਲਪ (`McpStatelessSyncServer` ਦੇ ਨਾਲ
`HttpServletStatelessServerTransport`) 2026-07-28 ਪ੍ਰੋਟੋਕੋਲ ਨਹੀਂ ਹੈ। ਇਹ ਹਾਲੇ ਵੀ
2025-11-25 ਅਤੇ ਇਸ ਤੋਂ ਪੁਰਾਣੇ ਰਿਵਿਜ਼ਨਾਂ ਨਾਲ ਗੱਲ ਕਰਦਾ ਹੈ। 2.2.0 ਰਿਲੀਜ਼ ਨੋਟਸ ਕਹਿੰਦੇ ਹਨ ਕਿ ਆਧੁਨਿਕ
ਪੈਕੇਜ ਇਸ ਲਈ ਹੈ "ਤਾਂ ਜੋ ਇਸ 'ਆਧੁਨਿਕ, ਸਟੇਟਲੈੱਸ' ਪ੍ਰੋਟੋਕੋਲ ਨੂੰ
'ਪੁਰਾਣੇ, ਸਟੇਟਲੈੱਸ' ਲਾਗੂਕਰਨ ਤੋਂ ਵੱਖਰਾ ਕੀਤਾ ਜਾ ਸਕੇ"। ਜੇ ਤੁਸੀਂ Spring AI 2.1.0 ਵਰਤਦੇ ਹੋ, ਤਾਂ
`MODERN` ਮੋਡ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਚੁਣੋ; ਪੁਰਾਣਾ ਮੂਲ ਵਿਕਲਪ ਸਰਵਰ ਨੂੰ ਇਸ ਦੇ ਅਨੁਕੂਲ ਨਹੀਂ ਬਣਾਉਂਦਾ
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->