# ಮೂಲ ಕ್ಯಾಲ್ಕುಲೇಟರ್ MCP ಸೇವೆ

> [!NOTE]
> ಈ ಪಾಠವು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Java 25 LTS ಬಳಸಿ (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 ಮತ್ತು LangChain4j 1.24.1 ಅನ್ನು ಗುರಿಯಾಗಿರಿಸಿಕೊಂಡಿದೆ.
> ಈ `MODERN` ಸಾರಿಗೆ ಸ್ವತಂತ್ರ POST ವಿನಂತಿಗಳನ್ನು ಇಲ್ಲಿ ಒದಗಿಸುತ್ತದೆ `/mcp`.

ಈ ಸೇವೆಯು Model Context Protocol ಮೂಲಕ ಮೂಲ ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಕಾರ್ಯಾಚರಣೆಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ (MCP) WebFlux Streamable HTTP ಸಾರಿಗೆಯೊಂದಿಗೆ Spring Boot ಬಳಸಿ. MCP ಅನುಷ್ಠಾನಗಳ ಬಗ್ಗೆ ಕಲಿಯುತ್ತಿರುವ ಆರಂಭಿಕರಿಗಾಗಿ ಇದನ್ನು ಸರಳ ಉದಾಹರಣೆಯಾಗಿ ರೂಪಿಸಲಾಗಿದೆ.

ಹೆಚ್ಚಿನ ಮಾಹಿತಿಗಾಗಿ, ನೋಡಿ [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) ಉಲ್ಲೇಖ ದಸ್ತಾವೇಜನ್ನು.

## ನೀವು ಏನು ಕಲಿಯುವಿರಿ

ಸ್ಥಳೀಯ ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಸರ್ವರ್ ನಿರ್ಮಿಸುವುದು, ಅದರ ಟೂಲ್‌ಗಳನ್ನು ಕಂಡುಹಿಡಿಯುವುದು ಮತ್ತು
ಆಫ್‌ಲೈನ್ ಪ್ರೋಟೋಕಾಲ್ ಪರೀಕ್ಷೆ ಹಾಗೂ ಮಾದರಿ ಆಧಾರಿತ ಕ್ಲೈಂಟ್ ನಡುವಿನ ವ್ಯತ್ಯಾಸವನ್ನು ಗುರುತಿಸುವುದು.

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

ಪರಿಶೀಲಿಸಿ [ಮೊದಲ ಸರ್ವರ್ ಪಾಠ](../../../01-first-server/README.md) ಮತ್ತು
Java 25 ಅನ್ನು ಸ್ಥಾಪಿಸಿ. ಅಗತ್ಯವಿದ್ದಾಗ ಒಳಗೊಂಡಿರುವ Maven wrapper Maven ಅನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡುತ್ತದೆ.
Inspector ಗೆ Node.js 26.14.0 ಅಗತ್ಯವಿದೆ; ಐಚ್ಛಿಕ ಮಾದರಿ ಕ್ಲೈಂಟ್‌ಗೆ ಇದೂ ಬೇಕಾಗುತ್ತದೆ:
Microsoft Foundry ನಿಯೋಜನೆ ಮತ್ತು ರುಜುವಾತುಗಳು.

## ಅವಲೋಕನ

ಈ ಸೇವೆಯು ಇವುಗಳನ್ನು ತೋರಿಸುತ್ತದೆ:
- Streamable HTTP ಸಾರಿಗೆಗೆ ಬೆಂಬಲ (`/mcp` ಎಂಡ್‌ಪಾಯಿಂಟ್)
- Spring AI ಯ `@Tool` ಅನೋಟೇಶನ್ ಬಳಸಿ ಸ್ವಯಂಚಾಲಿತ ಟೂಲ್ ನೋಂದಣಿ
- ಮೂಲ ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಕಾರ್ಯಗಳು:
  - ಸಂಕಲನ, ವ್ಯವಕಲನ, ಗುಣಾಕಾರ, ಭಾಗಾಕಾರ
  - ಘಾತ ಲೆಕ್ಕಾಚಾರ ಮತ್ತು ವರ್ಗಮೂಲ
  - ಮಾಡ್ಯುಲಸ್ (ಶೇಷ) ಮತ್ತು ಪರಮ ಮೌಲ್ಯ
  - ಕಾರ್ಯಾಚರಣೆಗಳ ವಿವರಣೆಗಾಗಿ ಸಹಾಯ ಕಾರ್ಯ

## ಸೇವೆಯನ್ನು ಬಳಸಿ

MCP ಪ್ರೋಟೋಕಾಲ್ ಮೂಲಕ ಸೇವೆಯು ಕೆಳಗಿನ API ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ:

- `add(a, b)`: ಎರಡು ಸಂಖ್ಯೆಗಳನ್ನು ಕೂಡಿಸಿ
- `subtract(a, b)`: ಮೊದಲ ಸಂಖ್ಯೆಯಿಂದ ಎರಡನೇ ಸಂಖ್ಯೆಯನ್ನು ಕಳೆಯಿರಿ
- `multiply(a, b)`: ಎರಡು ಸಂಖ್ಯೆಗಳನ್ನು ಗುಣಿಸಿ
- `divide(a, b)`: ಮೊದಲ ಸಂಖ್ಯೆಯನ್ನು ಎರಡನೆಯದರಿಂದ ಭಾಗಿಸಿ (ಶೂನ್ಯ ಪರಿಶೀಲನೆಯೊಂದಿಗೆ)
- `power(base, exponent)`: ಒಂದು ಸಂಖ್ಯೆಯ ಘಾತವನ್ನು ಲೆಕ್ಕಹಾಕಿ
- `squareRoot(number)`: ವರ್ಗಮೂಲವನ್ನು ಲೆಕ್ಕಹಾಕಿ (ಋಣಾತ್ಮಕ ಸಂಖ್ಯೆಯ ಪರಿಶೀಲನೆಯೊಂದಿಗೆ)
- `modulus(a, b)`: ಭಾಗಿಸಿದಾಗ ದೊರೆಯುವ ಶೇಷವನ್ನು ಲೆಕ್ಕಹಾಕಿ
- `absolute(number)`: ಪರಮ ಮೌಲ್ಯವನ್ನು ಲೆಕ್ಕಹಾಕಿ
- `help()`: ಲಭ್ಯವಿರುವ ಕಾರ್ಯಾಚರಣೆಗಳ ಕುರಿತು ಮಾಹಿತಿ ಪಡೆಯಿರಿ

## ಕ್ಲೈಂಟ್ ಪರೀಕ್ಷೆ

ಸರಳ ಪರೀಕ್ಷಾ ಕ್ಲೈಂಟ್ ಅನ್ನು `com.microsoft.mcp.sample.client` ಪ್ಯಾಕೇಜ್‌ನಲ್ಲಿ ಸೇರಿಸಲಾಗಿದೆ. ಈ `SDKClient` ವರ್ಗವು ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಸೇವೆಯ ಲಭ್ಯವಿರುವ ಕಾರ್ಯಾಚರಣೆಗಳನ್ನು ತೋರಿಸುತ್ತದೆ.

## LangChain4j ಕ್ಲೈಂಟ್ ಬಳಸಿ

ಯೋಜನೆಯಲ್ಲಿ LangChain4j ಉದಾಹರಣೆ ಕ್ಲೈಂಟ್ ಅನ್ನು
`com.microsoft.mcp.sample.client.LangChain4jClient` ನಲ್ಲಿ ಸೇರಿಸಲಾಗಿದೆ; ಅದು ಹೇಗೆಂದು ತೋರಿಸುತ್ತದೆ
ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಸೇವೆಯನ್ನು Microsoft Foundry ಮಾದರಿಯೊಂದಿಗೆ ಸಂಯೋಜಿಸುವುದನ್ನು.

### ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

1. Microsoft Foundry ಸಂಪನ್ಮೂಲವನ್ನು ರಚಿಸಿ ಮತ್ತು ಸಕ್ರಿಯ ಮಾದರಿಯನ್ನು ನಿಯೋಜಿಸಿ, ಉದಾಹರಣೆಗೆ
   `gpt-5.1`.
2. ಮಾದರಿಯ ಎಂಡ್‌ಪಾಯಿಂಟ್, API ಕೀ ಮತ್ತು ನಿಯೋಜನೆಯ ಹೆಸರನ್ನು ಹೊಂದಿಸಿ:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   PowerShell ನಲ್ಲಿ, ಹೀಗೆ ಬಳಸಿ:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. ಆಯ್ಕೆ ಮಾಡುವ ಮೊದಲು
   [Microsoft Foundry ಮಾದರಿ ನಿವೃತ್ತಿ ವೇಳಾಪಟ್ಟಿಯನ್ನು](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   ನಿಯೋಜನೆಯನ್ನು ಪರಿಶೀಲಿಸಿ.
4. ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಸರ್ವರ್ ಇಲ್ಲಿ ಚಾಲನೆಯಲ್ಲಿದೆ ಎಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ `localhost:8080`.

### LangChain4j ಕ್ಲೈಂಟ್ ಅನ್ನು ಚಾಲನೆ ಮಾಡಿ

ಈ ಉದಾಹರಣೆಯು ಇವುಗಳನ್ನು ತೋರಿಸುತ್ತದೆ:
- Streamable HTTP ಸಾರಿಗೆಯ ಮೂಲಕ ಕ್ಯಾಲ್ಕುಲೇಟರ್ MCP ಸರ್ವರ್‌ಗೆ ಸಂಪರ್ಕಿಸುವುದು (`http://localhost:8080/mcp`)
- ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಕಾರ್ಯಾಚರಣೆಗಳನ್ನು ಬಳಸುವ ಚಾಟ್ ಬಾಟ್ ರಚಿಸಲು LangChain4j ಬಳಸುವುದು
- ನಿಯೋಜಿತ Microsoft Foundry ಮಾದರಿಯೊಂದಿಗೆ ಸಂಯೋಜಿಸುವುದು

ಕಾರ್ಯಸಾಮರ್ಥ್ಯವನ್ನು ತೋರಿಸಲು ಕ್ಲೈಂಟ್ ಕೆಳಗಿನ ಮಾದರಿ ಪ್ರಶ್ನೆಗಳನ್ನು ಕಳುಹಿಸುತ್ತದೆ:
1. ಎರಡು ಸಂಖ್ಯೆಗಳ ಮೊತ್ತವನ್ನು ಲೆಕ್ಕಹಾಕುವುದು
2. ಒಂದು ಸಂಖ್ಯೆಯ ವರ್ಗಮೂಲವನ್ನು ಕಂಡುಹಿಡಿಯುವುದು
3. ಲಭ್ಯವಿರುವ ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಕಾರ್ಯಾಚರಣೆಗಳ ಕುರಿತು ಸಹಾಯ ಮಾಹಿತಿ ಪಡೆಯುವುದು

ಸರ್ವರ್ ಚಾಲನೆಯಲ್ಲಿರುವಾಗ, ಈ ಯೋಜನೆಯ ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ ಎರಡನೇ ಟರ್ಮಿನಲ್ ತೆರೆಯಿರಿ ಮತ್ತು
ಕ್ಲೈಂಟ್ ಅನ್ನು ಚಾಲನೆ ಮಾಡಿ. ಕ್ಲೈಂಟ್ ಪರೀಕ್ಷಾ ಮೂಲಗಳಲ್ಲಿರುವುದರಿಂದ, ಅದಕ್ಕೆ ಪರೀಕ್ಷಾ
ಕ್ಲಾಸ್‌ಪಾತ್ ಅಗತ್ಯವಿದೆ:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

PowerShell ನಲ್ಲಿ, ಹೀಗೆ ಬಳಸಿ:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

ಮಾದರಿಯು ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಟೂಲ್‌ಗಳನ್ನು ಹೇಗೆ ಬಳಸುತ್ತದೆ ಎಂಬುದನ್ನು ನೋಡಲು ಕನ್ಸೋಲ್ ಔಟ್‌ಪುಟ್ ಪರಿಶೀಲಿಸಿ.
ಪ್ರತಿಕ್ರಿಯೆಗಳು ನಿಯೋಜಿತ ಮಾದರಿಯನ್ನು ಅವಲಂಬಿಸಿರುತ್ತವೆ. ಕ್ಲೈಂಟ್ ವಿನಂತಿಗಳು ಮತ್ತು
ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ಲಾಗ್ ಮಾಡುತ್ತದೆ; ಆದ್ದರಿಂದ ಸೂಕ್ಷ್ಮ ಮಾಹಿತಿಯಿರುವ ಲಾಗ್‌ಗಳನ್ನು ಹಂಚಿಕೊಳ್ಳಬೇಡಿ.

### Microsoft Foundry ಮಾದರಿ ಸಂರಚನೆ

LangChain4j ಕ್ಲೈಂಟ್ Microsoft Foundry ಒದಗಿಸುವ Azure OpenAI v1-ಹೊಂದಾಣಿಕೆಯ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಅನ್ನು ಬಳಸುತ್ತದೆ:
Microsoft Foundry:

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

`AZURE_OPENAI_DEPLOYMENT` ಮಾದರಿಗೆ ನೀಡಲಾದ ಹೆಸರಿಗೆ ಹೊಂದಿಕೆಯಾಗಿರಬೇಕು; ಅದು ಮೂಲ ಮಾದರಿಯ ಹೆಸರಿಗಿಂತ
ಭಿನ್ನವಾಗಿರಬಹುದು.

## ಅವಲಂಬನೆಗಳು

ಯೋಜನೆಗೆ ಕೆಳಗಿನ ಪ್ರಮುಖ ಅವಲಂಬನೆಗಳು ಅಗತ್ಯವಿವೆ:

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

ಸರ್ವರ್ Streamable HTTP ಸಾರಿಗೆಗೆ ಬದಲಾಗುತ್ತದೆ `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## ಯೋಜನೆಯನ್ನು ನಿರ್ಮಿಸಿ

Maven ಬಳಸಿ ಯೋಜನೆಯನ್ನು ನಿರ್ಮಿಸಿ:
```bash
./mvnw clean verify
```

Windows ನಲ್ಲಿ, ಚಾಲನೆ ಮಾಡಿ `.\mvnw.cmd clean verify`. ಪರೀಕ್ಷೆಗಳು ಯಾದೃಚ್ಛಿಕ ಲೂಪ್‌ಬ್ಯಾಕ್
ಪೋರ್ಟ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತವೆ ಮತ್ತು ಪ್ರತಿಯೊಂದು ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಟೂಲ್ ಅನ್ನು ಕಂಡುಹಿಡಿದು ಕರೆ ಮಾಡಲು MCP Java SDK 2.2.0 ಹಾಗೂ LangChain4j 1.24.1 ಅನ್ನು ಬಳಸುತ್ತವೆ.
ಪ್ರತಿಯೊಂದು ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಟೂಲ್.
ಕ್ಲೌಡ್ ರುಜುವಾತುಗಳ ಅಗತ್ಯವಿಲ್ಲ. Microsoft Foundry ಯ ಲೈವ್ ಕರೆಗಳು
ಪ್ರತ್ಯೇಕ, ರುಜುವಾತುಗಳನ್ನು ಅವಲಂಬಿಸಿರುವ ಹಂತವಾಗಿಯೇ ಉಳಿಯುತ್ತವೆ.

ಸರ್ವರ್ ಇಲ್ಲಿ ಬಿಂಧ್ ಆಗುತ್ತದೆ `127.0.0.1` ಮತ್ತು Host ಹಾಗೂ Origin ಹೆಡರ್‌ಗಳನ್ನು
ಲೂಪ್‌ಬ್ಯಾಕ್ ಅನುಮತಿಪಟ್ಟಿಗಳ ವಿರುದ್ಧ ಪರಿಶೀಲಿಸುತ್ತದೆ. ಪ್ರತಿ ವಿನಂತಿಯೂ ತನ್ನದೇ ಆವೃತ್ತಿ ಮತ್ತು ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಹೊಂದಿರುತ್ತದೆ.

## ಸರ್ವರ್ ಅನ್ನು ಚಾಲನೆ ಮಾಡಿ

### Java ಬಳಸಿ

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### MCP Inspector ಬಳಸಿ

MCP ಸೇವೆಗಳೊಂದಿಗೆ ಸಂವಹನ ನಡೆಸಲು MCP Inspector ಒಂದು ಉಪಯುಕ್ತ ಸಾಧನವಾಗಿದೆ. ಈ ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಸೇವೆಯೊಂದಿಗೆ ಅದನ್ನು ಬಳಸಲು:

1. **MCP Inspector ಅನ್ನು ಸ್ಥಾಪಿಸಿ ಮತ್ತು ಚಾಲನೆ ಮಾಡಿ** ಹೊಸ ಟರ್ಮಿನಲ್ ವಿಂಡೋದಲ್ಲಿ:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **ವೆಬ್ UI ತೆರೆಯಿರಿ** ಅಪ್ಲಿಕೇಶನ್ ತೋರಿಸುವ URL ಅನ್ನು ಕ್ಲಿಕ್ ಮಾಡುವ ಮೂಲಕ (ಸಾಮಾನ್ಯವಾಗಿ http://localhost:6274)

3. **ಸಂಪರ್ಕವನ್ನು ಸಂರಚಿಸಿ**:
   - ಸಾರಿಗೆ ಪ್ರಕಾರವನ್ನು "Streamable HTTP" ಎಂದು ಹೊಂದಿಸಿ
   - ಚಾಲನೆಯಲ್ಲಿರುವ ನಿಮ್ಮ ಸರ್ವರ್‌ನ MCP ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗೆ URL ಹೊಂದಿಸಿ: `http://127.0.0.1:8080/mcp`
   - "Connect" ಕ್ಲಿಕ್ ಮಾಡಿ

4. **ಟೂಲ್‌ಗಳನ್ನು ಬಳಸಿ**:
   - ಲಭ್ಯವಿರುವ ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಕಾರ್ಯಾಚರಣೆಗಳನ್ನು ನೋಡಲು "List Tools" ಕ್ಲಿಕ್ ಮಾಡಿ
   - ಒಂದು ಟೂಲ್ ಆಯ್ಕೆಮಾಡಿ, ಕಾರ್ಯಾಚರಣೆಯನ್ನು ನಡೆಸಲು "Run Tool" ಕ್ಲಿಕ್ ಮಾಡಿ

ಕೆಳಗಿನ ಐತಿಹಾಸಿಕ Inspector v0.10.2 ಸ್ಕ್ರೀನ್‌ಶಾಟ್ ಫಲಿತಾಂಶವೊಂದನ್ನಷ್ಟೇ `divide`
ತೋರಿಸುತ್ತದೆ. ಅದರ SSE ಸಾರಿಗೆ ಮತ್ತು `/sse` URL ಮೇಲಿನ ಪ್ರಸ್ತುತ ಸಂರಚನೆಯಲ್ಲಿರುವುದಲ್ಲ.

![ಹಳೆಯ Inspector ನಲ್ಲಿ 1 ಅನ್ನು 2 ರಿಂದ ಭಾಗಿಸಿದಾಗ ಯಶಸ್ವಿ ಫಲಿತಾಂಶ 0.50 ಎಂದು ತೋರಿಸಲಾಗಿದೆ.](../../../../../../translated_images/kn/tool.c75a0b2380efcf1a.webp)

ಪ್ರಸ್ತುತ ಪ್ರೋಟೋಕಾಲ್ ಅನ್ನು ನಿರ್ಣಾಯಕವಾಗಿ CLI ಮೂಲಕ ಪರಿಶೀಲಿಸಲು, ಪ್ರೋಟೋಕಾಲ್ ಯುಗವನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ಸೂಚಿಸಿ:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

ಟೂಲ್ ಹಿಂತಿರುಗಿಸುವುದು `5.00 + 3.00 = 8.00`. ತಾತ್ಕಾಲಿಕ Inspector ಗುರಿಗಳು ಇಲ್ಲದಿದ್ದರೆ
ಹಳೆಯ ಪ್ರೋಟೋಕಾಲ್ ಯುಗಕ್ಕೆ ಪೂರ್ವನಿಯೋಜಿತವಾಗುತ್ತವೆ.

### Docker ಬಳಸಿ

ಕಂಟೇನರ್‌ನಲ್ಲಿ ನಿಯೋಜಿಸಲು ಯೋಜನೆಯಲ್ಲಿ Dockerfile ಸೇರಿಸಲಾಗಿದೆ:

1. **Docker ಇಮೇಜ್ ನಿರ್ಮಿಸಿ**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Docker ಕಂಟೇನರ್ ಚಾಲನೆ ಮಾಡಿ**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

ಇದರಿಂದ:
- Maven 3.9.16 ಮತ್ತು Eclipse Temurin 25 ಬಳಸಿ ಬಹು-ಹಂತದ Docker ಇಮೇಜ್ ನಿರ್ಮಿಸಲಾಗುತ್ತದೆ
- ಆಪ್ಟಿಮೈಸ್ ಮಾಡಿದ ಕಂಟೇನರ್ ಇಮೇಜ್ ರಚಿಸಲಾಗುತ್ತದೆ
- ಸೇವೆಯನ್ನು 8080 ಪೋರ್ಟ್‌ನಲ್ಲಿ ಬಹಿರಂಗಪಡಿಸಲಾಗುತ್ತದೆ
- ಕಂಟೇನರ್ ಒಳಗೆ MCP ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಸೇವೆ ಪ್ರಾರಂಭವಾಗುತ್ತದೆ

ಸೇವೆಯನ್ನು ಇಲ್ಲಿ ಪ್ರವೇಶಿಸಬಹುದು `http://localhost:8080` ಕಂಟೇನರ್ ಚಾಲನೆಯಲ್ಲಿರುವಾಗ.
`SERVER_ADDRESS` ಕಂಟೇನರ್ ಪೋರ್ಟ್ ಫಾರ್ವರ್ಡಿಂಗ್‌ಗೆ ಅವಕಾಶ ನೀಡುತ್ತದೆ; ಪ್ರಕಟಿತ ಹೋಸ್ಟ್ ಪೋರ್ಟ್
ಲೂಪ್‌ಬ್ಯಾಕ್‌ಗೆ ಮಾತ್ರ ಸೀಮಿತವಾಗಿರುತ್ತದೆ. ಸ್ಥಳೀಯವಲ್ಲದ ನಿಯೋಜನೆಗೆ ಮೊದಲು ಅನುಮತಿಪಟ್ಟಿಗಳು ಮತ್ತು ದೃಢೀಕರಣವನ್ನು ಪರಿಶೀಲಿಸಿ.
ಕಂಟೇನರ್ ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆ Maven ಪರೀಕ್ಷೆಗಳಿಂದ ಪ್ರತ್ಯೇಕವಾಗಿದೆ.

## ದೋಷನಿವಾರಣೆ

### ಸಾಮಾನ್ಯ ಮಾದರಿ ಸಂಪರ್ಕದ ಸಮಸ್ಯೆಗಳು

1. **ದೃಢೀಕರಣ ದೋಷಗಳು**: ಇದನ್ನು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ `AZURE_OPENAI_API_KEY` ಇದು ಸೇರಿರುವ
   ಸಂಪನ್ಮೂಲವನ್ನು ಗುರುತಿಸುವುದು `AZURE_OPENAI_ENDPOINT`.
2. **ನಿಯೋಜನೆ ಕಂಡುಬಂದಿಲ್ಲ**: ಇದನ್ನು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ `AZURE_OPENAI_DEPLOYMENT` ನಿಖರವಾಗಿ ಹೊಂದಿಕೆಯಾಗುತ್ತದೆ
   Microsoft Foundry ಯಲ್ಲಿರುವ ನಿಯೋಜನೆಯ ಹೆಸರಿಗೆ.
3. **ದರ ಮಿತಿ**: ನಿಯೋಜನೆಯ ಕೋಟಾವನ್ನು ಪರಿಶೀಲಿಸಿ ಮತ್ತು ಸೇವೆಯು ಹಿಂತಿರುಗಿಸಿದ
   ಮಧ್ಯಂತರದ ನಂತರ ಮರುಪ್ರಯತ್ನಿಸಿ.
4. **ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಸಂಪರ್ಕ ನಿರಾಕರಿಸಲಾಗಿದೆ**: ಸರ್ವರ್ ಪೋರ್ಟ್‌ನಲ್ಲಿ ಚಾಲನೆಯಲ್ಲಿದೆ ಎಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ
   8080. LangChain4j ಕ್ಲೈಂಟ್ ಬಳಸುವುದು `localhost`, ಆದರೆ ಸರ್ವರ್ ಕೇಳುತ್ತಿರುವುದು
   IPv4 ಲೂಪ್‌ಬ್ಯಾಕ್ (`127.0.0.1`). ಒಂದು ವೇಳೆ `localhost` ನಿಮ್ಮ ಗಣಕದಲ್ಲಿ IPv6 ವಿಳಾಸಕ್ಕೆ ಪರಿಹರಿಸಿದರೆ, Maven ಕ್ಲೈಂಟ್ ಪ್ರಾರಂಭಿಸುವ ಮೊದಲು IPv4 ಗೆ ಆದ್ಯತೆ ನೀಡುವಂತೆ Java ಅನ್ನು ಸಂರಚಿಸಿ:
   ನಿಮ್ಮ ಗಣಕದಲ್ಲಿ, Maven ಕ್ಲೈಂಟ್ ಪ್ರಾರಂಭಿಸುವ ಮೊದಲು IPv4 ಗೆ ಆದ್ಯತೆ ನೀಡುವಂತೆ Java ಅನ್ನು ಸಂರಚಿಸಿ:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   POSIX ಶೆಲ್‌ನಲ್ಲಿ, ಇದನ್ನು ಬಳಸಿ
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` ಬದಲಿಗೆ.

ಹೆಚ್ಚಿನ ಸಹಾಯಕ್ಕಾಗಿ, ನೋಡಿ
[LangChain4j ದಸ್ತಾವೇಜನ್ನು](https://github.com/langchain4j/langchain4j) ಮತ್ತು
[Microsoft Foundry ದಸ್ತಾವೇಜನ್ನು](https://learn.microsoft.com/azure/ai-foundry/).

## ನಿಮ್ಮ ತಿಳುವಳಿಕೆಯನ್ನು ಪರಿಶೀಲಿಸಿ

ಸ್ಥಳೀಯ ಪರೀಕ್ಷೆಯಲ್ಲಿ ಉತ್ತೀರ್ಣವಾಗಲು ಲೈವ್ ಮಾದರಿ ನಿಯೋಜನೆ ಅಗತ್ಯವೇ? ಇಲ್ಲ. Maven ಪರೀಕ್ಷೆಗಳು
ಸ್ಥಳೀಯ ಫಿಕ್ಚರ್‌ಗಳನ್ನು ಬಳಸುತ್ತವೆ; ಲೈವ್ ಮಾದರಿ ಕರೆಗಳಿಗೆ ಪ್ರತ್ಯೇಕ ರುಜುವಾತುಗಳು ಮತ್ತು ನಿಯೋಜನೆ ಅಗತ್ಯವಿದೆ.

## ಸಾರಾಂಶ

ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಸ್ಥಳೀಯ Streamable HTTP ಮೂಲಕ ಅಂಕಗಣಿತ ಟೂಲ್‌ಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ. ಆಫ್‌ಲೈನ್
ಪರೀಕ್ಷೆಗಳು ಐಚ್ಛಿಕ ಮಾದರಿ ಕ್ಲೈಂಟ್‌ನಿಂದ ಪ್ರತ್ಯೇಕವಾಗಿ MCP ಸೇವೆಯನ್ನು ಪರೀಕ್ಷಿಸುತ್ತವೆ.

## ಮುಂದೇನು

ಮುಂದುವರಿಯಿರಿ [ನಿಮ್ಮ ಮೊದಲ ಕ್ಲೈಂಟ್](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->