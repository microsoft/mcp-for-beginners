# ਬੁਨਿਆਦੀ ਕੈਲਕੁਲੇਟਰ MCP ਸੇਵਾ

> [!NOTE]
> ਇਹ ਪਾਠ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Java 25 LTS ਵਰਤੋ (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 ਅਤੇ LangChain4j 1.24.1।
> ਇਹ `MODERN` 'ਤੇ ਸੁਤੰਤਰ POST ਬੇਨਤੀਆਂ ਦਿੰਦਾ ਹੈ `/mcp`.

ਇਹ ਸੇਵਾ Model Context Protocol ਰਾਹੀਂ ਬੁਨਿਆਦੀ ਕੈਲਕੁਲੇਟਰ ਕਾਰਵਾਈਆਂ ਪ੍ਰਦਾਨ ਕਰਦੀ ਹੈ (MCP) WebFlux Streamable HTTP ਟ੍ਰਾਂਸਪੋਰਟ ਨਾਲ Spring Boot ਦੀ ਵਰਤੋਂ ਕਰਕੇ। ਇਹ MCP ਲਾਗੂਕਰਨਾਂ ਬਾਰੇ ਸਿੱਖ ਰਹੇ ਸ਼ੁਰੂਆਤੀਆਂ ਲਈ ਇੱਕ ਸਰਲ ਉਦਾਹਰਨ ਵਜੋਂ ਤਿਆਰ ਕੀਤੀ ਗਈ ਹੈ।

ਹੋਰ ਜਾਣਕਾਰੀ ਲਈ ਵੇਖੋ [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) ਹਵਾਲਾ ਦਸਤਾਵੇਜ਼।

## ਤੁਸੀਂ ਕੀ ਸਿੱਖੋਗੇ

ਇੱਕ ਸਥਾਨਕ ਕੈਲਕੁਲੇਟਰ ਸਰਵਰ ਬਣਾਓ, ਇਸਦੇ ਟੂਲ ਖੋਜੋ, ਅਤੇ ਇੱਕ
ਆਫ਼ਲਾਈਨ ਪ੍ਰੋਟੋਕੋਲ ਜਾਂਚ ਨੂੰ ਮਾਡਲ-ਅਧਾਰਿਤ ਕਲਾਇੰਟ ਤੋਂ ਵੱਖਰਾ ਪਛਾਣੋ।

## ਪੂਰਵ-ਲੋੜਾਂ

ਵੇਖੋ [ਪਹਿਲੇ ਸਰਵਰ ਵਾਲਾ ਪਾਠ](../../../01-first-server/README.md) ਅਤੇ
Java 25 ਇੰਸਟਾਲ ਕਰੋ। ਸ਼ਾਮਲ Maven wrapper ਲੋੜ ਪੈਣ 'ਤੇ Maven ਡਾਊਨਲੋਡ ਕਰਦਾ ਹੈ।
Inspector ਲਈ Node.js 26.14.0 ਲੋੜੀਂਦਾ ਹੈ; ਵਿਕਲਪਿਕ ਮਾਡਲ ਕਲਾਇੰਟ ਲਈ ਇਹ ਵੀ ਲੋੜੀਂਦਾ ਹੈ
Microsoft Foundry ਡਿਪਲੌਇਮੈਂਟ ਅਤੇ ਪ੍ਰਮਾਣ-ਪੱਤਰ।

## ਸੰਖੇਪ ਜਾਣਕਾਰੀ

ਇਹ ਸੇਵਾ ਵਿਖਾਉਂਦੀ ਹੈ:
- Streamable HTTP ਟ੍ਰਾਂਸਪੋਰਟ ਲਈ ਸਹਾਇਤਾ (`/mcp` ਐਂਡਪੌਇੰਟ)
- Spring AI ਦੇ `@Tool` ਐਨੋਟੇਸ਼ਨ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਟੂਲਾਂ ਦੀ ਆਟੋਮੈਟਿਕ ਰਜਿਸਟ੍ਰੇਸ਼ਨ
- ਬੁਨਿਆਦੀ ਕੈਲਕੁਲੇਟਰ ਫੰਕਸ਼ਨ:
  - ਜੋੜ, ਘਟਾਓ, ਗੁਣਾ, ਭਾਗ
  - ਘਾਤ ਦੀ ਗਣਨਾ ਅਤੇ ਵਰਗਮੂਲ
  - ਮੋਡੁਲਸ (ਬਾਕੀ) ਅਤੇ ਨਿਰਪੇਖ ਮੁੱਲ
  - ਕਾਰਵਾਈਆਂ ਦੇ ਵੇਰਵਿਆਂ ਲਈ ਸਹਾਇਤਾ ਫੰਕਸ਼ਨ

## ਸੇਵਾ ਦੀ ਵਰਤੋਂ ਕਰੋ

ਸੇਵਾ MCP ਪ੍ਰੋਟੋਕੋਲ ਰਾਹੀਂ ਹੇਠ ਲਿਖੇ API ਐਂਡਪੌਇੰਟ ਉਪਲਬਧ ਕਰਦੀ ਹੈ:

- `add(a, b)`: ਦੋ ਸੰਖਿਆਵਾਂ ਨੂੰ ਜੋੜੋ
- `subtract(a, b)`: ਪਹਿਲੀ ਸੰਖਿਆ ਵਿੱਚੋਂ ਦੂਜੀ ਸੰਖਿਆ ਘਟਾਓ
- `multiply(a, b)`: ਦੋ ਸੰਖਿਆਵਾਂ ਦਾ ਗੁਣਾ ਕਰੋ
- `divide(a, b)`: ਪਹਿਲੀ ਸੰਖਿਆ ਨੂੰ ਦੂਜੀ ਨਾਲ ਭਾਗ ਦਿਓ (ਜ਼ੀਰੋ ਦੀ ਜਾਂਚ ਸਮੇਤ)
- `power(base, exponent)`: ਕਿਸੇ ਸੰਖਿਆ ਦੀ ਘਾਤ ਦੀ ਗਣਨਾ ਕਰੋ
- `squareRoot(number)`: ਵਰਗਮੂਲ ਦੀ ਗਣਨਾ ਕਰੋ (ਨਕਾਰਾਤਮਕ ਸੰਖਿਆ ਦੀ ਜਾਂਚ ਸਮੇਤ)
- `modulus(a, b)`: ਭਾਗ ਕਰਨ 'ਤੇ ਬਾਕੀ ਦੀ ਗਣਨਾ ਕਰੋ
- `absolute(number)`: ਨਿਰਪੇਖ ਮੁੱਲ ਦੀ ਗਣਨਾ ਕਰੋ
- `help()`: ਉਪਲਬਧ ਕਾਰਵਾਈਆਂ ਬਾਰੇ ਜਾਣਕਾਰੀ ਲਵੋ

## ਕਲਾਇੰਟ ਦੀ ਜਾਂਚ ਕਰੋ

ਇੱਕ ਸਰਲ ਟੈਸਟ ਕਲਾਇੰਟ ਸ਼ਾਮਲ ਹੈ `com.microsoft.mcp.sample.client` ਪੈਕੇਜ ਵਿੱਚ। `SDKClient` ਕਲਾਸ ਕੈਲਕੁਲੇਟਰ ਸੇਵਾ ਦੀਆਂ ਉਪਲਬਧ ਕਾਰਵਾਈਆਂ ਦਾ ਪ੍ਰਦਰਸ਼ਨ ਕਰਦੀ ਹੈ।

## LangChain4j ਕਲਾਇੰਟ ਦੀ ਵਰਤੋਂ ਕਰੋ

ਪ੍ਰੋਜੈਕਟ ਵਿੱਚ LangChain4j ਦੀ ਉਦਾਹਰਨ ਕਲਾਇੰਟ ਸ਼ਾਮਲ ਹੈ
`com.microsoft.mcp.sample.client.LangChain4jClient` ਜੋ ਇਹ ਦਿਖਾਉਂਦਾ ਹੈ ਕਿ ਕਿਵੇਂ
ਕੈਲਕੁਲੇਟਰ ਸੇਵਾ ਨੂੰ Microsoft Foundry ਮਾਡਲ ਨਾਲ ਜੋੜਿਆ ਜਾਵੇ।

### ਪੂਰਵ-ਲੋੜਾਂ

1. Microsoft Foundry ਸਰੋਤ ਬਣਾਓ ਅਤੇ ਇੱਕ ਕਿਰਿਆਸ਼ੀਲ ਮਾਡਲ ਡਿਪਲੌਏ ਕਰੋ, ਜਿਵੇਂ ਕਿ
   `gpt-5.1`.
2. ਮਾਡਲ ਐਂਡਪੌਇੰਟ, API ਕੁੰਜੀ ਅਤੇ ਡਿਪਲੌਇਮੈਂਟ ਦਾ ਨਾਮ ਸੈੱਟ ਕਰੋ:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   PowerShell ਵਿੱਚ, ਵਰਤੋ:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. ਚੁਣਨ ਤੋਂ ਪਹਿਲਾਂ
   [Microsoft Foundry ਮਾਡਲਾਂ ਦੀ ਰਿਟਾਇਰਮੈਂਟ ਸਮਾਂ-ਸੂਚੀ](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   ਡਿਪਲੌਇਮੈਂਟ ਦੀ ਜਾਂਚ ਕਰੋ।
4. ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਕੈਲਕੁਲੇਟਰ ਸਰਵਰ ਚੱਲ ਰਿਹਾ ਹੈ `localhost:8080`.

### LangChain4j ਕਲਾਇੰਟ ਚਲਾਓ

ਇਹ ਉਦਾਹਰਨ ਦਿਖਾਉਂਦੀ ਹੈ:
- Streamable HTTP ਟ੍ਰਾਂਸਪੋਰਟ ਰਾਹੀਂ ਕੈਲਕੁਲੇਟਰ MCP ਸਰਵਰ ਨਾਲ ਜੁੜਨਾ (`http://localhost:8080/mcp`)
- ਕੈਲਕੁਲੇਟਰ ਕਾਰਵਾਈਆਂ ਦੀ ਵਰਤੋਂ ਕਰਨ ਵਾਲਾ ਚੈਟਬੋਟ ਬਣਾਉਣ ਲਈ LangChain4j ਦੀ ਵਰਤੋਂ
- ਡਿਪਲੌਏ ਕੀਤੇ Microsoft Foundry ਮਾਡਲ ਨਾਲ ਏਕੀਕਰਨ

ਕਲਾਇੰਟ ਕਾਰਜਸ਼ੀਲਤਾ ਦਿਖਾਉਣ ਲਈ ਹੇਠ ਲਿਖੀਆਂ ਨਮੂਨਾ ਪੁੱਛਗਿੱਛਾਂ ਭੇਜਦਾ ਹੈ:
1. ਦੋ ਸੰਖਿਆਵਾਂ ਦਾ ਜੋੜ ਕੱਢਣਾ
2. ਕਿਸੇ ਸੰਖਿਆ ਦਾ ਵਰਗਮੂਲ ਕੱਢਣਾ
3. ਉਪਲਬਧ ਕੈਲਕੁਲੇਟਰ ਕਾਰਵਾਈਆਂ ਬਾਰੇ ਮਦਦ ਦੀ ਜਾਣਕਾਰੀ ਲੈਣਾ

ਸਰਵਰ ਚੱਲਣ ਤੋਂ ਬਾਅਦ, ਇਸ ਪ੍ਰੋਜੈਕਟ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਦੂਜਾ ਟਰਮੀਨਲ ਖੋਲ੍ਹੋ ਅਤੇ
ਕਲਾਇੰਟ ਚਲਾਓ। ਕਲਾਇੰਟ ਟੈਸਟ ਸਰੋਤਾਂ ਵਿੱਚ ਹੈ, ਇਸ ਲਈ ਇਸਨੂੰ ਟੈਸਟ
ਕਲਾਸਪਾਥ ਦੀ ਲੋੜ ਹੈ:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

PowerShell ਵਿੱਚ, ਵਰਤੋ:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

ਕਨਸੋਲ ਆਉਟਪੁੱਟ ਵੇਖੋ ਕਿ ਮਾਡਲ ਕੈਲਕੁਲੇਟਰ ਟੂਲਾਂ ਦੀ ਵਰਤੋਂ ਕਿਵੇਂ ਕਰਦਾ ਹੈ।
ਜਵਾਬ ਡਿਪਲੌਏ ਕੀਤੇ ਮਾਡਲ 'ਤੇ ਨਿਰਭਰ ਕਰਦੇ ਹਨ। ਕਲਾਇੰਟ ਬੇਨਤੀਆਂ ਅਤੇ
ਜਵਾਬਾਂ ਨੂੰ ਲੌਗ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ ਸੰਵੇਦਨਸ਼ੀਲ ਜਾਣਕਾਰੀ ਵਾਲੇ ਲੌਗ ਸਾਂਝੇ ਨਾ ਕਰੋ।

### Microsoft Foundry ਮਾਡਲ ਦੀ ਸੰਰਚਨਾ

LangChain4j ਕਲਾਇੰਟ Azure OpenAI v1-ਅਨੁਕੂਲ ਐਂਡਪੌਇੰਟ ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ, ਜੋ
Microsoft Foundry ਵੱਲੋਂ ਉਪਲਬਧ ਕਰਵਾਇਆ ਜਾਂਦਾ ਹੈ:

```java
String endpoint = System.getenv("AZURE_OPENAI_ENDPOINT");
ChatModel model = OpenAiOfficialChatModel.builder()
   .baseUrl(endpoint.replaceAll("/+$", "") + "/openai/v1/")
   .apiKey(System.getenv("AZURE_OPENAI_API_KEY"))
   .isMicrosoftFoundry(true)
   .modelName(System.getenv().getOrDefault("AZURE_OPENAI_DEPLOYMENT", "gpt-5.1"))
    .timeout(Duration.ofSeconds(60))
    .build();
```

`AZURE_OPENAI_DEPLOYMENT` ਨਿਰਧਾਰਤ ਕੀਤੇ ਨਾਮ ਨਾਲ ਮੇਲ ਖਾਣਾ ਲਾਜ਼ਮੀ ਹੈ, ਜੋ ਮਾਡਲ
ਡਿਪਲੌਏ ਕਰਨ ਵੇਲੇ ਦਿੱਤਾ ਗਿਆ ਸੀ ਅਤੇ ਅੰਦਰੂਨੀ ਮਾਡਲ ਦੇ ਨਾਮ ਤੋਂ ਵੱਖਰਾ ਹੋ ਸਕਦਾ ਹੈ।

## ਨਿਰਭਰਤਾਵਾਂ

ਪ੍ਰੋਜੈਕਟ ਲਈ ਹੇਠ ਲਿਖੀਆਂ ਮੁੱਖ ਨਿਰਭਰਤਾਵਾਂ ਲੋੜੀਂਦੀਆਂ ਹਨ:

```xml
<!-- Pinned BOMs manage the Spring AI and LangChain4j module versions -->
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>2.1.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
        <dependency>
            <groupId>dev.langchain4j</groupId>
            <artifactId>langchain4j-bom</artifactId>
            <version>${langchain4j.version}</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<!-- For MCP Server -->
<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>

<!-- For LangChain4j integration (version managed by the BOM) -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-mcp</artifactId>
</dependency>

<!-- For Microsoft Foundry's OpenAI-compatible endpoint -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-open-ai-official</artifactId>
</dependency>
```

ਸਰਵਰ Streamable HTTP ਟ੍ਰਾਂਸਪੋਰਟ 'ਤੇ ਬਦਲਦਾ ਹੈ `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## ਪ੍ਰੋਜੈਕਟ ਬਣਾਓ

Maven ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਪ੍ਰੋਜੈਕਟ ਬਣਾਓ:
```bash
./mvnw clean verify
```

Windows 'ਤੇ, ਚਲਾਓ `.\mvnw.cmd clean verify`. ਟੈਸਟ ਇੱਕ ਬੇਤਰਤੀਬ ਲੂਪਬੈਕ
ਪੋਰਟ ਸ਼ੁਰੂ ਕਰਦੇ ਹਨ ਅਤੇ ਹਰ ਕੈਲਕੁਲੇਟਰ ਟੂਲ ਨੂੰ ਖੋਜਣ ਅਤੇ ਕਾਲ ਕਰਨ ਲਈ MCP Java SDK 2.2.0 ਅਤੇ LangChain4j 1.24.1 ਦੀ ਵਰਤੋਂ ਕਰਦੇ ਹਨ।
।
ਕਲਾਉਡ ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ। Microsoft Foundry ਨੂੰ ਲਾਈਵ ਕਾਲਾਂ ਇੱਕ
ਵੱਖਰਾ ਕਦਮ ਹਨ, ਜਿਸ ਲਈ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਲੋੜੀਂਦੇ ਹਨ।

ਸਰਵਰ ਨੂੰ ਬਾਈਂਡ ਕਰਦਾ ਹੈ `127.0.0.1` ਅਤੇ Host ਤੇ Origin ਹੈਡਰਾਂ ਦੀ ਜਾਂਚ ਲੂਪਬੈਕ ਅਲਾਊਲਿਸਟਾਂ ਦੇ ਵਿਰੁੱਧ ਕਰਦਾ ਹੈ। ਹਰ ਬੇਨਤੀ ਦਾ ਆਪਣਾ ਵਰਜਨ ਅਤੇ ਸਮਰੱਥਾਵਾਂ ਹੁੰਦੀਆਂ ਹਨ।
।

## ਸਰਵਰ ਚਲਾਓ

### Java ਵਰਤੋ

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### MCP Inspector ਵਰਤੋ

MCP Inspector, MCP ਸੇਵਾਵਾਂ ਨਾਲ ਸੰਪਰਕ ਕਰਨ ਲਈ ਇੱਕ ਲਾਹੇਵੰਦ ਟੂਲ ਹੈ। ਇਸ ਕੈਲਕੁਲੇਟਰ ਸੇਵਾ ਨਾਲ ਇਸਦੀ ਵਰਤੋਂ ਕਰਨ ਲਈ:

1. **MCP Inspector ਇੰਸਟਾਲ ਕਰਕੇ ਚਲਾਓ** ਇੱਕ ਨਵੀਂ ਟਰਮੀਨਲ ਵਿੰਡੋ ਵਿੱਚ:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **ਵੈੱਬ UI ਖੋਲ੍ਹੋ** ਐਪ ਵੱਲੋਂ ਦਿਖਾਏ URL 'ਤੇ ਕਲਿੱਕ ਕਰਕੇ (ਆਮ ਤੌਰ 'ਤੇ http://localhost:6274)

3. **ਕਨੈਕਸ਼ਨ ਸੰਰਚਿਤ ਕਰੋ**:
   - ਟ੍ਰਾਂਸਪੋਰਟ ਕਿਸਮ ਨੂੰ "Streamable HTTP" 'ਤੇ ਸੈੱਟ ਕਰੋ
   - URL ਨੂੰ ਆਪਣੇ ਚੱਲ ਰਹੇ ਸਰਵਰ ਦੇ MCP ਐਂਡਪੌਇੰਟ 'ਤੇ ਸੈੱਟ ਕਰੋ: `http://127.0.0.1:8080/mcp`
   - "Connect" 'ਤੇ ਕਲਿੱਕ ਕਰੋ

4. **ਟੂਲ ਵਰਤੋ**:
   - ਉਪਲਬਧ ਕੈਲਕੁਲੇਟਰ ਕਾਰਵਾਈਆਂ ਵੇਖਣ ਲਈ "List Tools" 'ਤੇ ਕਲਿੱਕ ਕਰੋ
   - ਕੋਈ ਟੂਲ ਚੁਣੋ ਅਤੇ ਕਾਰਵਾਈ ਚਲਾਉਣ ਲਈ "Run Tool" 'ਤੇ ਕਲਿੱਕ ਕਰੋ

ਹੇਠਾਂ ਦਿੱਤਾ ਪੁਰਾਣਾ Inspector v0.10.2 ਸਕ੍ਰੀਨਸ਼ੌਟ ਸਿਰਫ਼ ਇੱਕ `divide`
ਨਤੀਜਾ ਦਿਖਾਉਂਦਾ ਹੈ। ਇਸਦਾ SSE ਟ੍ਰਾਂਸਪੋਰਟ ਅਤੇ `/sse` URL ਉੱਪਰ ਦਿੱਤੀ ਮੌਜੂਦਾ ਸੰਰਚਨਾ ਨਹੀਂ ਹਨ।

![ਪੁਰਾਣੇ Inspector ਵਿੱਚ divide 1 by 2 ਦਿਖਾਇਆ ਗਿਆ ਹੈ, ਜਿਸਦਾ ਸਫਲ ਨਤੀਜਾ 0.50 ਹੈ।](../../../../../../translated_images/pa/tool.c75a0b2380efcf1a.webp)

ਮੌਜੂਦਾ ਪ੍ਰੋਟੋਕੋਲ ਦੀ ਨਿਰਣਾਇਕ CLI ਜਾਂਚ ਲਈ, ਪ੍ਰੋਟੋਕੋਲ ਯੁੱਗ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਦਿਓ:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

ਟੂਲ ਇਹ ਵਾਪਸ ਕਰਦਾ ਹੈ `5.00 + 3.00 = 8.00`। Inspector ਦੇ ਅਸਥਾਈ ਟੀਚੇ ਹੋਰਥਾਂ
ਪੁਰਾਣੇ ਪ੍ਰੋਟੋਕੋਲ ਯੁੱਗ ਨੂੰ ਮੂਲ ਰੂਪ ਵਿੱਚ ਵਰਤਦੇ ਹਨ।

### Docker ਵਰਤੋ

ਪ੍ਰੋਜੈਕਟ ਵਿੱਚ ਕੰਟੇਨਰ-ਆਧਾਰਿਤ ਡਿਪਲੌਇਮੈਂਟ ਲਈ Dockerfile ਸ਼ਾਮਲ ਹੈ:

1. **Docker ਇਮੇਜ ਬਣਾਓ**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Docker ਕੰਟੇਨਰ ਚਲਾਓ**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

ਇਸ ਨਾਲ:
- Maven 3.9.16 ਅਤੇ Eclipse Temurin 25 ਨਾਲ ਬਹੁ-ਪੜਾਅ ਵਾਲੀ Docker ਇਮੇਜ ਬਣੇਗੀ
- ਇੱਕ ਅਨੁਕੂਲਿਤ ਕੰਟੇਨਰ ਇਮੇਜ ਬਣੇਗੀ
- ਸੇਵਾ ਪੋਰਟ 8080 'ਤੇ ਉਪਲਬਧ ਹੋਵੇਗੀ
- ਕੰਟੇਨਰ ਦੇ ਅੰਦਰ MCP ਕੈਲਕੁਲੇਟਰ ਸੇਵਾ ਸ਼ੁਰੂ ਹੋਵੇਗੀ

ਤੁਸੀਂ ਸੇਵਾ ਤੱਕ ਪਹੁੰਚ ਕਰ ਸਕਦੇ ਹੋ `http://localhost:8080` ਕੰਟੇਨਰ ਚੱਲਣ ਤੋਂ ਬਾਅਦ।
`SERVER_ADDRESS` ਕੰਟੇਨਰ ਪੋਰਟ ਫਾਰਵਰਡਿੰਗ ਦੀ ਇਜਾਜ਼ਤ ਦਿੰਦਾ ਹੈ; ਪ੍ਰਕਾਸ਼ਿਤ ਹੋਸਟ ਪੋਰਟ
ਸਿਰਫ਼ ਲੂਪਬੈਕ ਤੱਕ ਸੀਮਿਤ ਰਹਿੰਦਾ ਹੈ। ਕਿਸੇ ਵੀ ਗੈਰ-ਸਥਾਨਕ ਡਿਪਲੌਇਮੈਂਟ ਤੋਂ ਪਹਿਲਾਂ ਅਲਾਊਲਿਸਟਾਂ ਅਤੇ ਪ੍ਰਮਾਣੀਕਰਨ ਦੀ ਜਾਂਚ ਕਰੋ।
ਕੰਟੇਨਰ ਵਿੱਚ ਚਲਾਉਣਾ Maven ਟੈਸਟਾਂ ਤੋਂ ਵੱਖਰਾ ਹੈ।

## ਸਮੱਸਿਆ-ਨਿਵਾਰਣ

### ਮਾਡਲ ਕਨੈਕਸ਼ਨ ਦੀਆਂ ਆਮ ਸਮੱਸਿਆਵਾਂ

1. **ਪ੍ਰਮਾਣੀਕਰਨ ਗਲਤੀਆਂ**: ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ `AZURE_OPENAI_API_KEY` ਇਸ ਨਾਲ ਸੰਬੰਧਿਤ ਹੈ
   ਵੱਲੋਂ ਪਛਾਣੇ ਸਰੋਤ ਨਾਲ `AZURE_OPENAI_ENDPOINT`.
2. **ਡਿਪਲੌਇਮੈਂਟ ਨਹੀਂ ਮਿਲੀ**: ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ `AZURE_OPENAI_DEPLOYMENT` ਬਿਲਕੁਲ ਮੇਲ ਖਾਂਦਾ ਹੈ
   Microsoft Foundry ਵਿੱਚ ਡਿਪਲੌਇਮੈਂਟ ਦੇ ਨਾਮ ਨਾਲ।
3. **ਰੇਟ ਸੀਮਾ**: ਡਿਪਲੌਇਮੈਂਟ ਕੋਟੇ ਦੀ ਜਾਂਚ ਕਰੋ ਅਤੇ ਸੇਵਾ ਵੱਲੋਂ ਵਾਪਸ ਕੀਤੇ
   ਅੰਤਰਾਲ ਤੋਂ ਬਾਅਦ ਦੁਬਾਰਾ ਕੋਸ਼ਿਸ਼ ਕਰੋ।
4. **ਕੈਲਕੁਲੇਟਰ ਕਨੈਕਸ਼ਨ ਅਸਵੀਕਾਰ ਕੀਤਾ ਗਿਆ**: ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਸਰਵਰ ਪੋਰਟ 'ਤੇ ਚੱਲ ਰਿਹਾ ਹੈ
   8080. LangChain4j ਕਲਾਇੰਟ ਵਰਤਦਾ ਹੈ `localhost`, ਜਦਕਿ ਸਰਵਰ ਸੁਣਦਾ ਹੈ
   IPv4 ਲੂਪਬੈਕ 'ਤੇ (`127.0.0.1`)। ਜੇ `localhost` ਤੁਹਾਡੀ ਮਸ਼ੀਨ 'ਤੇ IPv6 ਪਤਾ ਦਿੰਦਾ ਹੈ, ਤਾਂ Maven ਕਲਾਇੰਟ ਸ਼ੁਰੂ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ Java ਨੂੰ IPv4 ਤਰਜੀਹ ਦੇਣ ਲਈ ਸੰਰਚਿਤ ਕਰੋ:
   ।

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   POSIX ਸ਼ੈੱਲ ਵਿੱਚ, ਵਰਤੋ
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` ਦੀ ਥਾਂ।

ਹੋਰ ਮਦਦ ਲਈ ਵੇਖੋ
[LangChain4j ਦਸਤਾਵੇਜ਼](https://github.com/langchain4j/langchain4j) ਅਤੇ
[Microsoft Foundry ਦਸਤਾਵੇਜ਼](https://learn.microsoft.com/azure/ai-foundry/).

## ਆਪਣੀ ਸਮਝ ਦੀ ਜਾਂਚ ਕਰੋ

ਕੀ ਸਫਲ ਸਥਾਨਕ ਟੈਸਟ ਲਈ ਲਾਈਵ ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ ਲੋੜੀਂਦੀ ਹੈ? ਨਹੀਂ। Maven ਟੈਸਟ
ਸਥਾਨਕ ਫਿਕਸਚਰ ਵਰਤਦੇ ਹਨ; ਲਾਈਵ ਮਾਡਲ ਕਾਲਾਂ ਲਈ ਵੱਖਰੇ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਅਤੇ ਡਿਪਲੌਇਮੈਂਟ ਚਾਹੀਦੀ ਹੈ।

## ਸੰਖੇਪ

ਕੈਲਕੁਲੇਟਰ ਸਥਾਨਕ Streamable HTTP ਰਾਹੀਂ ਅੰਕਗਣਿਤ ਟੂਲ ਉਪਲਬਧ ਕਰਵਾਉਂਦਾ ਹੈ। ਆਫ਼ਲਾਈਨ
ਟੈਸਟ MCP ਸੇਵਾ ਦੀ ਜਾਂਚ ਵਿਕਲਪਿਕ ਮਾਡਲ ਕਲਾਇੰਟ ਤੋਂ ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਕਰਦੇ ਹਨ।

## ਅੱਗੇ ਕੀ

ਅੱਗੇ ਵਧੋ [ਆਪਣੇ ਪਹਿਲੇ ਕਲਾਇੰਟ ਨਾਲ](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->