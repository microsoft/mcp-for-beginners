# ਬੇਸਿਕ ਕੈਲਕੁਲੇਟਰ MCP ਸੇਵਾ

> [!NOTE]
> ਇਹ ਪਾਠ ਇਸ ਨੂੰ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> ਇਹ Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK 2.2.0 ਅਤੇ Java 25 LTS ਵਰਤਦਾ ਹੈ।
> ਇਹ `MODERN` ਟ੍ਰਾਂਸਪੋਰਟ ਸੁਤੰਤਰ POST ਬੇਨਤੀਆਂ ਨੂੰ ਇੱਥੇ ਸੇਵਾ ਦਿੰਦਾ ਹੈ `/mcp`.

ਇਹ ਸੇਵਾ Model Context Protocol ਰਾਹੀਂ ਬੇਸਿਕ ਕੈਲਕੁਲੇਟਰ ਕਾਰਵਾਈਆਂ ਪ੍ਰਦਾਨ ਕਰਦੀ ਹੈ (MCP) WebFlux Streamable HTTP ਟ੍ਰਾਂਸਪੋਰਟ ਨਾਲ Spring Boot ਵਰਤ ਕੇ। ਇਹ MCP ਲਾਗੂਕਰਨ ਸਿੱਖ ਰਹੇ ਨਵੇਂ ਸਿਖਿਆਰਥੀਆਂ ਲਈ ਇੱਕ ਸਧਾਰਨ ਉਦਾਹਰਨ ਵਜੋਂ ਬਣਾਈ ਗਈ ਹੈ।

## ਤੁਸੀਂ ਕੀ ਸਿੱਖੋਗੇ

ਇੱਕ ਸਥਾਨਕ HTTP ਸਰਵਰ ਬਣਾਓ ਅਤੇ ਇਸ ਦੇ ਕੈਲਕੁਲੇਟਰ ਟੂਲ ਲੱਭੋ ਜਾਂ ਚਲਾਓ।

ਹੋਰ ਜਾਣਕਾਰੀ ਲਈ, ਵੇਖੋ [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) ਹਵਾਲਾ ਦਸਤਾਵੇਜ਼।


## ਸੇਵਾ ਵਰਤੋ

ਸੇਵਾ MCP ਪ੍ਰੋਟੋਕੋਲ ਰਾਹੀਂ ਹੇਠ ਲਿਖੇ ਟੂਲ ਉਪਲਬਧ ਕਰਵਾਉਂਦੀ ਹੈ:

- `add(a, b)`: ਦੋ ਸੰਖਿਆਵਾਂ ਨੂੰ ਜੋੜੋ
- `subtract(a, b)`: ਪਹਿਲੀ ਸੰਖਿਆ ਵਿੱਚੋਂ ਦੂਜੀ ਸੰਖਿਆ ਘਟਾਓ
- `multiply(a, b)`: ਦੋ ਸੰਖਿਆਵਾਂ ਦਾ ਗੁਣਾ ਕਰੋ
- `divide(a, b)`: ਪਹਿਲੀ ਸੰਖਿਆ ਨੂੰ ਦੂਜੀ ਨਾਲ ਭਾਗ ਕਰੋ (ਜ਼ੀਰੋ ਦੀ ਜਾਂਚ ਸਮੇਤ)
- `power(base, exponent)`: ਕਿਸੇ ਸੰਖਿਆ ਦੀ ਘਾਤ ਕੱਢੋ
- `squareRoot(number)`: ਵਰਗਮੂਲ ਕੱਢੋ (ਰਿਣਾਤਮਕ ਸੰਖਿਆ ਦੀ ਜਾਂਚ ਸਮੇਤ)
- `modulus(a, b)`: ਭਾਗ ਕਰਨ 'ਤੇ ਬਾਕੀ ਕੱਢੋ
- `absolute(number)`: ਨਿਰਪੇਖ ਮੁੱਲ ਕੱਢੋ
- `help()`: ਉਪਲਬਧ ਕੈਲਕੁਲੇਟਰ ਕਾਰਵਾਈਆਂ ਦੀ ਸੂਚੀ ਦਿਖਾਓ

## ਪੂਰਵ-ਲੋੜਾਂ

- Java 25 LTS (JDK), ਉਦਾਹਰਨ ਵਜੋਂ [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2)। ਸ਼ਾਮਲ Maven wrapper, Maven 3.9.16 ਡਾਊਨਲੋਡ ਕਰਦਾ ਹੈ।
- [Node.js 26.14.0 LTS](https://nodejs.org/) ਨੂੰ `npx`, ਸਰਵਰ ਦੀ ਜਾਂਚ ਕਰਨ ਲਈ
  MCP Inspector ਨਾਲ।

ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਕਮਾਂਡਾਂ ਇਸ ਡਾਇਰੈਕਟਰੀ ਤੋਂ ਚਲਾਓ।

## ਨਿਰਭਰਤਾਵਾਂ

ਇਸ ਪ੍ਰੋਜੈਕਟ ਲਈ ਹੇਠ ਲਿਖੀਆਂ ਮੁੱਖ ਨਿਰਭਰਤਾਵਾਂ ਲੋੜੀਂਦੀਆਂ ਹਨ:

```xml
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>2.1.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>
```

ਟ੍ਰਾਂਸਪੋਰਟ ਦੀ ਚੋਣ `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

ਸਰਵਰ ਇਸ ਪਤੇ 'ਤੇ ਬਾਈਂਡ ਹੁੰਦਾ ਹੈ `127.0.0.1`। ਇਸ ਦਾ SDK ਹੈਡਰ ਵੈਲੀਡੇਟਰ ਸਿਰਫ਼ ਲੂਪਬੈਕ
Host ਅਤੇ Origin ਮੁੱਲਾਂ ਦੀ ਇਜਾਜ਼ਤ ਦਿੰਦਾ ਹੈ। ਇਸ ਨੂੰ ਸੈਸ਼ਨ ਜਾਂ ਸ਼ੁਰੂਆਤੀਕਰਨ
ਹੈਂਡਸ਼ੇਕ ਦੀ ਲੋੜ ਨਹੀਂ: ਹਰ ਬੇਨਤੀ ਆਪਣਾ ਵਰਜਨ ਅਤੇ ਸਮਰੱਥਾਵਾਂ ਨਾਲ ਲੈ ਕੇ ਆਉਂਦੀ ਹੈ।
ਇਹ ਸਥਾਨਕ ਉਦਾਹਰਨ ਕਾਲ ਕਰਨ ਵਾਲਿਆਂ ਦੀ ਪ੍ਰਮਾਣਿਕਤਾ ਨਹੀਂ ਕਰਦੀ; ਇਸ ਨੂੰ ਜਨਤਕ ਤੌਰ 'ਤੇ ਉਪਲਬਧ ਨਾ ਕਰੋ।

## ਪ੍ਰੋਜੈਕਟ ਬਣਾਓ

Maven wrapper ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਪ੍ਰੋਜੈਕਟ ਬਣਾਓ:

```bash
./mvnw clean verify
```

Windows 'ਤੇ ਵਰਤੋ `.\mvnw.cmd clean verify`। ਟੈਸਟ ਇੱਕ ਬੇਤਰਤੀਬ ਸਥਾਨਕ ਪੋਰਟ ਸ਼ੁਰੂ ਕਰਦੇ ਹਨ,
ਸਾਰੇ ਨੌਂ ਟੂਲ ਲੱਭਣ ਅਤੇ ਚਲਾਉਣ ਲਈ ਅਧਿਕਾਰਤ SDK ਕਲਾਇੰਟ ਵਰਤਦੇ ਹਨ, ਅਤੇ ਜਾਂਚਦੇ ਹਨ
ਵਾਇਰ-ਪੱਧਰੀ ਨਤੀਜਾ ਕਿਸਮਾਂ, ਕੈਸ਼ ਨੀਤੀ, ਵਰਜਨ ਦੀ ਅਸੰਗਤਤਾ ਅਤੇ Origin ਦੀ ਅਸਵੀਕ੍ਰਿਤੀ।

## ਸਰਵਰ ਚਲਾਓ

### Java ਵਰਤੋ

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

ਸਰਵਰ ਇੱਥੇ ਸੁਣਦਾ ਹੈ `127.0.0.1:8080`। ਜਾਂਚ ਕਰਦੇ ਸਮੇਂ ਇਸ ਨੂੰ ਚੱਲਦਾ ਰਹਿਣ ਦਿਓ,
ਕਿਉਂਕਿ Inspector ਇਸ ਨਾਲ HTTP ਰਾਹੀਂ ਜੁੜਦਾ ਹੈ। ਇਸ ਦੀ ਜਾਂਚ ਕਰੋ
`curl http://127.0.0.1:8080/health`; ਜਵਾਬ ਵਿੱਚ ਇਹ ਸ਼ਾਮਲ ਹੁੰਦਾ ਹੈ `"status":"UP"`.

### MCP Inspector ਵਰਤੋ

MCP ਸੇਵਾਵਾਂ ਨਾਲ ਸੰਪਰਕ ਕਰਨ ਲਈ MCP Inspector ਇੱਕ ਲਾਭਦਾਇਕ ਟੂਲ ਹੈ। ਇਸ ਕੈਲਕੁਲੇਟਰ ਸੇਵਾ ਨਾਲ ਇਸ ਦੀ ਵਰਤੋਂ ਕਰਨ ਲਈ:

1. **MCP Inspector ਸਥਾਪਤ ਕਰੋ ਅਤੇ ਚਲਾਓ** ਇੱਕ ਨਵੀਂ ਟਰਮੀਨਲ ਵਿੰਡੋ ਵਿੱਚ:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **ਵੈੱਬ UI ਖੋਲ੍ਹੋ** ਐਪ ਵੱਲੋਂ ਦਿਖਾਏ URL 'ਤੇ ਕਲਿੱਕ ਕਰਕੇ (ਆਮ ਤੌਰ 'ਤੇ http://localhost:6274)

3. **ਕਨੈਕਸ਼ਨ ਸੰਰਚਿਤ ਕਰੋ**:
   - ਟ੍ਰਾਂਸਪੋਰਟ ਕਿਸਮ ਨੂੰ "Streamable HTTP" 'ਤੇ ਸੈੱਟ ਕਰੋ
   - URL ਨੂੰ ਆਪਣੇ ਚੱਲ ਰਹੇ ਸਰਵਰ ਦੇ MCP ਐਂਡਪੌਇੰਟ 'ਤੇ ਸੈੱਟ ਕਰੋ:
     `http://127.0.0.1:8080/mcp`
   - "Connect" 'ਤੇ ਕਲਿੱਕ ਕਰੋ

4. **ਟੂਲ ਵਰਤੋ**:
   - ਉਪਲਬਧ ਕੈਲਕੁਲੇਟਰ ਕਾਰਵਾਈਆਂ ਦੇਖਣ ਲਈ "List Tools" 'ਤੇ ਕਲਿੱਕ ਕਰੋ
   - ਕੋਈ ਟੂਲ ਚੁਣੋ ਅਤੇ ਕਾਰਵਾਈ ਚਲਾਉਣ ਲਈ "Run Tool" 'ਤੇ ਕਲਿੱਕ ਕਰੋ

ਇਹ ਪੁਰਾਣੀ Inspector 0.10.2 ਤਸਵੀਰ ਇੱਕ ਟੂਲ ਕਾਲ ਦਿਖਾਉਂਦੀ ਹੈ। ਇਹ ਦਿਖਾਉਂਦੀ ਹੈ
ਪੁਰਾਣਾ HTTP+SSE ਟ੍ਰਾਂਸਪੋਰਟ, ਨਾ ਕਿ ਉੱਪਰ ਦਿੱਤੀਆਂ ਮੌਜੂਦਾ ਕਨੈਕਸ਼ਨ ਸੈਟਿੰਗਾਂ।

![ਪੁਰਾਣਾ Inspector, ਜਿਸ ਵਿੱਚ ਭਾਗ ਕਰਨ ਲਈ ਇਨਪੁੱਟ ਅਤੇ 0.50 ਦਾ ਸਫਲ ਨਤੀਜਾ ਦਿਖਾਇਆ ਗਿਆ ਹੈ।](../../../../../../translated_images/pa/tool.40e180a7b0d0fe20.webp)

### MCP Inspector ਨੂੰ CLI ਮੋਡ ਵਿੱਚ ਵਰਤੋ

ਸਰਵਰ ਚੱਲ ਰਿਹਾ ਹੋਵੇ ਤਾਂ ਤੁਸੀਂ ਕਮਾਂਡ ਲਾਈਨ ਤੋਂ ਵੀ ਇਸ ਦੀ ਜਾਂਚ ਕਰ ਸਕਦੇ ਹੋ:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

ਨਤੀਜੇ ਦਾ `add` ਟੈਕਸਟ ਇਹ ਹੈ `5.00 + 3.00 = 8.00`।
Inspector ਆਉਟਪੁੱਟ ਦੇ ਹੋਰ ਖੇਤਰ ਵੱਖਰੇ ਹੋ ਸਕਦੇ ਹਨ।

ਇਸ ਨੂੰ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ `--protocol-era modern` ਦਿਓ: ਨਹੀਂ ਤਾਂ Inspector ਦੇ ਅਸਥਾਈ ਟੀਚੇ
ਮੂਲ ਰੂਪ ਵਿੱਚ ਪੁਰਾਣੇ ਪ੍ਰੋਟੋਕੋਲ ਯੁੱਗ 'ਤੇ ਸੈੱਟ ਹੁੰਦੇ ਹਨ। Inspector ਆਪਣੇ CLI ਆਉਟਪੁੱਟ ਨੂੰ ਸਧਾਰਨ ਰੂਪ ਦਿੰਦਾ ਹੈ;
ਕੱਚੇ ਸਰਵਰ ਜਵਾਬ ਵਿੱਚ ਇਹ ਵੀ ਸ਼ਾਮਲ ਹੁੰਦਾ ਹੈ `resultType: "complete"`ਜਿਸ ਦੀ ਜਾਂਚ
ਸਵੈਚਾਲਿਤ ਵਾਇਰ ਟੈਸਟਾਂ ਵਿੱਚ ਕੀਤੀ ਜਾਂਦੀ ਹੈ।

## ਸਮੱਸਿਆ-ਨਿਵਾਰਣ

ਜੇ ਕਲਾਇੰਟ ਕਨੈਕਟ ਨਹੀਂ ਕਰ ਸਕਦਾ, ਤਾਂ ਜਾਂਚੋ ਕਿ ਸਰਵਰ ਪੋਰਟ 8080 'ਤੇ ਚੱਲ ਰਿਹਾ ਹੈ।
ਜੇ ਪਿੰਨ ਕੀਤਾ Inspector ਪੈਕੇਜ ਤੁਹਾਡੀ npm ਰਜਿਸਟਰੀ ਵਿੱਚ ਨਹੀਂ ਹੈ, ਤਾਂ ਵਰਤੋ
[ਸਰੋਤ ਤੋਂ ਬਣਾਉਣ ਦੀਆਂ ਹਦਾਇਤਾਂ](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
ਸਿਰਫ਼ CLI ਵਾਲੇ ਵਿਕਲਪ ਲਈ।

## ਆਪਣੀ ਸਮਝ ਦੀ ਜਾਂਚ ਕਰੋ

Inspector ਵਰਤਦੇ ਸਮੇਂ Java ਸਰਵਰ ਨੂੰ ਚੱਲਦਾ ਕਿਉਂ ਰੱਖਣਾ ਚਾਹੀਦਾ ਹੈ? Inspector ਕਨੈਕਟ ਹੁੰਦਾ ਹੈ
ਸਰਵਰ ਦੇ ਮੌਜੂਦਾ HTTP ਐਂਡਪੌਇੰਟ ਨਾਲ, ਨਾ ਕਿ ਸਰਵਰ ਨੂੰ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ।

## ਸਾਰ

ਸਥਾਨਕ ਸਰਵਰ Streamable HTTP ਰਾਹੀਂ ਕੈਲਕੁਲੇਟਰ ਟੂਲ ਉਪਲਬਧ ਕਰਵਾਉਂਦਾ ਹੈ।

## ਅੱਗੇ ਕੀ

ਜਾਰੀ ਰੱਖੋ [ਆਪਣਾ ਪਹਿਲਾ ਕਲਾਇੰਟ](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->