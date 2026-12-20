# അടിസ്ഥാന കാൽക്കുലേറ്റർ MCP സേവനം

> [!NOTE]
> ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Java 25 LTS ഉപയോഗിക്കുക (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0, LangChain4j 1.24.1 എന്നിവ.
> ഈ `MODERN` ട്രാൻസ്‌പോർട്ട് സ്വതന്ത്രമായ POST അഭ്യർത്ഥനകൾ ഇവിടെ നൽകുന്നു `/mcp`.

ഈ സേവനം Model Context Protocol വഴി അടിസ്ഥാന കാൽക്കുലേറ്റർ പ്രവർത്തനങ്ങൾ നൽകുന്നു (MCP) WebFlux Streamable HTTP ട്രാൻസ്‌പോർട്ട് ഉപയോഗിക്കുന്ന Spring Boot-ിലൂടെ. MCP നടപ്പാക്കലുകളെക്കുറിച്ച് പഠിക്കുന്ന തുടക്കക്കാർക്കുള്ള ലളിതമായ ഉദാഹരണമായാണ് ഇത് രൂപകൽപ്പന ചെയ്തിരിക്കുന്നത്.

കൂടുതൽ വിവരങ്ങൾക്ക്, കാണുക [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) റഫറൻസ് ഡോക്യുമെന്റേഷൻ.

## നിങ്ങൾ പഠിക്കുന്നത്

ഒരു പ്രാദേശിക കാൽക്കുലേറ്റർ സെർവർ നിർമ്മിക്കുക, അതിന്റെ ടൂളുകൾ കണ്ടെത്തുക, കൂടാതെ
ഓഫ്‌ലൈൻ പ്രോട്ടോക്കോൾ പരിശോധനയും മോഡൽ അധിഷ്ഠിത ക്ലയന്റും തമ്മിലുള്ള വ്യത്യാസം മനസ്സിലാക്കുക.

## മുൻവ്യവസ്ഥകൾ

പരിശോധിക്കുക [ആദ്യ സെർവർ പാഠം](../../../01-first-server/README.md) കൂടാതെ
Java 25 ഇൻസ്റ്റാൾ ചെയ്യുക. ആവശ്യമെങ്കിൽ ഉൾപ്പെടുത്തിയിരിക്കുന്ന Maven wrapper Maven ഡൗൺലോഡ് ചെയ്യും.
Inspector-ന് Node.js 26.14.0 ആവശ്യമാണ്; ഐച്ഛിക മോഡൽ ക്ലയന്റിന് ഒരു
Microsoft Foundry ഡിപ്ലോയ്‌മെന്റും ക്രെഡൻഷ്യലുകളും കൂടി ആവശ്യമാണ്.

## അവലോകനം

ഈ സേവനം പ്രദർശിപ്പിക്കുന്നത്:
- Streamable HTTP ട്രാൻസ്‌പോർട്ടിനുള്ള പിന്തുണ (`/mcp` എൻഡ്‌പോയിന്റ്)
- Spring AI-യുടെ ഉപയോഗിച്ചുള്ള സ്വയമേവയുള്ള ടൂൾ രജിസ്ട്രേഷൻ `@Tool` അനോട്ടേഷൻ
- അടിസ്ഥാന കാൽക്കുലേറ്റർ ഫംഗ്ഷനുകൾ:
  - സങ്കലനം, വ്യവകലനം, ഗുണനം, ഹരണം
  - ഘാതം കണക്കാക്കലും വർഗമൂലവും
  - മോഡുലസ് (ശിഷ്ടം) കൂടാതെ പൂർണ്ണമൂല്യം
  - പ്രവർത്തനങ്ങളുടെ വിവരണങ്ങൾക്കുള്ള സഹായ ഫംഗ്ഷൻ

## സേവനം ഉപയോഗിക്കുക

MCP പ്രോട്ടോക്കോൾ വഴി സേവനം നൽകുന്ന API എൻഡ്‌പോയിന്റുകൾ ഇവയാണ്:

- `add(a, b)`: രണ്ട് സംഖ്യകൾ കൂട്ടുക
- `subtract(a, b)`: ആദ്യ സംഖ്യയിൽ നിന്ന് രണ്ടാമത്തെ സംഖ്യ കുറയ്ക്കുക
- `multiply(a, b)`: രണ്ട് സംഖ്യകൾ ഗുണിക്കുക
- `divide(a, b)`: ആദ്യ സംഖ്യയെ രണ്ടാമത്തെ സംഖ്യകൊണ്ട് ഹരിക്കുക (പൂജ്യം ആണോയെന്ന് പരിശോധിച്ച്)
- `power(base, exponent)`: ഒരു സംഖ്യയുടെ ഘാതം കണക്കാക്കുക
- `squareRoot(number)`: ഒരു സംഖ്യയുടെ വർഗമൂലം കണക്കാക്കുക (ഋണസംഖ്യയാണോയെന്ന് പരിശോധിച്ച്)
- `modulus(a, b)`: ഹരിക്കുമ്പോഴുള്ള ശിഷ്ടം കണക്കാക്കുക
- `absolute(number)`: പൂർണ്ണമൂല്യം കണക്കാക്കുക
- `help()`: ലഭ്യമായ പ്രവർത്തനങ്ങളെക്കുറിച്ചുള്ള വിവരങ്ങൾ നേടുക

## ടെസ്റ്റ് ക്ലയന്റ്

ഒരു ലളിതമായ ടെസ്റ്റ് ക്ലയന്റ് ഉൾപ്പെടുത്തിയിട്ടുണ്ട് `com.microsoft.mcp.sample.client` പാക്കേജിൽ. ഈ `SDKClient` ക്ലാസ് കാൽക്കുലേറ്റർ സേവനത്തിലെ ലഭ്യമായ പ്രവർത്തനങ്ങൾ കാണിച്ചുതരുന്നു.

## LangChain4j ക്ലയന്റ് ഉപയോഗിക്കുക

പ്രോജക്റ്റിൽ ഒരു LangChain4j ഉദാഹരണ ക്ലയന്റ് ഉൾപ്പെടുത്തിയിട്ടുണ്ട്
`com.microsoft.mcp.sample.client.LangChain4jClient` അത് കാണിച്ചുതരുന്നത്
ഒരു Microsoft Foundry മോഡലുമായി കാൽക്കുലേറ്റർ സേവനം സംയോജിപ്പിക്കുന്നതെങ്ങനെ എന്നതാണ്.

### മുൻവ്യവസ്ഥകൾ

1. ഒരു Microsoft Foundry റിസോഴ്‌സ് സൃഷ്ടിച്ച്, സജീവമായ ഒരു മോഡൽ ഡിപ്ലോയ് ചെയ്യുക, ഉദാഹരണത്തിന്
   `gpt-5.1`.
2. മോഡൽ എൻഡ്‌പോയിന്റും API കീയും ഡിപ്ലോയ്‌മെന്റ് പേരും സജ്ജമാക്കുക:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   PowerShell-ൽ, ഉപയോഗിക്കുക:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. പരിശോധിക്കുക
   [Microsoft Foundry മോഡൽ വിരമിക്കൽ ഷെഡ്യൂൾ](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   ഡിപ്ലോയ്‌മെന്റ് തിരഞ്ഞെടുക്കുന്നതിന് മുമ്പ്.
4. കാൽക്കുലേറ്റർ സെർവർ പ്രവർത്തിക്കുന്നത് ഉറപ്പാക്കുക `localhost:8080`.

### LangChain4j ക്ലയന്റ് പ്രവർത്തിപ്പിക്കുക

ഈ ഉദാഹരണം കാണിച്ചുതരുന്നത്:
- Streamable HTTP ട്രാൻസ്‌പോർട്ട് വഴി കാൽക്കുലേറ്റർ MCP സെർവറുമായി ബന്ധിപ്പിക്കൽ (`http://localhost:8080/mcp`)
- കാൽക്കുലേറ്റർ പ്രവർത്തനങ്ങൾ ഉപയോഗിക്കുന്ന ഒരു ചാറ്റ് ബോട്ട് സൃഷ്ടിക്കാൻ LangChain4j ഉപയോഗിക്കൽ
- ഡിപ്ലോയ് ചെയ്ത Microsoft Foundry മോഡലുമായി സംയോജിപ്പിക്കൽ

പ്രവർത്തനക്ഷമത കാണിക്കാൻ ക്ലയന്റ് ഇനിപ്പറയുന്ന മാതൃകാ ചോദ്യങ്ങൾ അയയ്ക്കുന്നു:
1. രണ്ട് സംഖ്യകളുടെ തുക കണക്കാക്കൽ
2. ഒരു സംഖ്യയുടെ വർഗമൂലം കണ്ടെത്തൽ
3. ലഭ്യമായ കാൽക്കുലേറ്റർ പ്രവർത്തനങ്ങളെക്കുറിച്ചുള്ള സഹായവിവരം നേടൽ

സെർവർ പ്രവർത്തിക്കുമ്പോൾ, ഈ പ്രോജക്റ്റ് ഡയറക്ടറിയിൽ രണ്ടാമത്തെ ടെർമിനൽ തുറന്ന്
ക്ലയന്റ് പ്രവർത്തിപ്പിക്കുക. ക്ലയന്റ് ടെസ്റ്റ് സോഴ്‌സുകളിലായതിനാൽ അതിന് ടെസ്റ്റ്
ക്ലാസ്‌പാത്ത് ആവശ്യമാണ്:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

PowerShell-ൽ, ഉപയോഗിക്കുക:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

മോഡൽ കാൽക്കുലേറ്റർ ടൂളുകൾ എങ്ങനെ ഉപയോഗിക്കുന്നു എന്ന് കാണാൻ കൺസോൾ ഔട്ട്പുട്ട് പരിശോധിക്കുക.
പ്രതികരണങ്ങൾ ഡിപ്ലോയ് ചെയ്ത മോഡലിനെ ആശ്രയിച്ചിരിക്കും. ക്ലയന്റ് അഭ്യർത്ഥനകളും
പ്രതികരണങ്ങളും ലോഗ് ചെയ്യുന്നു; അതിനാൽ സെൻസിറ്റീവ് വിവരങ്ങളുള്ള ലോഗുകൾ പങ്കിടരുത്.

### Microsoft Foundry മോഡൽ കോൺഫിഗറേഷൻ

LangChain4j ക്ലയന്റ് Microsoft Foundry നൽകുന്ന Azure OpenAI v1-അനുയോജ്യമായ എൻഡ്‌പോയിന്റ് ഉപയോഗിക്കുന്നു:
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

`AZURE_OPENAI_DEPLOYMENT` മോഡലിന് നൽകിയ പേരുമായി പൊരുത്തപ്പെടണം
ഡിപ്ലോയ് ചെയ്യുമ്പോൾ; അത് അടിസ്ഥാന മോഡലിന്റെ പേരിൽനിന്ന് വ്യത്യസ്തമായിരിക്കാം.

## ആശ്രിതത്വങ്ങൾ

പ്രോജക്റ്റിന് താഴെപ്പറയുന്ന പ്രധാന ആശ്രിതത്വങ്ങൾ ആവശ്യമാണ്:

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

സെർവർ Streamable HTTP ട്രാൻസ്‌പോർട്ടിലേക്ക് മാറുന്നത് `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## പ്രോജക്റ്റ് നിർമ്മിക്കുക

Maven ഉപയോഗിച്ച് പ്രോജക്റ്റ് നിർമ്മിക്കുക:
```bash
./mvnw clean verify
```

Windows-ൽ, പ്രവർത്തിപ്പിക്കുക `.\mvnw.cmd clean verify`. ടെസ്റ്റുകൾ ഒരു ക്രമരഹിത ലൂപ്പ്ബാക്ക് പോർട്ട് ആരംഭിക്കുകയും MCP Java SDK 2.2.0, LangChain4j 1.24.1 എന്നിവ ഉപയോഗിച്ച് കണ്ടെത്തി വിളിക്കുകയും ചെയ്യുന്നു
എല്ലാ കാൽക്കുലേറ്റർ ടൂളുകളും.
എല്ലാ കാൽക്കുലേറ്റർ ടൂളുകളും.
ക്ലൗഡ് ക്രെഡൻഷ്യലുകൾ ആവശ്യമില്ല. Microsoft Foundry-യിലേക്കുള്ള തത്സമയ അഭ്യർത്ഥനകൾ
ക്രെഡൻഷ്യലുകൾ ആവശ്യമായ വേറിട്ട ഘട്ടമായി തുടരുന്നു.

സെർവർ ബൈൻഡ് ചെയ്യുന്നത് `127.0.0.1` ലൂപ്പ്ബാക്ക് അനുവദനീയ പട്ടികകൾക്കെതിരെ Host, Origin ഹെഡറുകൾ സാധൂകരിക്കുന്നു. ഓരോ അഭ്യർത്ഥനയിലും അതിന്റേതായ പതിപ്പും കഴിവുകളും ഉൾപ്പെടുന്നു.
ലൂപ്പ്ബാക്ക് അനുവദനീയ പട്ടികകൾക്കെതിരെ Host, Origin ഹെഡറുകൾ സാധൂകരിക്കുന്നു. ഓരോ അഭ്യർത്ഥനയിലും അതിന്റേതായ പതിപ്പും കഴിവുകളും ഉൾപ്പെടുന്നു.

## സെർവർ പ്രവർത്തിപ്പിക്കുക

### Java ഉപയോഗിക്കുക

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### MCP Inspector ഉപയോഗിക്കുക

MCP സേവനങ്ങളുമായി ഇടപഴകാൻ സഹായിക്കുന്ന ഒരു ഉപകരണമാണ് MCP Inspector. ഈ കാൽക്കുലേറ്റർ സേവനത്തോടൊപ്പം ഇത് ഉപയോഗിക്കാൻ:

1. **MCP Inspector ഇൻസ്റ്റാൾ ചെയ്ത് പ്രവർത്തിപ്പിക്കുക** പുതിയ ടെർമിനൽ വിൻഡോയിൽ:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **വെബ് UI തുറക്കുക** ആപ്പ് കാണിക്കുന്ന URL ക്ലിക്കുചെയ്ത് (സാധാരണയായി http://localhost:6274)

3. **കണക്ഷൻ കോൺഫിഗർ ചെയ്യുക**:
   - ട്രാൻസ്‌പോർട്ട് തരം "Streamable HTTP" ആയി സജ്ജമാക്കുക
   - പ്രവർത്തിക്കുന്ന സെർവറിന്റെ MCP എൻഡ്‌പോയിന്റിലേക്ക് URL സജ്ജമാക്കുക: `http://127.0.0.1:8080/mcp`
   - "Connect" ക്ലിക്കുചെയ്യുക

4. **ടൂളുകൾ ഉപയോഗിക്കുക**:
   - ലഭ്യമായ കാൽക്കുലേറ്റർ പ്രവർത്തനങ്ങൾ കാണാൻ "List Tools" ക്ലിക്കുചെയ്യുക
   - ഒരു ടൂൾ തിരഞ്ഞെടുത്ത് പ്രവർത്തനം നടത്താൻ "Run Tool" ക്ലിക്കുചെയ്യുക

താഴെ കാണുന്ന പഴയ Inspector v0.10.2 സ്ക്രീൻഷോട്ട് ഒരു `divide`
ഫലം മാത്രമാണ് കാണിക്കുന്നത്. അതിലെ SSE ട്രാൻസ്‌പോർട്ടും `/sse` URL-വും മുകളിലെ നിലവിലെ സജ്ജീകരണമല്ല.

![വിജയകരമായി 0.50 ലഭിച്ച, 1-നെ 2-ൽ ഹരിക്കുന്ന പഴയ Inspector ദൃശ്യം.](../../../../../../translated_images/ml/tool.c75a0b2380efcf1a.webp)

നിലവിലെ പ്രോട്ടോക്കോൾ ഉപയോഗിച്ച് നിർണയാത്മകമായ CLI പരിശോധന നടത്താൻ, പ്രോട്ടോക്കോൾ കാലഘട്ടം വ്യക്തമായി നൽകുക:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

ടൂൾ നൽകുന്നത് `5.00 + 3.00 = 8.00`. അല്ലാത്തപക്ഷം താൽക്കാലിക Inspector ലക്ഷ്യങ്ങൾ
പഴയ പ്രോട്ടോക്കോൾ കാലഘട്ടത്തിലേക്ക് ഡിഫോൾട്ടാകും.

### Docker ഉപയോഗിക്കുക

കണ്ടെയ്‌നർ രൂപത്തിലുള്ള ഡിപ്ലോയ്‌മെന്റിനായി പ്രോജക്റ്റിൽ Dockerfile ഉൾപ്പെടുത്തിയിട്ടുണ്ട്:

1. **Docker ഇമേജ് നിർമ്മിക്കുക**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Docker കണ്ടെയ്‌നർ പ്രവർത്തിപ്പിക്കുക**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

ഇത് ചെയ്യുന്നത്:
- Maven 3.9.16, Eclipse Temurin 25 എന്നിവ ഉപയോഗിച്ച് മൾട്ടി-സ്റ്റേജ് Docker ഇമേജ് നിർമ്മിക്കുന്നു
- ഒപ്റ്റിമൈസ് ചെയ്ത കണ്ടെയ്‌നർ ഇമേജ് സൃഷ്ടിക്കുന്നു
- സേവനം പോർട്ട് 8080-ൽ ലഭ്യമാക്കുന്നു
- കണ്ടെയ്‌നറിനുള്ളിൽ MCP കാൽക്കുലേറ്റർ സേവനം ആരംഭിക്കുന്നു

സേവനം ഇവിടെ ലഭ്യമാകും `http://localhost:8080` കണ്ടെയ്‌നർ പ്രവർത്തിച്ചുതുടങ്ങിയാൽ.
`SERVER_ADDRESS` കണ്ടെയ്‌നർ പോർട്ട് ഫോർവേഡിംഗ് അനുവദിക്കുന്നു; പ്രസിദ്ധീകരിച്ച ഹോസ്റ്റ് പോർട്ട്
ലൂപ്പ്ബാക്കിൽ മാത്രമേ ലഭ്യമാകൂ. പ്രാദേശികമല്ലാത്ത ഡിപ്ലോയ്‌മെന്റിന് മുമ്പ് അനുവദനീയ പട്ടികകളും അംഗീകാര ക്രമീകരണങ്ങളും പരിശോധിക്കുക.
കണ്ടെയ്‌നർ പ്രവർത്തിപ്പിക്കൽ Maven ടെസ്റ്റുകളിൽ നിന്ന് വേറിട്ടതാണ്.

## പ്രശ്നപരിഹാരം

### മോഡൽ കണക്ഷനിലെ സാധാരണ പ്രശ്നങ്ങൾ

1. **പ്രാമാണീകരണ പിശകുകൾ**: ഉറപ്പാക്കുക `AZURE_OPENAI_API_KEY` ഇതുമായി ബന്ധപ്പെട്ടതാണ്
   ഇതിലൂടെ തിരിച്ചറിയുന്ന റിസോഴ്‌സ് `AZURE_OPENAI_ENDPOINT`.
2. **ഡിപ്ലോയ്‌മെന്റ് കണ്ടെത്തിയില്ല**: ഉറപ്പാക്കുക `AZURE_OPENAI_DEPLOYMENT` കൃത്യമായി പൊരുത്തപ്പെടുന്നു
   Microsoft Foundry-യിലെ ഡിപ്ലോയ്‌മെന്റ് പേരുമായി.
3. **നിരക്ക് പരിധി**: ഡിപ്ലോയ്‌മെന്റ് ക്വോട്ട പരിശോധിച്ച്, സേവനം നൽകുന്ന ഇടവേളയ്ക്ക് ശേഷം വീണ്ടും ശ്രമിക്കുക
   സേവനം നൽകുന്ന ഇടവേളയ്ക്ക് ശേഷം വീണ്ടും ശ്രമിക്കുക.
4. **കാൽക്കുലേറ്റർ കണക്ഷൻ നിരസിച്ചു**: സെർവർ പോർട്ടിൽ പ്രവർത്തിക്കുന്നുണ്ടെന്ന് ഉറപ്പാക്കുക
   8080. LangChain4j ക്ലയന്റ് ഉപയോഗിക്കുന്നത് `localhost`, സെർവർ കേൾക്കുന്നത്
   IPv4 ലൂപ്പ്ബാക്കിലാണ് (`127.0.0.1`). എങ്കിൽ `localhost` നിങ്ങളുടെ മെഷീനിൽ IPv6-ലേക്ക് പരിഹരിക്കപ്പെടുന്നു
   Maven ക്ലയന്റ് ആരംഭിക്കുന്നതിന് മുമ്പ് Java-യെ IPv4-ന് മുൻഗണന നൽകുന്നവിധം കോൺഫിഗർ ചെയ്യുക:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   POSIX ഷെല്ലിൽ, ഉപയോഗിക്കുക
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` പകരം.

കൂടുതൽ സഹായത്തിന്, കാണുക
[LangChain4j ഡോക്യുമെന്റേഷൻ](https://github.com/langchain4j/langchain4j) കൂടാതെ
[Microsoft Foundry ഡോക്യുമെന്റേഷൻ](https://learn.microsoft.com/azure/ai-foundry/).

## നിങ്ങളുടെ ധാരണ പരിശോധിക്കുക

വിജയകരമായ ഒരു പ്രാദേശിക ടെസ്റ്റിന് തത്സമയ മോഡൽ ഡിപ്ലോയ്‌മെന്റ് ആവശ്യമാണോ? ഇല്ല. Maven ടെസ്റ്റുകൾ
പ്രാദേശിക ഫിക്‌സ്ചറുകൾ ഉപയോഗിക്കുന്നു; തത്സമയ മോഡൽ അഭ്യർത്ഥനകൾക്ക് വേറിട്ട ക്രെഡൻഷ്യലുകളും ഡിപ്ലോയ്‌മെന്റും ആവശ്യമാണ്.

## സംഗ്രഹം

കാൽക്കുലേറ്റർ പ്രാദേശിക Streamable HTTP വഴി ഗണിത ടൂളുകൾ നൽകുന്നു. ഓഫ്‌ലൈൻ
ടെസ്റ്റുകൾ MCP സേവനത്തെ ഐച്ഛിക മോഡൽ ക്ലയന്റിൽനിന്ന് വേർതിരിച്ച് പരിശോധിക്കുന്നു.

## അടുത്തതായി

തുടരുക [നിങ്ങളുടെ ആദ്യ ക്ലയന്റ്](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->