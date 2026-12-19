# आधारभूत क्याल्कुलेटर MCP सेवा

> [!NOTE]
> यो पाठ निम्नलाई लक्षित गर्छ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> यसले Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK 2.2.0 र Java 25 LTS प्रयोग गर्छ।
> यस `MODERN` मा स्वतन्त्र POST अनुरोधहरू सेवा गरिन्छ `/mcp`.

यस सेवाले Model Context Protocol मार्फत आधारभूत क्याल्कुलेटर सञ्चालनहरू उपलब्ध गराउँछ (MCP) Spring Boot र WebFlux Streamable HTTP यातायात प्रयोग गरेर। MCP कार्यान्वयनहरू सिकिरहेका शुरुआतीहरूका लागि यसलाई सरल उदाहरणका रूपमा डिजाइन गरिएको हो।

## तपाईंले के सिक्नुहुनेछ

स्थानीय HTTP सर्भर बनाउनुहोस् र यसका क्याल्कुलेटर उपकरणहरू पत्ता लगाउनुहोस् वा चलाउनुहोस्।

थप जानकारीका लागि हेर्नुहोस् [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) सन्दर्भ दस्तावेज।


## सेवा प्रयोग गर्नुहोस्

सेवाले MCP प्रोटोकलमार्फत निम्न उपकरणहरू उपलब्ध गराउँछ:

- `add(a, b)`: दुई सङ्ख्या जोड्ने
- `subtract(a, b)`: पहिलो सङ्ख्याबाट दोस्रो सङ्ख्या घटाउने
- `multiply(a, b)`: दुई सङ्ख्या गुणन गर्ने
- `divide(a, b)`: पहिलो सङ्ख्यालाई दोस्रो सङ्ख्याले भाग गर्ने (शून्यको जाँचसहित)
- `power(base, exponent)`: सङ्ख्याको घात निकाल्ने
- `squareRoot(number)`: वर्गमूल निकाल्ने (ऋणात्मक सङ्ख्याको जाँचसहित)
- `modulus(a, b)`: भाग गर्दा बाँकी रहने मान निकाल्ने
- `absolute(number)`: निरपेक्ष मान निकाल्ने
- `help()`: उपलब्ध क्याल्कुलेटर सञ्चालनहरूको सूची देखाउने

## पूर्वापेक्षाहरू

- Java 25 LTS (JDK), उदाहरणका लागि [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2)। समावेश गरिएको Maven wrapper ले Maven 3.9.16 डाउनलोड गर्छ।
- [Node.js 26.14.0 LTS](https://nodejs.org/) प्रयोग गरेर `npx`, सर्भर परीक्षण गर्न
  MCP Inspector मार्फत।

तलका आदेशहरू यही डाइरेक्टरीबाट चलाउनुहोस्।

## निर्भरताहरू

यस परियोजनालाई निम्न मुख्य निर्भरताहरू आवश्यक छन्:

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

यातायात चयन गरिएको छ `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

सर्भरले बाँध्ने ठेगाना `127.0.0.1`। यसको SDK हेडर प्रमाणीकरणकर्ताले लुपब्याक
Host र Origin मानहरूलाई मात्र अनुमति दिन्छ। यसलाई सत्र वा प्रारम्भिक
ह्यान्डशेक आवश्यक पर्दैन: प्रत्येक अनुरोधमा यसको संस्करण र क्षमताहरू हुन्छन्।
यो स्थानीय उदाहरणले अनुरोधकर्ताहरूको प्रमाणीकरण गर्दैन; यसलाई सार्वजनिक रूपमा खुला नगर्नुहोस्।

## परियोजना निर्माण गर्नुहोस्

Maven wrapper प्रयोग गरेर परियोजना निर्माण गर्नुहोस्:

```bash
./mvnw clean verify
```

Windows मा प्रयोग गर्नुहोस् `.\mvnw.cmd clean verify`। परीक्षणहरूले अनियमित स्थानीय पोर्ट सुरु गर्छन्,
सबै नौवटा उपकरण पत्ता लगाउन र चलाउन आधिकारिक SDK क्लाइन्ट प्रयोग गर्छन्, र
वायर-स्तरका परिणाम प्रकारहरू, क्यास नीति, संस्करण नमिल्नु र Origin अस्वीकार गरिनु जाँच्छन्।

## सर्भर चलाउनुहोस्

### Java प्रयोग गर्नुहोस्

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

सर्भरले सुन्ने पोर्ट `127.0.0.1:8080`। परीक्षण गर्दासम्म यसलाई चलिरहन दिनुहोस्,
किनकि Inspector यससँग HTTP मार्फत जडान हुन्छ। यसलाई जाँच्नुहोस्
`curl http://127.0.0.1:8080/health`; प्रतिक्रियामा समावेश हुन्छ `"status":"UP"`.

### MCP Inspector प्रयोग गर्नुहोस्

MCP सेवाहरूसँग अन्तरक्रिया गर्न MCP Inspector उपयोगी उपकरण हो। यो क्याल्कुलेटर सेवासँग प्रयोग गर्न:

1. **MCP Inspector स्थापना गरी चलाउनुहोस्** नयाँ टर्मिनल विन्डोमा:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **वेब UI खोल्नुहोस्** एपले देखाएको URL मा क्लिक गरेर (सामान्यतया http://localhost:6274)

3. **जडान कन्फिगर गर्नुहोस्**:
   - यातायात प्रकार "Streamable HTTP" मा सेट गर्नुहोस्
   - URL लाई चलिरहेको सर्भरको MCP endpoint मा सेट गर्नुहोस्:
     `http://127.0.0.1:8080/mcp`
   - "Connect" मा क्लिक गर्नुहोस्

4. **उपकरणहरू प्रयोग गर्नुहोस्**:
   - उपलब्ध क्याल्कुलेटर सञ्चालनहरू हेर्न "List Tools" मा क्लिक गर्नुहोस्
   - एउटा उपकरण छान्नुहोस् र सञ्चालन गर्न "Run Tool" मा क्लिक गर्नुहोस्

यो पुरानो Inspector 0.10.2 छविले उपकरण चलाइएको उदाहरण देखाउँछ। यसमा
हालका माथिका जडान सेटिङहरू होइन, हटाइएको HTTP+SSE यातायात देखाइएको छ।

![पहिलेको Inspector मा भागका इनपुट र 0.50 को सफल नतिजा देखाइएको छ।](../../../../../../translated_images/ne/tool.40e180a7b0d0fe20.webp)

### MCP Inspector लाई CLI मोडमा प्रयोग गर्नुहोस्

सर्भर चलिरहेको बेला, तपाईंले यसलाई कमान्ड लाइनबाट पनि परीक्षण गर्न सक्नुहुन्छ:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

यसको `add` नतिजा पाठ `5.00 + 3.00 = 8.00`हुन्छ।
Inspector को आउटपुटमा रहेका अन्य फिल्डहरू फरक हुन सक्छन्।

स्पष्ट रूपमा पास गर्नुहोस् `--protocol-era modern` : अन्यथा अस्थायी Inspector लक्ष्यहरू पूर्वनिर्धारित रूपमा पुरानो प्रोटोकल अवधिमा जान्छन्। Inspector ले आफ्नो CLI आउटपुटलाई सामान्यीकृत गर्छ;
यसको
कच्चा सर्भर प्रतिक्रियामा यो पनि हुन्छ `resultType: "complete"`; यसलाई
स्वचालित वायर परीक्षणहरूले जाँच्छन्।

## समस्या निवारण

यदि क्लाइन्ट जडान हुन सकेन भने, सर्भर पोर्ट 8080 मा चलिरहेको छ कि छैन जाँच्नुहोस्।
यदि पिन गरिएको Inspector प्याकेज तपाईंको npm रजिस्ट्रीमा छैन भने,
[स्रोतबाट निर्माण गर्ने निर्देशनहरू](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
CLI-मात्र विकल्पका लागि प्रयोग गर्नुहोस्।

## आफ्नो बुझाइ जाँच्नुहोस्

Inspector प्रयोग गर्दा Java सर्भर किन चलाइराख्नुपर्छ? Inspector जडान हुन्छ
सर्भर सुरु गर्नुको सट्टा यसको पहिल्यै चलिरहेको HTTP endpoint मा।

## सारांश

स्थानीय सर्भरले Streamable HTTP मार्फत क्याल्कुलेटर उपकरणहरू उपलब्ध गराउँछ।

## अब के गर्ने

अगाडि बढ्नुहोस् [आफ्नो पहिलो क्लाइन्ट बनाउनुहोस्](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->