# बेसिक क्याल्कुलेटर MCP सेवा

> [!NOTE]
> यो पाठ लक्षित छ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Java 25 LTS प्रयोग गर्नुहोस् (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 र LangChain4j 1.24.1।
> यो `MODERN` ट्रान्सपोर्टले यहाँ स्वतन्त्र POST अनुरोधहरू सेवा दिन्छ `/mcp`.

यो सेवाले Model Context Protocol मार्फत आधारभूत क्याल्कुलेटर सञ्चालनहरू उपलब्ध गराउँछ (MCP) WebFlux Streamable HTTP ट्रान्सपोर्टसहित Spring Boot प्रयोग गरेर। MCP कार्यान्वयनबारे सिकिरहेका नयाँ प्रयोगकर्ताका लागि यसलाई सरल उदाहरणका रूपमा बनाइएको हो।

थप जानकारीका लागि, [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) सन्दर्भ दस्तावेज हेर्नुहोस्।

## तपाईंले के सिक्नुहुनेछ

स्थानीय क्याल्कुलेटर सर्भर बनाउने, यसका टुलहरू पत्ता लगाउने र छुट्याउने
अफलाइन प्रोटोकल परीक्षण र मोडेलमा आधारित क्लाइन्टबीचको भिन्नता।

## पूर्वापेक्षाहरू

पुनरावलोकन गर्नुहोस् [पहिलो सर्भरसम्बन्धी पाठ](../../../01-first-server/README.md) र
Java 25 स्थापना गर्नुहोस्। आवश्यक पर्दा समावेश गरिएको Maven wrapper ले Maven डाउनलोड गर्छ।
Inspector का लागि Node.js 26.14.0 आवश्यक छ; वैकल्पिक मोडेल क्लाइन्टलाई पनि
Microsoft Foundry deployment र प्रमाणहरू चाहिन्छ।

## सिंहावलोकन

यस सेवाले यी कुराहरू देखाउँछ:
- Streamable HTTP ट्रान्सपोर्टको समर्थन (`/mcp` endpoint)
- Spring AI को प्रयोग गरेर स्वचालित टुल दर्ता `@Tool` annotation
- आधारभूत क्याल्कुलेटर कार्यहरू:
  - जोड, घटाउ, गुणन, भाग
  - घात गणना र वर्गमूल
  - मोडुलस (शेष) र निरपेक्ष मान
  - सञ्चालनहरूको विवरण दिने सहयोगी प्रकार्य

## सेवा प्रयोग गर्नुहोस्

सेवाले MCP प्रोटोकलमार्फत निम्न API endpoints उपलब्ध गराउँछ:

- `add(a, b)`: दुईवटा संख्या जोड्नुहोस्
- `subtract(a, b)`: पहिलो संख्याबाट दोस्रो संख्या घटाउनुहोस्
- `multiply(a, b)`: दुईवटा संख्या गुणन गर्नुहोस्
- `divide(a, b)`: पहिलो संख्यालाई दोस्रो संख्याले भाग गर्नुहोस् (शून्य भए नभएको जाँचसहित)
- `power(base, exponent)`: कुनै संख्याको घात गणना गर्नुहोस्
- `squareRoot(number)`: वर्गमूल गणना गर्नुहोस् (ऋणात्मक संख्या भए नभएको जाँचसहित)
- `modulus(a, b)`: भाग गर्दा आउने शेषफल गणना गर्नुहोस्
- `absolute(number)`: निरपेक्ष मान गणना गर्नुहोस्
- `help()`: उपलब्ध सञ्चालनहरूबारे जानकारी प्राप्त गर्नुहोस्

## परीक्षण क्लाइन्ट

यसमा एउटा सरल परीक्षण क्लाइन्ट समावेश गरिएको छ `com.microsoft.mcp.sample.client` प्याकेज। `SDKClient` क्लासले क्याल्कुलेटर सेवाका उपलब्ध सञ्चालनहरू देखाउँछ।

## LangChain4j क्लाइन्ट प्रयोग गर्नुहोस्

परियोजनामा LangChain4j उदाहरण क्लाइन्ट समावेश छ
`com.microsoft.mcp.sample.client.LangChain4jClient` जसले कसरी
क्याल्कुलेटर सेवालाई Microsoft Foundry मोडेलसँग एकीकृत गर्ने भनेर देखाउँछ।

### पूर्वापेक्षाहरू

1. Microsoft Foundry स्रोत सिर्जना गर्नुहोस् र सक्रिय मोडेल डिप्लोय गर्नुहोस्, जस्तै
   `gpt-5.1`.
2. मोडेलको endpoint, API key र deployment name सेट गर्नुहोस्:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   PowerShell मा, यसरी प्रयोग गर्नुहोस्:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. जाँच गर्नुहोस्
   [Microsoft Foundry मोडेल अवकाश तालिका](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   deployment छनोट गर्नुअघि।
4. क्याल्कुलेटर सर्भर यहाँ चलिरहेको छ भनी सुनिश्चित गर्नुहोस् `localhost:8080`.

### LangChain4j क्लाइन्ट चलाउनुहोस्

यस उदाहरणले यी कुराहरू देखाउँछ:
- Streamable HTTP ट्रान्सपोर्टमार्फत क्याल्कुलेटर MCP सर्भरसँग जडान गर्ने (`http://localhost:8080/mcp`)
- क्याल्कुलेटर सञ्चालनहरू प्रयोग गर्ने च्याटबट बनाउन LangChain4j प्रयोग गर्ने
- डिप्लोय गरिएको Microsoft Foundry मोडेलसँग एकीकरण गर्ने

कार्यक्षमता देखाउन क्लाइन्टले निम्न नमुना प्रश्नहरू पठाउँछ:
1. दुईवटा संख्याको योगफल गणना गर्ने
2. कुनै संख्याको वर्गमूल निकाल्ने
3. उपलब्ध क्याल्कुलेटर सञ्चालनहरूबारे सहयोगी जानकारी प्राप्त गर्ने

सर्भर चलिरहेको अवस्थामा, यस परियोजना डाइरेक्टरीमा अर्को टर्मिनल खोल्नुहोस् र
क्लाइन्ट चलाउनुहोस्। क्लाइन्ट परीक्षण स्रोतहरूमा भएकाले यसलाई परीक्षण
classpath चाहिन्छ:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

PowerShell मा, यसरी प्रयोग गर्नुहोस्:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

मोडेलले क्याल्कुलेटर टुलहरू कसरी प्रयोग गर्छ भनेर हेर्न कन्सोलको आउटपुट जाँच गर्नुहोस्।
प्रतिक्रियाहरू डिप्लोय गरिएको मोडेलमा निर्भर गर्छन्। क्लाइन्टले अनुरोध र
प्रतिक्रियाहरू लग गर्छ, त्यसैले संवेदनशील जानकारी भएका लगहरू साझा नगर्नुहोस्।

### Microsoft Foundry मोडेल कन्फिगरेसन

LangChain4j क्लाइन्टले Microsoft Foundry ले उपलब्ध गराएको Azure OpenAI v1-सँग मिल्ने endpoint प्रयोग गर्छ:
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

`AZURE_OPENAI_DEPLOYMENT` डिप्लोय गर्दा तोकिएको नामसँग मिल्नुपर्छ
डिप्लोय गरिएको, जुन अन्तर्निहित मोडेलको नामभन्दा फरक हुन सक्छ।

## निर्भरताहरू

परियोजनाका लागि निम्न मुख्य निर्भरताहरू आवश्यक छन्:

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

सर्भरले Streamable HTTP ट्रान्सपोर्टमा स्विच गर्छ `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## परियोजना बिल्ड गर्नुहोस्

Maven प्रयोग गरेर परियोजना बिल्ड गर्नुहोस्:
```bash
./mvnw clean verify
```

Windows मा, चलाउनुहोस् `.\mvnw.cmd clean verify`. परीक्षणहरूले अनियमित loopback
पोर्ट प्रयोग गर्छन् र प्रत्येक क्याल्कुलेटर टुल पत्ता लगाउन तथा चलाउन MCP Java SDK 2.2.0 र LangChain4j 1.24.1 प्रयोग गर्छन्।
प्रत्येक क्याल्कुलेटर टुल।
क्लाउडका प्रमाणहरू आवश्यक पर्दैन। Microsoft Foundry का प्रत्यक्ष कलहरू
प्रमाणहरूमा निर्भर छुट्टै चरण हुन्।

सर्भर यहाँ bind हुन्छ `127.0.0.1` र Host तथा Origin headers लाई
loopback allowlists सँग जाँच्छ। प्रत्येक अनुरोधमा आफ्नै संस्करण र क्षमताहरू हुन्छन्।

## सर्भर चलाउनुहोस्

### Java प्रयोग गर्नुहोस्

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### MCP Inspector प्रयोग गर्नुहोस्

MCP Inspector, MCP सेवाहरूसँग अन्तरक्रिया गर्न उपयोगी टुल हो। यसलाई यो क्याल्कुलेटर सेवासँग प्रयोग गर्न:

1. **MCP Inspector स्थापना गरी चलाउनुहोस्** नयाँ टर्मिनल विन्डोमा:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **वेब UI खोल्नुहोस्** एपले देखाएको URL मा क्लिक गरेर (सामान्यतया http://localhost:6274)

3. **जडान कन्फिगर गर्नुहोस्**:
   - ट्रान्सपोर्टको प्रकारलाई "Streamable HTTP" मा सेट गर्नुहोस्
   - URL लाई चलिरहेको सर्भरको MCP endpoint मा सेट गर्नुहोस्: `http://127.0.0.1:8080/mcp`
   - "Connect" मा क्लिक गर्नुहोस्

4. **टुलहरू प्रयोग गर्नुहोस्**:
   - उपलब्ध क्याल्कुलेटर सञ्चालनहरू हेर्न "List Tools" मा क्लिक गर्नुहोस्
   - टुल छान्नुहोस् र सञ्चालन गर्न "Run Tool" मा क्लिक गर्नुहोस्

तलको Inspector v0.10.2 को पुरानो स्क्रिनसटले एउटा `divide`
नतिजा मात्र देखाउँछ। यसको SSE ट्रान्सपोर्ट र `/sse` URL माथि दिइएको हालको सेटअप होइन।

![भाग १ लाई २ ले गर्दा ०.५० को सफल नतिजा देखाउने पुरानो Inspector।](../../../../../../translated_images/ne/tool.c75a0b2380efcf1a.webp)

हालको प्रोटोकल जाँचलाई दोहोर्‍याउन मिल्ने बनाउन, प्रोटोकल युग स्पष्ट रूपमा दिनुहोस्:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

टुलले फर्काउँछ `5.00 + 3.00 = 8.00`. अन्यथा Inspector का अस्थायी लक्ष्यहरू
पूर्वनिर्धारित रूपमा पुरानो प्रोटोकल युगमा जान्छन्।

### Docker प्रयोग गर्नुहोस्

परियोजनामा कन्टेनरमा डिप्लोय गर्न Dockerfile समावेश छ:

1. **Docker image बिल्ड गर्नुहोस्**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Docker कन्टेनर चलाउनुहोस्**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

यसले निम्न काम गर्नेछ:
- Maven 3.9.16 र Eclipse Temurin 25 प्रयोग गरी बहु-चरणीय Docker image बिल्ड गर्ने
- अनुकूलित कन्टेनर image सिर्जना गर्ने
- सेवालाई पोर्ट 8080 मा उपलब्ध गराउने
- कन्टेनरभित्र MCP क्याल्कुलेटर सेवा सुरु गर्ने

तपाईंले सेवालाई यहाँ पहुँच गर्न सक्नुहुन्छ `http://localhost:8080` कन्टेनर चल्न थालेपछि।
`SERVER_ADDRESS` ले कन्टेनर पोर्ट फर्वार्डिङ गर्न दिन्छ; प्रकाशित होस्ट पोर्ट
loopback मा मात्र उपलब्ध रहन्छ। गैर-स्थानीय डिप्लोयमेन्टअघि allowlists र प्राधिकरणको समीक्षा गर्नुहोस्।
कन्टेनरमा सञ्चालन गर्नु Maven परीक्षणहरूभन्दा अलग छ।

## समस्या निवारण

### मोडेल जडानका सामान्य समस्याहरू

1. **प्रमाणीकरणसम्बन्धी त्रुटिहरू**: पुष्टि गर्नुहोस् कि `AZURE_OPENAI_API_KEY` यससँग सम्बन्धित छ
   द्वारा पहिचान गरिएको स्रोत `AZURE_OPENAI_ENDPOINT`.
2. **डिप्लोयमेन्ट फेला परेन**: पुष्टि गर्नुहोस् कि `AZURE_OPENAI_DEPLOYMENT` ठ्याक्कै मेल खान्छ
   Microsoft Foundry मा रहेको deployment name सँग।
3. **दर सीमा**: deployment को कोटा जाँच्नुहोस् र सेवाले दिएको
   समयावधिपछि पुनः प्रयास गर्नुहोस्।
4. **क्याल्कुलेटर जडान अस्वीकार भयो**: सर्भर पोर्टमा चलिरहेको छ भनी पुष्टि गर्नुहोस्
   8080. LangChain4j क्लाइन्टले प्रयोग गर्छ `localhost`, जबकि सर्भर यहाँ सुनिरहेको हुन्छ
   IPv4 loopback (`127.0.0.1`)। यदि `localhost` तपाईंको मेसिनमा IPv6 मा समाधान हुन्छ भने,
   Maven क्लाइन्ट सुरु गर्नुअघि Java लाई IPv4 प्राथमिकता दिन कन्फिगर गर्नुहोस्:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   POSIX shell मा, प्रयोग गर्नुहोस्
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` त्यसको सट्टा।

थप सहयोगका लागि, हेर्नुहोस्
[LangChain4j दस्तावेज](https://github.com/langchain4j/langchain4j) र
[Microsoft Foundry दस्तावेज](https://learn.microsoft.com/azure/ai-foundry/).

## आफ्नो बुझाइ जाँच्नुहोस्

स्थानीय परीक्षण सफल हुन प्रत्यक्ष मोडेल deployment चाहिन्छ? पर्दैन। Maven परीक्षणहरूले
स्थानीय fixtures प्रयोग गर्छन्; प्रत्यक्ष मोडेल कलका लागि छुट्टै प्रमाण र deployment चाहिन्छ।

## सारांश

क्याल्कुलेटरले स्थानीय Streamable HTTP मार्फत अंकगणितीय टुलहरू उपलब्ध गराउँछ। अफलाइन
परीक्षणहरूले MCP सेवालाई वैकल्पिक मोडेल क्लाइन्टबाट अलग रूपमा जाँच्छन्।

## अब के गर्ने

अगाडि बढ्नुहोस् [आफ्नो पहिलो क्लाइन्टसँग](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->