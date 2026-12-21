# សេវា MCP ម៉ាស៊ីនគិតលេខមូលដ្ឋាន

> [!NOTE]
> មេរៀននេះផ្អែកលើ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> ប្រើ Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 និង LangChain4j 1.24.1។
> ការ `MODERN` ដឹកជញ្ជូនបម្រើសំណើ POST ដាច់ដោយឡែកនៅ `/mcp`.

សេវានេះផ្ដល់ប្រតិបត្តិការម៉ាស៊ីនគិតលេខមូលដ្ឋានតាមរយៈ Model Context Protocol (MCP) ដោយប្រើ Spring Boot ជាមួយការដឹកជញ្ជូន WebFlux Streamable HTTP។ វាត្រូវបានរៀបចំជាឧទាហរណ៍សាមញ្ញសម្រាប់អ្នកចាប់ផ្ដើមរៀនអំពីការអនុវត្ត MCP។

សម្រាប់ព័ត៌មានបន្ថែម សូមមើល [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) ឯកសារយោង។

## អ្វីដែលអ្នកនឹងរៀន

បង្កើតម៉ាស៊ីនមេម៉ាស៊ីនគិតលេខក្នុងមូលដ្ឋាន ស្វែងរកឧបករណ៍របស់វា និងបែងចែករវាងការធ្វើតេស្តពិធីការ
ក្រៅបណ្ដាញ និងកម្មវិធីអតិថិជនដែលប្រើម៉ូដែល។

## តម្រូវការជាមុន

សូមពិនិត្យមើល [មេរៀនម៉ាស៊ីនមេដំបូង](../../../01-first-server/README.md) ហើយ
ដំឡើង Java 25។ Maven wrapper ដែលរួមបញ្ចូលនឹងទាញយក Maven នៅពេលចាំបាច់។
Inspector ត្រូវការ Node.js 26.14.0; កម្មវិធីអតិថិជនម៉ូដែលជាជម្រើសក៏ត្រូវការ
ការដាក់ឱ្យប្រើប្រាស់ និងព័ត៌មានសម្ងាត់របស់ Microsoft Foundry ផងដែរ។

## ទិដ្ឋភាពទូទៅ

សេវានេះបង្ហាញពី៖
- ការគាំទ្រការដឹកជញ្ជូន Streamable HTTP (`/mcp` ចំណុចបញ្ចប់)
- ការចុះឈ្មោះឧបករណ៍ដោយស្វ័យប្រវត្តិ ដោយប្រើ `@Tool` annotation របស់ Spring AI
- មុខងារម៉ាស៊ីនគិតលេខមូលដ្ឋាន៖
  - ការបូក ដក គុណ និងចែក
  - ការគណនាស្វ័យគុណ និងឫសការេ
  - សំណល់ពីការចែក (សំណល់) និងតម្លៃដាច់ខាត
  - មុខងារជំនួយសម្រាប់ការពិពណ៌នាប្រតិបត្តិការ

## ប្រើសេវា

សេវានេះបង្ហាញចំណុចបញ្ចប់ API ខាងក្រោមតាមរយៈពិធីការ MCP៖

- `add(a, b)`: បូកលេខពីរចូលគ្នា
- `subtract(a, b)`: ដកលេខទីពីរចេញពីលេខទីមួយ
- `multiply(a, b)`: គុណលេខពីរ
- `divide(a, b)`: ចែកលេខទីមួយនឹងលេខទីពីរ (ដោយពិនិត្យមើលករណីចែកនឹងសូន្យ)
- `power(base, exponent)`: គណនាស្វ័យគុណនៃចំនួនមួយ
- `squareRoot(number)`: គណនាឫសការេ (ដោយពិនិត្យមើលករណីចំនួនអវិជ្ជមាន)
- `modulus(a, b)`: គណនាសំណល់នៅពេលចែក
- `absolute(number)`: គណនាតម្លៃដាច់ខាត
- `help()`: ទទួលព័ត៌មានអំពីប្រតិបត្តិការដែលមាន

## កម្មវិធីអតិថិជនសម្រាប់ធ្វើតេស្ត

កម្មវិធីអតិថិជនសម្រាប់ធ្វើតេស្តសាមញ្ញមួយត្រូវបានដាក់បញ្ចូលក្នុងកញ្ចប់ `com.microsoft.mcp.sample.client` ។ ថ្នាក់ `SDKClient` នេះបង្ហាញពីប្រតិបត្តិការដែលមានរបស់សេវាម៉ាស៊ីនគិតលេខ។

## ប្រើកម្មវិធីអតិថិជន LangChain4j

គម្រោងនេះរួមបញ្ចូលឧទាហរណ៍កម្មវិធីអតិថិជន LangChain4j នៅក្នុង
`com.microsoft.mcp.sample.client.LangChain4jClient` ដែលបង្ហាញពីរបៀប
បញ្ចូលសេវាម៉ាស៊ីនគិតលេខជាមួយម៉ូដែល Microsoft Foundry។

### តម្រូវការជាមុន

1. បង្កើតធនធាន Microsoft Foundry ហើយដាក់ឱ្យប្រើប្រាស់ម៉ូដែលសកម្មមួយ ដូចជា
   `gpt-5.1`.
2. កំណត់ចំណុចបញ្ចប់ម៉ូដែល សោ API និងឈ្មោះការដាក់ឱ្យប្រើប្រាស់៖

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   ក្នុង PowerShell ប្រើ៖

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. ពិនិត្យមើល
   [កាលវិភាគបញ្ចប់ការគាំទ្រម៉ូដែល Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   មុនពេលជ្រើសរើសការដាក់ឱ្យប្រើប្រាស់។
4. ត្រូវប្រាកដថាម៉ាស៊ីនមេម៉ាស៊ីនគិតលេខកំពុងដំណើរការនៅលើ `localhost:8080`.

### ដំណើរការកម្មវិធីអតិថិជន LangChain4j

ឧទាហរណ៍នេះបង្ហាញពី៖
- ការតភ្ជាប់ទៅម៉ាស៊ីនមេ MCP ម៉ាស៊ីនគិតលេខតាមរយៈការដឹកជញ្ជូន Streamable HTTP (`http://localhost:8080/mcp`)
- ការប្រើ LangChain4j ដើម្បីបង្កើត chat bot ដែលប្រើប្រតិបត្តិការម៉ាស៊ីនគិតលេខ
- ការបញ្ចូលជាមួយម៉ូដែល Microsoft Foundry ដែលបានដាក់ឱ្យប្រើប្រាស់

កម្មវិធីអតិថិជនផ្ញើសំណួរគំរូខាងក្រោម ដើម្បីបង្ហាញមុខងារ៖
1. គណនាផលបូកនៃចំនួនពីរ
2. រកឫសការេនៃចំនួនមួយ
3. ទទួលព័ត៌មានជំនួយអំពីប្រតិបត្តិការម៉ាស៊ីនគិតលេខដែលមាន

នៅពេលម៉ាស៊ីនមេកំពុងដំណើរការ សូមបើក terminal ទីពីរក្នុងថតគម្រោងនេះ ហើយ
ដំណើរការកម្មវិធីអតិថិជន។ កម្មវិធីអតិថិជនស្ថិតក្នុងប្រភពតេស្ត ដូច្នេះវាត្រូវការ
classpath សម្រាប់តេស្ត៖

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

ក្នុង PowerShell ប្រើ៖

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

ពិនិត្យលទ្ធផលក្នុង console ដើម្បីមើលពីរបៀបដែលម៉ូដែលប្រើឧបករណ៍ម៉ាស៊ីនគិតលេខ។
ការឆ្លើយតបអាស្រ័យលើម៉ូដែលដែលបានដាក់ឱ្យប្រើប្រាស់។ កម្មវិធីអតិថិជនកត់ត្រាសំណើ និង
ការឆ្លើយតប ដូច្នេះកុំចែករំលែកកំណត់ហេតុដែលមានព័ត៌មានរសើប។

### ការកំណត់រចនាសម្ព័ន្ធម៉ូដែល Microsoft Foundry

កម្មវិធីអតិថិជន LangChain4j ប្រើចំណុចបញ្ចប់ដែលឆបគ្នាជាមួយ Azure OpenAI v1 ដែលផ្ដល់ដោយ
Microsoft Foundry៖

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

`AZURE_OPENAI_DEPLOYMENT` ត្រូវតែត្រូវគ្នានឹងឈ្មោះដែលបានកំណត់នៅពេលម៉ូដែលត្រូវបាន
ដាក់ឱ្យប្រើប្រាស់ ដែលអាចខុសពីឈ្មោះម៉ូដែលមូលដ្ឋាន។

## ភាពអាស្រ័យ

គម្រោងនេះត្រូវការភាពអាស្រ័យសំខាន់ៗដូចខាងក្រោម៖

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

ម៉ាស៊ីនមេប្ដូរទៅការដឹកជញ្ជូន Streamable HTTP ក្នុង `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## បង្កើតគម្រោង

បង្កើតគម្រោងដោយប្រើ Maven៖
```bash
./mvnw clean verify
```

នៅលើ Windows ដំណើរការ `.\mvnw.cmd clean verify`។ តេស្តចាប់ផ្ដើមច្រក loopback ចៃដន្យ
ហើយប្រើ MCP Java SDK 2.2.0 និង LangChain4j 1.24.1 ដើម្បីស្វែងរក និងហៅ
ឧបករណ៍ម៉ាស៊ីនគិតលេខទាំងអស់។
មិនត្រូវការព័ត៌មានសម្ងាត់ cloud ទេ។ ការហៅ Microsoft Foundry ផ្ទាល់នៅតែជា
ជំហានដាច់ដោយឡែកដែលត្រូវការព័ត៌មានសម្ងាត់។

ម៉ាស៊ីនមេចងភ្ជាប់ទៅ `127.0.0.1` ហើយផ្ទៀងផ្ទាត់បឋមកថា Host និង Origin ទល់នឹងបញ្ជីអនុញ្ញាត
loopback។ សំណើនីមួយៗមានកំណែ និងសមត្ថភាពផ្ទាល់ខ្លួន។

## ដំណើរការម៉ាស៊ីនមេ

### ប្រើ Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### ប្រើ MCP Inspector

MCP Inspector គឺជាឧបករណ៍មានប្រយោជន៍សម្រាប់ធ្វើអន្តរកម្មជាមួយសេវា MCP។ ដើម្បីប្រើវាជាមួយសេវាម៉ាស៊ីនគិតលេខនេះ៖

1. **ដំឡើង និងដំណើរការ MCP Inspector** ក្នុងផ្ទាំង terminal ថ្មី៖
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **ចូលទៅកាន់ចំណុចប្រទាក់អ្នកប្រើគេហទំព័រ** ដោយចុច URL ដែលកម្មវិធីបង្ហាញ (ជាទូទៅគឺ http://localhost:6274)

3. **កំណត់រចនាសម្ព័ន្ធការតភ្ជាប់**:
   - កំណត់ប្រភេទដឹកជញ្ជូនជា "Streamable HTTP"
   - កំណត់ URL ទៅចំណុចបញ្ចប់ MCP របស់ម៉ាស៊ីនមេដែលកំពុងដំណើរការ៖ `http://127.0.0.1:8080/mcp`
   - ចុច "Connect"

4. **ប្រើឧបករណ៍**:
   - ចុច "List Tools" ដើម្បីមើលប្រតិបត្តិការម៉ាស៊ីនគិតលេខដែលមាន
   - ជ្រើសរើសឧបករណ៍មួយ ហើយចុច "Run Tool" ដើម្បីប្រតិបត្តិប្រតិបត្តិការមួយ

រូបថតអេក្រង់ Inspector v0.10.2 ចាស់ខាងក្រោមបង្ហាញលទ្ធផល `divide`
តែប៉ុណ្ណោះ។ ការដឹកជញ្ជូន SSE និង `/sse` URL របស់វាមិនមែនជាការកំណត់បច្ចុប្បន្នខាងលើទេ។

![Inspector ជំនាន់ចាស់បង្ហាញការចែក 1 នឹង 2 ដោយទទួលបានលទ្ធផលជោគជ័យ 0.50។](../../../../../../translated_images/km/tool.c75a0b2380efcf1a.webp)

សម្រាប់ការត្រួតពិនិត្យ CLI នៃពិធីការបច្ចុប្បន្នដែលអាចធ្វើឡើងវិញបាន សូមបញ្ជាក់ជំនាន់ពិធីការយ៉ាងច្បាស់៖

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

ឧបករណ៍នឹងត្រឡប់ `5.00 + 3.00 = 8.00`។ គោលដៅ Inspector ដែលកំណត់ដោយឡែក នឹង
ប្រើជំនាន់ពិធីការចាស់ជាលំនាំដើម។

### ប្រើ Docker

គម្រោងនេះរួមបញ្ចូល Dockerfile សម្រាប់ការដាក់ឱ្យប្រើប្រាស់ក្នុង container៖

1. **បង្កើតរូបភាព Docker**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **ដំណើរការ Docker container**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

វានឹង៖
- បង្កើតរូបភាព Docker ច្រើនដំណាក់កាល ដោយប្រើ Maven 3.9.16 និង Eclipse Temurin 25
- បង្កើតរូបភាព container ដែលបានបង្កើនប្រសិទ្ធភាព
- បើកសេវានៅលើច្រក 8080
- ចាប់ផ្ដើមសេវាម៉ាស៊ីនគិតលេខ MCP នៅខាងក្នុង container

អ្នកអាចចូលប្រើសេវានៅ `http://localhost:8080` នៅពេល container កំពុងដំណើរការ។
`SERVER_ADDRESS` អនុញ្ញាតការបញ្ជូនបន្តច្រករបស់ container; ច្រក host ដែលបានបោះពុម្ព
នៅតែអាចចូលប្រើបានតែតាម loopback ប៉ុណ្ណោះ។ ពិនិត្យបញ្ជីអនុញ្ញាត និងការអនុញ្ញាតចូលប្រើ មុនពេលដាក់ឱ្យប្រើប្រាស់
នៅក្រៅម៉ាស៊ីនមូលដ្ឋាន។ ការដំណើរការ container ដាច់ដោយឡែកពីការធ្វើតេស្ត Maven។

## ការដោះស្រាយបញ្ហា

### បញ្ហាទូទៅក្នុងការតភ្ជាប់ម៉ូដែល

1. **កំហុសក្នុងការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ**: បញ្ជាក់ថា `AZURE_OPENAI_API_KEY` ស្ថិតនៅក្នុង
   ធនធានដែលកំណត់ដោយ `AZURE_OPENAI_ENDPOINT`.
2. **រកមិនឃើញការដាក់ឱ្យប្រើប្រាស់**: បញ្ជាក់ថា `AZURE_OPENAI_DEPLOYMENT` ត្រូវគ្នាយ៉ាងពិតប្រាកដនឹង
   ឈ្មោះការដាក់ឱ្យប្រើប្រាស់ក្នុង Microsoft Foundry។
3. **ការកំណត់អត្រា**: ពិនិត្យកូតាការដាក់ឱ្យប្រើប្រាស់ ហើយព្យាយាមម្ដងទៀតក្រោយចន្លោះពេល
   ដែលសេវាបានត្រឡប់មកវិញ។
4. **ការតភ្ជាប់ទៅម៉ាស៊ីនគិតលេខត្រូវបានបដិសេធ**: បញ្ជាក់ថាម៉ាស៊ីនមេកំពុងដំណើរការនៅលើច្រក
   8080. កម្មវិធីអតិថិជន LangChain4j ប្រើ `localhost`ខណៈពេលដែលម៉ាស៊ីនមេស្ដាប់នៅលើ
   loopback IPv4 (`127.0.0.1`)។ ប្រសិនបើ `localhost` ត្រូវបានដោះស្រាយទៅជា IPv6 នៅលើ
   ម៉ាស៊ីនរបស់អ្នក សូមកំណត់ Java ឱ្យអាទិភាព IPv4 មុនពេលចាប់ផ្ដើមកម្មវិធីអតិថិជន Maven៖

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   ក្នុង POSIX shell ប្រើ
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` ជំនួសវិញ។

សម្រាប់ជំនួយបន្ថែម សូមមើល
[ឯកសារ LangChain4j](https://github.com/langchain4j/langchain4j) និង
[ឯកសារ Microsoft Foundry](https://learn.microsoft.com/azure/ai-foundry/).

## ពិនិត្យការយល់ដឹងរបស់អ្នក

តើតេស្តក្នុងមូលដ្ឋានដែលជោគជ័យ ត្រូវការការដាក់ឱ្យប្រើប្រាស់ម៉ូដែលផ្ទាល់ដែរឬទេ? ទេ។ តេស្ត Maven
ប្រើទិន្នន័យសាកល្បងក្នុងមូលដ្ឋាន; ការហៅម៉ូដែលផ្ទាល់ត្រូវការព័ត៌មានសម្ងាត់ និងការដាក់ឱ្យប្រើប្រាស់ដាច់ដោយឡែក។

## សេចក្ដីសង្ខេប

ម៉ាស៊ីនគិតលេខបង្ហាញឧបករណ៍គណិតវិទ្យាតាមរយៈ Streamable HTTP ក្នុងមូលដ្ឋាន។ តេស្តក្រៅបណ្ដាញ
សាកល្បងសេវា MCP ដាច់ដោយឡែកពីកម្មវិធីអតិថិជនម៉ូដែលជាជម្រើស។

## ជំហានបន្ទាប់

បន្តទៅកាន់ [កម្មវិធីអតិថិជនដំបូងរបស់អ្នក](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->