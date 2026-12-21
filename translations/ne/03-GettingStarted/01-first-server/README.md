# MCP बाट सुरु गर्नुहोस्

यो पाठ निम्न संस्करणका लागि हो [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** सुरुआती। **अनुमानित समय:** सेटअपबाहेक ४५–९० मिनेट।
**पूर्वापेक्षा:** [आधारभूत अवधारणाहरू](../../01-CoreConcepts/README.md) र आधारभूत
तपाईंले रोजेको भाषामा प्रोग्रामिङ।

**यात्रा:** [अघिल्लो: आधारभूत अवधारणाहरू](../../01-CoreConcepts/README.md) |
[अर्को: क्लाइन्ट सिर्जना गर्नुहोस्](../02-client/README.md).

Model Context Protocol मा तपाईंका पहिलो चरणहरूमा स्वागत छ (MCP)! तपाईं MCP मा नयाँ हुनुहुन्छ वा आफ्नो बुझाइ अझ गहिरो बनाउन चाहनुहुन्छ, यो मार्गदर्शिकाले तपाईंलाई आवश्यक सेटअप र विकास प्रक्रियामा मार्गदर्शन गर्नेछ। MCP ले AI मोडेल र एप्लिकेसनहरूबीच सहज एकीकरण कसरी सम्भव बनाउँछ भन्ने कुरा तपाईंले जान्नुहुनेछ, साथै MCP-सञ्चालित समाधानहरू निर्माण र परीक्षण गर्न आफ्नो वातावरण छिटो तयार गर्न पनि सिक्नुहुनेछ।

> संक्षेपमा; यदि तपाईं AI एपहरू बनाउनुहुन्छ भने, तपाईंलाई थाहा छ कि आफ्नो LLM मा उपकरणहरू र अन्य स्रोतहरू थप्न सकिन्छ (ठूलो भाषा मोडेल)ताकि LLM अझ धेरै जानकारीयुक्त होस्। तर यदि ती उपकरणहरू र स्रोतहरू सर्भरमा राख्नुभयो भने, एप र सर्भरका क्षमताहरू कुनै पनि क्लाइन्टले प्रयोग गर्न सक्छ/LLM बिना।

## अवलोकन

यो पाठले तपाईंलाई आधारभूत MCP सर्भर निर्माण र परीक्षण गर्न मार्गदर्शन गर्छ।
अर्को पाठले यसमा जडान हुने क्लाइन्ट परिचय गराउँछ।

Model Context Protocol (MCP) एप्लिकेसनहरूले LLM हरूलाई कसरी सन्दर्भ उपलब्ध गराउँछन् भन्ने कुरालाई मानकीकृत गर्ने खुला प्रोटोकल हो। MCP लाई AI एप्लिकेसनका लागि USB-C पोर्टजस्तै सम्झनुहोस्—यसले AI मोडेलहरूलाई विभिन्न डेटा स्रोत र उपकरणहरूसँग जोड्ने मानकीकृत तरिका उपलब्ध गराउँछ।

## सिकाइका उद्देश्यहरू

यो पाठको अन्त्यसम्ममा, तपाईंले निम्न काम गर्न सक्नुहुनेछ:

- C मा MCP का लागि विकास वातावरणहरू सेटअप गर्ने#, Java, Python, TypeScript र Rust
- भाषाअनुसारका उपकरण र स्रोतहरू भएको स्थानीय MCP सर्भर बनाउने
- सर्भर परीक्षण गर्ने र सामान्य सेटअप समस्याहरू समाधान गर्ने

## आफ्नो MCP वातावरण सेटअप गर्ने

MCP सँग काम सुरु गर्नुअघि आफ्नो विकास वातावरण तयार गर्नु र आधारभूत कार्यप्रवाह बुझ्नु महत्त्वपूर्ण हुन्छ। MCP प्रयोग गर्दा सहज सुरुआत सुनिश्चित गर्न यो खण्डले प्रारम्भिक सेटअपका चरणहरूमा मार्गदर्शन गर्नेछ।

### पूर्वापेक्षाहरू

MCP विकासमा लाग्नुअघि, तपाईंसँग निम्न कुरा छन् भनी सुनिश्चित गर्नुहोस्:

- **विकास वातावरण**: तपाईंले रोजेको भाषाका लागि (C#, Java, Python, TypeScript वा Rust)
- **IDE/सम्पादक**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm वा कुनै पनि आधुनिक कोड सम्पादक
- **प्याकेज व्यवस्थापकहरू**: NuGet, Maven/Gradle, pip, npm/yarn वा Cargo
- **API कुञ्जीहरू**: स्थानीय सर्भरका लागि आवश्यक छैन। AI
  सेवा कल गर्ने उदाहरणहरूमा कुञ्जी आवश्यक पर्न सक्छ; यसलाई कहिल्यै स्रोत नियन्त्रणमा कमिट नगर्नुहोस्।

## आधारभूत MCP सर्भर संरचना

MCP सर्भरमा सामान्यतया यी कुरा हुन्छन्:

- **सर्भर कन्फिगरेसन**: पोर्ट, प्रमाणीकरण र अन्य सेटिङहरू सेटअप गर्नुहोस्
- **स्रोतहरू**: LLM हरूलाई उपलब्ध गराइने डेटा र सन्दर्भ
- **उपकरणहरू**: मोडेलहरूले आह्वान गर्न सक्ने कार्यक्षमता
- **प्रम्प्टहरू**: पाठ सिर्जना वा संरचना गर्नका टेम्प्लेटहरू

अभ्यासमा, तपाईंले सर्भर सिर्जना गर्नुहुनेछ, एउटा उपकरण दर्ता गर्नुहुनेछ र यसलाई सुरु गरी
अनुरोधहरू सम्हाल्नुहुनेछ। TypeScript उदाहरणले अभिवादन स्रोत पनि दर्ता गर्छ
र कोड समीक्षा प्रम्प्ट पनि।

### एउटा अनुरोध र प्रतिक्रिया कस्तो देखिन्छ

SDK ले तपाईंका लागि JSON-RPC खाम बनाउँछ, तर लग वा Inspector ट्रेस पढ्दा यसलाई चिन्न
सहयोग पुग्छ। यहाँ तपाईंले बनाउने उपकरणका लागि एउटा `tools/call` अनुरोध छ
`add` र त्यसपछि यसको नतिजा छ। यसको ढाँचा
पाठ्यक्रमको [साझा वायर ट्रान्सक्रिप्टसँग मेल खान्छ](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

```json
{
  "jsonrpc": "2.0",
  "id": 4,
  "method": "tools/call",
  "params": {
    "name": "add",
    "arguments": { "a": 5, "b": 3 },
    "_meta": {
      "io.modelcontextprotocol/protocolVersion": "2026-07-28",
      "io.modelcontextprotocol/clientCapabilities": {},
      "io.modelcontextprotocol/clientInfo": { "name": "my-client", "version": "1.0.0" }
    }
  }
}
```

```json
{
  "jsonrpc": "2.0",
  "id": 4,
  "result": {
    "resultType": "complete",
    "content": [{ "type": "text", "text": "8" }],
    "_meta": {
      "io.modelcontextprotocol/serverInfo": { "name": "Demo", "version": "1.0.0" }
    }
  }
}
```

| फिल्ड | यसको अर्थ |
| --- | --- |
| `jsonrpc`, `id` | JSON-RPC 2.0 फ्रेमिङ। क्लाइन्टले तिनलाई मिलाउन सकोस् भनेर प्रतिक्रियाले अनुरोधको `id` दोहोऱ्याउँछ। पुनः प्रयास गर्दा नयाँ प्रयोग हुन्छ `id`. |
| `method`, `params.name`, `params.arguments` | के गर्ने: यी आर्गुमेन्टहरू दिएर `add` उपकरण कल गर्नुहोस्। |
| `_meta` › `protocolVersion` | हरेक अनुरोधमा आवश्यक हुन्छ। संस्करण समर्थित नभए सर्भरले `-32022` जवाफ दिन्छ। |
| `_meta` › `clientCapabilities` | खाली भए पनि हरेक अनुरोधमा आवश्यक हुन्छ। सर्भरहरूले अघिल्ला अनुरोधका आधारमा क्षमताहरू अनुमान गर्नु हुँदैन। |
| `_meta` › `clientInfo` | ऐच्छिक। क्लाइन्टहरूले यसलाई पठाउनु उचित हुन्छ। यो आफैँले बताएको र अप्रमाणित हुन्छ, त्यसैले सर्भरहरूले सुरक्षा निर्णयका लागि यसको प्रयोग गर्नु हुँदैन। प्रमाणपत्रहरू यहाँ होइन, HTTP जस्ता ट्रान्सपोर्टमा `Authorization` हेडरमार्फत पठाइन्छन्। |
| `result.resultType` | 2026-07-28 का नतिजाहरूमा आवश्यक हुन्छ। `complete` यसको अर्थ यो अन्तिम जवाफ हो। |
| `result.content` | उपकरणको आउटपुट। असफल उपकरण कल पनि नतिजा नै हो, जसमा `isError: true`. |
| `result._meta` › `serverInfo` | ऐच्छिक। सर्भरहरूले यो पठाउनु उचित हुन्छ; यो पनि `clientInfo`. |

जस्तै आफैँले बताएको हुन्छ। यस अनुरोधअघि कुनै `initialize` ह्यान्डशेक हुँदैन र सत्र ID पनि हुँदैन: प्रत्येक
अनुरोधमा आफ्नै संस्करण र क्षमताहरू हुन्छन्। HTTP मा, उही मानहरू
यीमा पनि प्रतिरूपित हुन्छन्: `Mcp-Method`, `Mcp-Name`र `MCP-Protocol-Version`
हेडरहरू, जसबारे तपाईंले [HTTP स्ट्रिमिङ](../06-http-streaming/README.md).
मा जान्नुहुनेछ। प्रति-अनुरोध फिल्डहरूको पूर्ण सूचीका लागि हेर्नुहोस्
[सामान्य फिल्डहरू: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## परीक्षण र डिबगिङ

आफ्नो MCP सर्भर परीक्षण गर्नुअघि, उपलब्ध उपकरणहरू र डिबगिङका उत्तम अभ्यासहरू बुझ्नु महत्त्वपूर्ण हुन्छ। प्रभावकारी परीक्षणले तपाईंको सर्भरले अपेक्षाअनुसार काम गरेको सुनिश्चित गर्छ र समस्याहरू छिटो पहिचान गरी समाधान गर्न मद्दत गर्छ। निम्न खण्डले MCP कार्यान्वयन जाँच्न सिफारिस गरिएका उपायहरू प्रस्तुत गर्छ।

MCP ले सर्भरहरू परीक्षण र डिबग गर्न मद्दत गर्ने उपकरणहरू उपलब्ध गराउँछ:

- **Inspector उपकरण**, यो ग्राफिकल इन्टरफेसले तपाईंलाई आफ्नो सर्भरमा जडान गर्न र उपकरण, प्रम्प्ट तथा स्रोतहरू परीक्षण गर्न दिन्छ।
- **curl**, तपाईं curl जस्तो कमान्ड-लाइन उपकरण वा HTTP कमान्ड सिर्जना र चलाउन सक्ने अन्य क्लाइन्ट प्रयोग गरेर पनि आफ्नो सर्भरमा जडान गर्न सक्नुहुन्छ।

### MCP Inspector प्रयोग गर्दै

यो [MCP Inspector](https://github.com/modelcontextprotocol/inspector) दृश्यात्मक परीक्षण उपकरण हो, जसले तपाईंलाई यी काममा मद्दत गर्छ:

1. **सर्भरका क्षमताहरू पत्ता लगाउने**: उपलब्ध स्रोत, उपकरण र प्रम्प्टहरू स्वचालित रूपमा पहिचान गर्ने
2. **उपकरण कार्यान्वयन परीक्षण गर्ने**: विभिन्न प्यारामिटरहरू प्रयोग गरी प्रतिक्रियाहरू तत्काल हेर्ने
3. **सर्भर मेटाडेटा हेर्ने**: सर्भरको जानकारी, स्किमा र कन्फिगरेसन जाँच्ने

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

बनाइएको समाधानबाट यो चलाउनुहोस् [TypeScript समाधान](./solution/typescript/README.md).
Inspector मा आधुनिक प्रोटोकल युग चयन गर्नुहोस्, त्यसपछि सर्भरमा जडान गरी
यसका उपकरणहरूको सूची हेर्नुहोस्। तपाईंको npm रजिस्ट्रीमा संस्करण 2.18.0 उपलब्ध छैन भने, हेर्नुहोस्
त्यस [Inspector पाठ](../13-mcp-inspector/README.md#installation) मा
आधिकारिक रिलिजको विकल्पबारे।

यो पुरानो Inspector 0.8.0 को स्क्रिनसटले जडान भएको stdio सर्भर देखाउँछ:
हरियो **जडान भयो** सूचक देखिन्छ। यसको लेआउट र ट्याबहरू
Inspector 2.18.0 को सन्दर्भका रूपमा प्रयोग नगर्नुहोस्।

![जडान भएको stdio सर्भर र हरियो Connected सूचक देखाउने Inspector 0.8.0।](../../../../translated_images/ne/connected.73d1e042c24075d3.webp)

## सामान्य सेटअप समस्याहरू र समाधानहरू

| समस्या | सम्भावित समाधान |
|-------|-------------------|
| जडान अस्वीकार गरियो | सर्भर चलिरहेको छ र पोर्ट सही छ भनी जाँच गर्नुहोस् |
| उपकरण कार्यान्वयन त्रुटिहरू | प्यारामिटर प्रमाणीकरण र त्रुटि व्यवस्थापन जाँच गर्नुहोस् |
| प्रमाणीकरण असफलताहरू | API कुञ्जी र अनुमति जाँच गर्नुहोस् |
| स्किमा प्रमाणीकरण त्रुटिहरू | प्यारामिटरहरू परिभाषित स्किमासँग मेल खान्छन् भनी सुनिश्चित गर्नुहोस् |
| सर्भर सुरु हुँदैन | पोर्टमा द्वन्द्व वा निर्भरता छुटेको छ कि जाँच गर्नुहोस् |
| CORS त्रुटिहरू | क्रस-अ origin अनुरोधहरूका लागि उचित CORS हेडरहरू कन्फिगर गर्नुहोस् |
| प्रमाणीकरण समस्याहरू | टोकनको वैधता र अनुमति जाँच गर्नुहोस् |

## स्थानीय विकास

स्थानीय विकासका लागि, क्लाइन्टले सर्भरलाई उपप्रक्रियाका रूपमा सुरु गर्न र
मानक इनपुट र आउटपुटमार्फत सन्देशहरू आदानप्रदान गर्न सक्छ (stdio)।
[TypeScript समाधान](./solution/typescript/README.md) कसरी बनाउने भनेर व्याख्या गर्छ
र चलाउने तरिका पनि। यसले stdin मा MCP सन्देशहरू पर्खन्छ र HTTP पोर्ट खोल्दैन;
ब्राउजर URL प्रयोग गरेर यसमा जडान गर्ने प्रयास नगर्नुहोस्।

## आफ्नो पहिलो MCP सर्भर बनाउने

हामीले अघिल्लो पाठमा [आधारभूत अवधारणाहरू](../../01-CoreConcepts/README.md) अध्ययन गर्‍यौँ; अब त्यो ज्ञानलाई व्यवहारमा उतार्ने समय हो।

### सर्भरले के गर्न सक्छ

कोड लेख्न सुरु गर्नुअघि, सर्भरले के गर्न सक्छ भन्ने कुरा फेरि सम्झौँ:

उदाहरणका लागि, MCP सर्भरले यी काम गर्न सक्छ:

- स्थानीय फाइल र डेटाबेसमा पहुँच गर्ने
- दूरस्थ API हरूसँग जडान गर्ने
- गणना गर्ने
- अन्य उपकरण र सेवाहरूसँग एकीकृत हुने
- अन्तरक्रियाका लागि प्रयोगकर्ता इन्टरफेस उपलब्ध गराउने

राम्रो, अब यसबाट के गर्न सकिन्छ भन्ने थाहा पाएपछि कोड लेख्न सुरु गरौँ।

## अभ्यास: सर्भर सिर्जना गर्ने

एउटा भाषा छान्नुहोस् र प्रत्येक चरणमा त्यसको खण्ड पछ्याउनुहोस्। सर्भर बनाउन:

- MCP SDK स्थापना गर्नुहोस्।
- प्रोजेक्ट सिर्जना गरी प्रोजेक्ट संरचना सेटअप गर्नुहोस्।
- सर्भर कोड लेख्नुहोस्।
- सर्भर परीक्षण गर्नुहोस्।

### -१- प्रोजेक्ट सिर्जना गर्नुहोस्

#### TypeScript

रिपोजिटरीमा समावेश गरिएको [TypeScript समाधान](solution/typescript/README.md)प्रयोग गर्नुहोस्, वा नयाँ ES module प्रोजेक्ट सिर्जना गर्नुहोस्:

```sh
mkdir mcp-server
cd mcp-server
npm init -y
npm pkg set type=module
npm pkg set "scripts.build=tsc" "scripts.start=node build/index.js"
```

#### Python

```sh
# Create project dir
mkdir calculator-server
cd calculator-server
# Open the folder in Visual Studio Code - Skip this if you are using a different IDE
code .
```

#### .NET

```sh
dotnet new console -n McpCalculatorServer --framework net10.0
cd McpCalculatorServer
```

#### Java

Java का लागि Spring Boot प्रोजेक्ट सिर्जना गर्नुहोस्:

```bash
curl https://start.spring.io/starter.zip \
  -d dependencies=web \
  -d javaVersion=25 \
  -d type=maven-project \
  -d groupId=com.example \
  -d artifactId=calculator-server \
  -d name=McpServer \
  -d packageName=com.microsoft.mcp.sample.server \
  -o calculator-server.zip
```

zip फाइल निकाल्नुहोस्:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

तलको पूर्ण कन्फिगरेसन आफ्नो *pom.xml* फाइलमा थप्नुहोस्:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<project xmlns="http://maven.apache.org/POM/4.0.0"
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 http://maven.apache.org/xsd/maven-4.0.0.xsd">
    <modelVersion>4.0.0</modelVersion>
    
    <!-- Spring Boot parent for dependency management -->
    <parent>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-parent</artifactId>
        <version>4.1.2</version>
        <relativePath />
    </parent>

    <!-- Project coordinates -->
    <groupId>com.example</groupId>
    <artifactId>calculator-server</artifactId>
    <version>0.0.1-SNAPSHOT</version>
    <name>Calculator Server</name>
    <description>Basic calculator MCP service for beginners</description>

    <!-- Properties -->
    <properties>
        <java.version>25</java.version>
        <maven.compiler.source>25</maven.compiler.source>
        <maven.compiler.target>25</maven.compiler.target>
    </properties>

    <!-- Spring AI BOM for version management -->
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

    <!-- Dependencies -->
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-actuator</artifactId>
        </dependency>
        <dependency>
         <groupId>org.springframework.boot</groupId>
         <artifactId>spring-boot-starter-test</artifactId>
         <scope>test</scope>
      </dependency>
    </dependencies>

    <!-- Build configuration -->
    <build>
        <plugins>
            <plugin>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-maven-plugin</artifactId>
            </plugin>
            <plugin>
                <groupId>org.apache.maven.plugins</groupId>
                <artifactId>maven-compiler-plugin</artifactId>
                <configuration>
                    <release>25</release>
                </configuration>
            </plugin>
        </plugins>
    </build>
</project>
```

रिपोजिटरीमा समावेश नमुनाले Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK
2.2.0 र Java 25 प्रयोग गर्छ। Snapshot वा milestone रिपोजिटरी आवश्यक पर्दैन।

यसमा होस्ट गरिएको, आत्मनिर्भर आधुनिक प्रोटोकल चयन गर्नुहोस् `/mcp`,
*src/main/resources/application.properties*. जस्ता स्थानमा। ट्रान्सपोर्टको
पूर्वनिर्धारित मानमा भर नपर्नुहोस् वा पुरानो सत्र-आधारित Streamable HTTP मोडलाई विकल्पका रूपमा प्रयोग नगर्नुहोस्:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

स्थानीय HTTP सर्भरका लागि, रिपोजिटरीमा समावेश गरिएको फाइल प्रतिलिपि गरी
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
आफ्नो प्रोजेक्टमा उही प्याकेज पथमा राख्नुहोस्। यसले लूपब्याक पहुँचका लागि Host र Origin हेडरहरू प्रमाणीकरण गर्छ।
यो सर्भर स्थानीय उदाहरण हो, सुरक्षित दूरस्थ
डिप्लोइमेन्ट होइन।

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -२- निर्भरताहरू थप्नुहोस्

अब तपाईंले आफ्नो प्रोजेक्ट सिर्जना गरिसक्नुभएको छ, त्यसपछि निर्भरताहरू थपौँ:

#### TypeScript

Node.js 26.14.0 LTS प्रयोग गर्नुहोस्। पुरानो एकीकृत प्याकेज होइन, छुट्टाछुट्टै SDK स्थापना गर्नुहोस्:

```sh
npm install @modelcontextprotocol/server@2.4.0 zod@^4.6.7
npm install --save-dev typescript @types/node
```

#### Python

```sh
# Create a virtual env and install dependencies
python -m venv venv
venv\Scripts\activate
pip install "mcp[cli]>=2.3.0,<3"
```

macOS वा Linux मा, यसको सट्टा वातावरण सक्रिय गर्न `source venv/bin/activate`
प्रयोग गर्नुहोस्।

#### Java

```bash
./mvnw clean install -DskipTests
```

#### Rust

```sh
cargo add rmcp@3.12.1 --features server,transport-io
cargo add serde
cargo add tokio --features rt-multi-thread
```

### -३- प्रोजेक्ट फाइलहरू सिर्जना गर्नुहोस्

#### TypeScript

यो [समाधान प्याकेज](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) मा पुनःउत्पादन गर्न मिल्ने lockfile र build scripts समावेश छन्। यसको प्रयोग गर्नुहोस् `tsconfig.json`, सिर्जना गर्नुहोस् `src/index.ts`, र यसबाट build गर्नुहोस् `npm run build`.

#### Python

नामको फाइल सिर्जना गर्नुहोस् *server.py* आफ्नो सम्पादकमा।

#### .NET

आवश्यक NuGet प्याकेजहरू स्थापना गर्नुहोस् (यस पाठमा .NET 10 SDK प्रयोग गरिएको छ):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

Java Spring Boot प्रोजेक्टहरूमा, प्रोजेक्ट संरचना स्वचालित रूपमा सिर्जना हुन्छ।

#### Rust

Rust का लागि, *src/main.rs* तपाईंले चलाउँदा फाइल पूर्वनिर्धारित रूपमा सिर्जना हुन्छ `cargo init`। फाइल खोल्नुहोस् र पूर्वनिर्धारित कोड मेटाउनुहोस्।

### -४- सर्भर कोड सिर्जना गर्नुहोस्

#### TypeScript

आधुनिक सर्भर र सेवा प्रविष्टि आयात गर्नुहोस्। दर्ताहरूलाई फ्याक्ट्रीमा राख्नुहोस्; सेवा प्रविष्टिले खोज, प्रति-अनुरोध मेटाडेटा र वायर नतिजा फिल्डहरू थप्छ।

```typescript
import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "Demo", version: "1.0.0" });
  // Add the registrations from the next step here.
  return server;
}
```

#### Python

```python
# server.py

from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")
```

#### .NET

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(consoleLogOptions =>
{
    // Configure all logs to go to stderr
    consoleLogOptions.LogToStandardErrorThreshold = LogLevel.Trace;
});

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();
await builder.Build().RunAsync();

// add features
```

#### Java

Java का लागि, मुख्य सर्भर कम्पोनेन्टहरू सिर्जना गर्नुहोस्। पहिले, मुख्य एप्लिकेसन क्लास परिवर्तन गर्नुहोस्:

*src/main/java/com/microsoft/mcp/sample/server/McpServerApplication.java*:

```java
package com.microsoft.mcp.sample.server;

import org.springframework.ai.tool.ToolCallbackProvider;
import org.springframework.ai.tool.method.MethodToolCallbackProvider;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import com.microsoft.mcp.sample.server.service.CalculatorService;

@SpringBootApplication
public class McpServerApplication {

    public static void main(String[] args) {
        SpringApplication.run(McpServerApplication.class, args);
    }
    
    @Bean
    public ToolCallbackProvider calculatorTools(CalculatorService calculator) {
        return MethodToolCallbackProvider.builder().toolObjects(calculator).build();
    }
}
```

क्याल्कुलेटर सेवा सिर्जना गर्नुहोस् *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

```java
package com.microsoft.mcp.sample.server.service;

import org.springframework.ai.tool.annotation.Tool;
import org.springframework.stereotype.Service;

/**
 * Service for basic calculator operations.
 * This service provides simple calculator functionality through MCP.
 */
@Service
public class CalculatorService {

    /**
     * Add two numbers
     * @param a The first number
     * @param b The second number
     * @return The sum of the two numbers
     */
    @Tool(description = "Add two numbers together")
    public String add(double a, double b) {
        double result = a + b;
        return formatResult(a, "+", b, result);
    }

    /**
     * Subtract one number from another
     * @param a The number to subtract from
     * @param b The number to subtract
     * @return The result of the subtraction
     */
    @Tool(description = "Subtract the second number from the first number")
    public String subtract(double a, double b) {
        double result = a - b;
        return formatResult(a, "-", b, result);
    }

    /**
     * Multiply two numbers
     * @param a The first number
     * @param b The second number
     * @return The product of the two numbers
     */
    @Tool(description = "Multiply two numbers together")
    public String multiply(double a, double b) {
        double result = a * b;
        return formatResult(a, "*", b, result);
    }

    /**
     * Divide one number by another
     * @param a The numerator
     * @param b The denominator
     * @return The result of the division
     */
    @Tool(description = "Divide the first number by the second number")
    public String divide(double a, double b) {
        if (b == 0) {
            return "Error: Cannot divide by zero";
        }
        double result = a / b;
        return formatResult(a, "/", b, result);
    }

    /**
     * Calculate the power of a number
     * @param base The base number
     * @param exponent The exponent
     * @return The result of raising the base to the exponent
     */
    @Tool(description = "Calculate the power of a number (base raised to an exponent)")
    public String power(double base, double exponent) {
        double result = Math.pow(base, exponent);
        return formatResult(base, "^", exponent, result);
    }

    /**
     * Calculate the square root of a number
     * @param number The number to find the square root of
     * @return The square root of the number
     */
    @Tool(description = "Calculate the square root of a number")
    public String squareRoot(double number) {
        if (number < 0) {
            return "Error: Cannot calculate square root of a negative number";
        }
        double result = Math.sqrt(number);
        return String.format("√%.2f = %.2f", number, result);
    }

    /**
     * Calculate the modulus (remainder) of division
     * @param a The dividend
     * @param b The divisor
     * @return The remainder of the division
     */
    @Tool(description = "Calculate the remainder when one number is divided by another")
    public String modulus(double a, double b) {
        if (b == 0) {
            return "Error: Cannot divide by zero";
        }
        double result = a % b;
        return formatResult(a, "%", b, result);
    }

    /**
     * Calculate the absolute value of a number
     * @param number The number to find the absolute value of
     * @return The absolute value of the number
     */
    @Tool(description = "Calculate the absolute value of a number")
    public String absolute(double number) {
        double result = Math.abs(number);
        return String.format("|%.2f| = %.2f", number, result);
    }

    /**
     * Get help about available calculator operations
     * @return Information about available operations
     */
    @Tool(description = "Get help about available calculator operations")
    public String help() {
        return "Basic Calculator MCP Service\n\n" +
               "Available operations:\n" +
               "1. add(a, b) - Adds two numbers\n" +
               "2. subtract(a, b) - Subtracts the second number from the first\n" +
               "3. multiply(a, b) - Multiplies two numbers\n" +
               "4. divide(a, b) - Divides the first number by the second\n" +
               "5. power(base, exponent) - Raises a number to a power\n" +
               "6. squareRoot(number) - Calculates the square root\n" + 
               "7. modulus(a, b) - Calculates the remainder of division\n" +
               "8. absolute(number) - Calculates the absolute value\n\n" +
               "Example usage: add(5, 3) will return 5 + 3 = 8";
    }

    /**
     * Format the result of a calculation
     */
    private String formatResult(double a, String operator, double b, double result) {
        return String.format("%.2f %s %.2f = %.2f", a, operator, b, result);
    }
}
```

<details>
<summary>ऐच्छिक Java निदान कम्पोनेन्टहरू</summary>

यी थपहरूले सर्भरलाई उत्पादनका लागि सुरक्षित बनाउँदैनन्
; दूरस्थ डिप्लोइमेन्टका लागि थप नियन्त्रणहरू आवश्यक हुन्छन्।

स्टार्टअप कन्फिगरेसन सिर्जना गर्नुहोस् *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

```java
package com.microsoft.mcp.sample.server.config;

import org.springframework.boot.CommandLineRunner;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration
public class StartupConfig {
    
    @Bean
    public CommandLineRunner startupInfo() {
        return args -> {
            System.out.println("\n" + "=".repeat(60));
            System.out.println("Calculator MCP Server is starting...");
            System.out.println("MCP endpoint (Streamable HTTP): http://localhost:8080/mcp");
            System.out.println("Health check: http://localhost:8080/actuator/health");
            System.out.println("=".repeat(60) + "\n");
        };
    }
}
```

हेल्थ कन्ट्रोलर सिर्जना गर्नुहोस् *src/main/java/com/mcp/sample/server/controller/HealthController.java/अपवाद ह्यान्डलर सिर्जना गर्नुहोस्*:

```java
package com.microsoft.mcp.sample.server.controller;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;
import java.time.LocalDateTime;
import java.util.HashMap;
import java.util.Map;

@RestController
public class HealthController {
    
    @GetMapping("/health")
    public ResponseEntity<Map<String, Object>> healthCheck() {
        Map<String, Object> response = new HashMap<>();
        response.put("status", "UP");
        response.put("timestamp", LocalDateTime.now().toString());
        response.put("service", "Calculator MCP Server");
        return ResponseEntity.ok(response);
    }
}
```

src *main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java/आफ्नै ब्यानर सिर्जना गर्नुहोस्*:

```java
package com.microsoft.mcp.sample.server.exception;

import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;

@RestControllerAdvice
public class GlobalExceptionHandler {

    @ExceptionHandler(IllegalArgumentException.class)
    public ResponseEntity<ErrorResponse> handleIllegalArgumentException(IllegalArgumentException ex) {
        ErrorResponse error = new ErrorResponse(
            "Invalid_Input", 
            "Invalid input parameter: " + ex.getMessage());
        return new ResponseEntity<>(error, HttpStatus.BAD_REQUEST);
    }

    public static class ErrorResponse {
        private String code;
        private String message;

        public ErrorResponse(String code, String message) {
            this.code = code;
            this.message = message;
        }

        // Getters
        public String getCode() { return code; }
        public String getMessage() { return message; }
    }
}
```

src *main/resources/banner.txt/Rust*:

```text
_____      _            _       _             
 / ____|    | |          | |     | |            
| |     __ _| | ___ _   _| | __ _| |_ ___  _ __ 
| |    / _` | |/ __| | | | |/ _` | __/ _ \| '__|
| |___| (_| | | (__| |_| | | (_| | || (_) | |   
 \_____\__,_|_|\___|\__,_|_|\__,_|\__\___/|_|   
                                                
Calculator MCP Server v1.0
Spring Boot MCP Application
```

</details>

#### Rust

निम्न कोड *src/main.rs* फाइलको सुरुमा थप्नुहोस्। यसले तपाईंको MCP सर्भरका लागि आवश्यक लाइब्रेरी र मोड्युलहरू आयात गर्छ।

```rust
use rmcp::{
    handler::server::{router::tool::ToolRouter, wrapper::Parameters},
    model::{ProtocolVersion, ServerCapabilities, ServerConfig},
    schemars, tool, tool_handler, tool_router,
    transport::stdio,
    ServerHandler, ServiceExt,
};
use std::error::Error;
```

क्याल्कुलेटर सर्भरले दुईवटा सङ्ख्या जोड्न सक्ने साधारण सर्भरको रूपमा काम गर्नेछ। क्याल्कुलेटर अनुरोध जनाउने एउटा struct बनाऔँ।

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

त्यसपछि, क्याल्कुलेटर सर्भर जनाउने एउटा struct बनाउनुहोस्। यस struct मा टुलहरू दर्ता गर्न प्रयोग हुने टुल राउटर रहनेछ।

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

अब हामी `Calculator` struct लागू गरेर सर्भरको नयाँ इन्स्ट्यान्स बनाउन सक्छौँ र सर्भरसम्बन्धी जानकारी उपलब्ध गराउन सर्भर ह्यान्डलर लागू गर्न सक्छौँ।

```rust
#[tool_router]
impl Calculator {
    pub fn new() -> Self {
        Self {
            tool_router: Self::tool_router(),
        }
    }
}

#[tool_handler(router = self.tool_router)]
impl ServerHandler for Calculator {
    fn get_info(&self) -> ServerConfig {
        ServerConfig::new(ServerCapabilities::builder().enable_tools().build())
            .with_protocol_version(ProtocolVersion::V_2026_07_28)
            .with_instructions("A simple calculator tool")
    }

    fn supported_protocol_versions(&self) -> std::borrow::Cow<'static, [ProtocolVersion]> {
        std::borrow::Cow::Borrowed(&[ProtocolVersion::V_2026_07_28])
    }
}
```

अन्त्यमा, सर्भर सुरु गर्न main function लागू गर्नुपर्छ। यो function ले `Calculator` struct को इन्स्ट्यान्स बनाएर त्यसलाई मानक इनपुट/आउटपुटमार्फत चलाउनेछ।

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

सर्भरले अब आफ्नो आधारभूत जानकारी उपलब्ध गराउने गरी सेटअप गरिएको छ। अब हामी जोड्ने काम गर्ने टुल थप्नेछौँ।

### ५- टुल र स्रोत थप्ने

निम्न कोड थपेर एउटा टुल र एउटा स्रोत थप्नुहोस्:

#### TypeScript

फ्याक्ट्रीभित्र पूर्ण स्किमासहित एउटा टुल र एउटा स्रोत टेम्प्लेट दर्ता गर्नुहोस्:

```typescript
server.registerTool("add",
  { inputSchema: z.object({ a: z.number(), b: z.number() }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

// Add a dynamic greeting resource
server.registerResource(
  "greeting",
  new ResourceTemplate("greeting://{name}", { list: undefined }),
  { mimeType: "text/plain" },
  async (uri, { name }) => ({
    contents: [{
      uri: uri.href,
      text: `Hello, ${name}!`
    }]
  })
);
```

टुलका नतिजामा `content`हुन्छ; स्रोतका नतिजामा `contents`हुन्छ। SDK ले `resultType: "complete"` तारमा पठाउने सीमामा थप्छ।

#### Python

```python
# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"
```

माथिको कोडमा हामीले:

- एउटा टुल परिभाषित गरेका छौँ `add` जसले प्यारामिटर लिन्छ `a` र `b`दुवै पूर्णाङ्क हुन्।
- नामको स्रोत सिर्जना गरेका छौँ `greeting` जसले प्यारामिटर लिन्छ `name`.

#### .NET

यो आफ्नो Program.cs फाइलमा थप्नुहोस्:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

अघिल्लो चरणमा टुलहरू बनाइसकिएका छन्।

#### Rust

भित्र एउटा नयाँ टुल थप्नुहोस् `impl Calculator` ब्लक:

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### ६- अन्तिम कोड

सर्भर सुरु गर्न आवश्यक पर्ने अन्तिम कोड थपौँ:

#### TypeScript

पुरानो कनेक्सन हातैले जडान गर्नुको सट्टा फ्याक्ट्री सर्भ गर्नुहोस्। पूरा गर्नुहोस् `src/index.ts`:

```typescript
import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
const server = new McpServer({
  name: "Demo",
  version: "1.0.0"
});

// Add an addition tool
server.registerTool("add",
  { inputSchema: z.object({ a: z.number(), b: z.number() }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

// Add a dynamic greeting resource
server.registerResource(
  "greeting",
  new ResourceTemplate("greeting://{name}", { list: undefined }),
  { mimeType: "text/plain" },
  async (uri, { name }) => ({
    contents: [{
      uri: uri.href,
      text: `Hello, ${name}!`
    }]
  })
);

server.registerPrompt(
  "review-code",
  { argsSchema: z.object({ code: z.string() }) },
  ({ code }) => ({
    messages: [{
      role: "user",
      content: {
        type: "text",
        text: `Please review this code:\n\n${code}`
      }
    }]
  })
);

return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

#### Python

```python
# server.py
from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")


# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

@mcp.tool()
def subtract(a: int, b: int) -> int:
    """Subtract two numbers"""
    return a - b

# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"


# Main execution block - this is required to run the server
if __name__ == "__main__":
    mcp.run()
```

#### .NET

निम्न सामग्री भएको Program.cs फाइल बनाउनुहोस्:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(consoleLogOptions =>
{
    // Configure all logs to go to stderr
    consoleLogOptions.LogToStandardErrorThreshold = LogLevel.Trace;
});

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();
await builder.Build().RunAsync();

[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

तपाईंको पूरा मुख्य एप्लिकेसन क्लास यस्तो देखिनुपर्छ:

```java
// McpServerApplication.java
package com.microsoft.mcp.sample.server;

import org.springframework.ai.tool.ToolCallbackProvider;
import org.springframework.ai.tool.method.MethodToolCallbackProvider;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import com.microsoft.mcp.sample.server.service.CalculatorService;

@SpringBootApplication
public class McpServerApplication {

    public static void main(String[] args) {
        SpringApplication.run(McpServerApplication.class, args);
    }
    
    @Bean
    public ToolCallbackProvider calculatorTools(CalculatorService calculator) {
        return MethodToolCallbackProvider.builder().toolObjects(calculator).build();
    }
}
```

#### Rust

Rust सर्भरको अन्तिम कोड यस्तो देखिनुपर्छ:

```rust
use rmcp::{
    ServerHandler, ServiceExt,
    handler::server::{router::tool::ToolRouter, wrapper::Parameters},
    model::{ProtocolVersion, ServerCapabilities, ServerConfig},
    schemars, tool, tool_handler, tool_router,
    transport::stdio,
};
use std::error::Error;

#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}

#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}

impl Default for Calculator {
    fn default() -> Self {
        Self::new()
    }
}

#[tool_router]
impl Calculator {
    pub fn new() -> Self {
        Self {
            tool_router: Self::tool_router(),
        }
    }

    #[tool(description = "Adds a and b")]
    async fn add(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a + b).to_string()
    }
}

#[tool_handler(router = self.tool_router)]
impl ServerHandler for Calculator {
    fn get_info(&self) -> ServerConfig {
        ServerConfig::new(ServerCapabilities::builder().enable_tools().build())
            .with_protocol_version(ProtocolVersion::V_2026_07_28)
            .with_instructions("A simple calculator tool")
    }

    fn supported_protocol_versions(&self) -> std::borrow::Cow<'static, [ProtocolVersion]> {
        std::borrow::Cow::Borrowed(&[ProtocolVersion::V_2026_07_28])
    }
}

#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

### ७- सर्भर परीक्षण गर्नुहोस्

निम्न आदेश प्रयोग गरेर सर्भर सुरु गर्नुहोस्:

#### TypeScript

क्लाइन्ट जडान गर्नुअघि बिल्ड गर्नुहोस्:

```sh
npm run build
```

`npm start` ले stdin मा JSON-RPC को प्रतीक्षा गर्छ। क्लाइन्ट वा Inspector ले सामान्यतया यो प्रक्रियालाई आफैँ सुरु गर्छ।

#### Python

```sh
mcp run server.py
```

सर्भरले stdio मार्फत क्लाइन्टको प्रतीक्षा गर्छ। सुरु गर्नुअघि Ctrl+C थिचेर यसलाई रोक्नुहोस्
Inspector, जसले आफ्नै सर्भर प्रक्रिया सुरु गर्छ।

#### .NET

प्रोजेक्ट डाइरेक्टरीबाट:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

सर्भरलाई ढाँचाबद्ध गर्न र चलाउन निम्न आदेशहरू चलाउनुहोस्:

```sh
cargo fmt
cargo run
```

### ८- Inspector प्रयोग गरेर चलाउनुहोस्

Inspector एउटा उपयोगी टुल हो, जसले तपाईंको सर्भर सुरु गर्न र त्यससँग अन्तर्क्रिया गर्न दिन्छ, ताकि तपाईंले यो काम गर्छ कि गर्दैन भनेर परीक्षण गर्न सक्नुहोस्। यसलाई सुरु गरौँ:

> [!NOTE]
> तपाईंको विशेष रनटाइमका लागि सर्भर चलाउने आदेश भएकाले "command" फिल्डमा फरक देखिन सक्छ/

#### TypeScript

आधुनिक डिस्कभरी सक्षम पारेर Inspector 2.18.0 चलाउनुहोस्:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

प्रोटोकलको युग छान्नुहोस् **आधुनिक** Inspector UI मा पनि। क्लाइन्टले `2026-07-28`पिन गर्नुपर्छ; SDK क्लाइन्टको पूर्वनिर्धारित सेटिङ पुरानो हो।

#### Python

भएको डाइरेक्टरीबाट `server.py`, पिन गरिएको Inspector सुरु गर्नुहोस्:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

स्क्रिप्ट चलाउनका लागि आदेश र आर्गुमेन्टहरू कन्फिगर गर्न दिने टुल वा IDE प्रयोग गर्दै हुनुहुन्छ भने, 
सेट गर्न नबिर्सनुहोस् `python` फिल्डमा `Command` र `server.py` को रूपमा `Arguments`। यसले स्क्रिप्ट सही रूपमा चल्ने सुनिश्चित गर्छ।

#### .NET

प्रोजेक्ट डाइरेक्टरीबाट:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

तपाईंको क्याल्कुलेटर सर्भर चलिरहेको छ भनी सुनिश्चित गर्नुहोस्, त्यसपछि Inspector सुरु गर्नुहोस्:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

Inspector को वेब इन्टरफेसमा:

1. ट्रान्सपोर्ट प्रकारका रूपमा "Streamable HTTP" छान्नुहोस्
2. URL यसरी सेट गर्नुहोस्: `http://127.0.0.1:8080/mcp`
3. "Connect" मा क्लिक गर्नुहोस्

तलको पुरानो Inspector 0.10.2 स्क्रिनसटले टुलको नतिजा देखाउँछ। यसले
हालको Java सेटअप होइन, हटाइएको HTTP+SSE ट्रान्सपोर्ट देखाउँछ।

![पुरानो HTTP+SSE मा भागफलको नतिजा देखाउँदै Inspector 0.10.2।](../../../../translated_images/ne/tool.163d33e3ee307e20.webp)

अब सर्भरसँग अन्तर्क्रिया गर्नुहोस्।

अर्का दुई स्क्रिनसटले फरक stdio सर्भरसहित Inspector 0.8.0 देखाउँछन्।
तिनले जडानको स्थिति मात्र देखाउँछन्, Java कन्फिगरेसन वा
हालको Inspector लेआउट होइन।

![जडान विच्छेद भएको stdio सर्भर र Connect बटन देखाउँदै Inspector 0.8.0।](../../../../translated_images/ne/connect.141db0b2bd05f096.webp)

1. सर्भरमा जडान गर्नुहोस्। तलको पुरानो स्क्रिनसटले हरियो
   **जडान भएको** सूचक देखाउँछ।

   ![जडान भएको stdio सर्भर र हरियो Connected सूचक देखाउँदै Inspector 0.8.0।](../../../../translated_images/ne/connected.73d1e042c24075d3.webp)

1. छान्नुहोस् **टुलहरू**, टुलहरूको सूची देखाउन, छान्नुहोस् `add`र प्यारामिटरका मानहरू भर्नुहोस्।

   तलको पुरानो stdio स्क्रिनसटले एउटा `add` नतिजा देखाउँछ:

   ![7 र 9 इनपुट गर्दा 16 नतिजा देखाउँदै Inspector 0.8.0।](../../../../translated_images/ne/ran-tool.a5a6ee878c1369ec.webp)

बधाई छ, तपाईंले आफ्नो पहिलो सर्भर बनाउन र चलाउन सफल हुनुभयो!

#### Rust

MCP Inspector CLI प्रयोग गरेर Rust सर्भर चलाउन, निम्न आदेश प्रयोग गर्नुहोस्:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### आधिकारिक SDK हरू

MCP ले विभिन्न भाषाका लागि आधिकारिक SDK हरू उपलब्ध गराउँछ:

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Microsoft सँगको सहकार्यमा मर्मतसम्भार गरिएको
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - Spring AI सँगको सहकार्यमा मर्मतसम्भार गरिएको
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - आधिकारिक TypeScript कार्यान्वयन
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - आधिकारिक Python कार्यान्वयन
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - आधिकारिक Kotlin कार्यान्वयन
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - Loopwork AI सँगको सहकार्यमा मर्मतसम्भार गरिएको
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - आधिकारिक Rust कार्यान्वयन

## मुख्य निष्कर्षहरू

- भाषाअनुसारका SDK हरू प्रयोग गर्दा MCP विकास वातावरण सेटअप गर्न सजिलो हुन्छ
- MCP सर्भर बनाउन स्पष्ट स्किमासहित टुलहरू सिर्जना र दर्ता गर्नुपर्छ
- भरपर्दो MCP कार्यान्वयनका लागि परीक्षण र डिबगिङ आवश्यक हुन्छ

## आफ्नो बुझाइ जाँच्नुहोस्

क्लाइन्टले सर्भरको टुल चलाउँदा के हुन्छ? सर्भरले टुल
ह्यान्डलर चलाएर त्यसको नतिजा क्लाइन्टलाई फर्काउँछ। सुरक्षित ह्यान्डलरले
इनपुटहरू प्रमाणीकरण गर्नुपर्छ।

## नमुनाहरू

- [Java क्याल्कुलेटर](../samples/java/calculator/README.md)
- [.NET क्याल्कुलेटर](../../../../03-GettingStarted/samples/csharp)
- [JavaScript क्याल्कुलेटर](../samples/javascript/README.md)
- [TypeScript क्याल्कुलेटर](../samples/typescript/README.md)
- [Python क्याल्कुलेटर](../../../../03-GettingStarted/samples/python)
- [Rust क्याल्कुलेटर](../../../../03-GettingStarted/samples/rust)

## अभ्यास

आफूले रोजेको टुलसहित एउटा साधारण MCP सर्भर बनाउनुहोस्:

1. आफूलाई मनपर्ने भाषामा टुल लागू गर्नुहोस् (.NET, Java, Python, TypeScript, वा Rust).
2. इनपुट प्यारामिटर र फर्काइने मानहरू परिभाषित गर्नुहोस्।
3. सर्भरले अपेक्षाअनुसार काम गर्छ भनी सुनिश्चित गर्न Inspector टुल चलाउनुहोस्।
4. विभिन्न इनपुट दिएर कार्यान्वयनको परीक्षण गर्नुहोस्।

## समाधान

[समाधान](./solution/README.md)

## थप स्रोतहरू

- [Azure मा Model Context Protocol प्रयोग गरेर एजेन्टहरू बनाउनुहोस्](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## अब के गर्ने

अर्को: [MCP क्लाइन्टहरूसँग सुरु गर्ने](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->