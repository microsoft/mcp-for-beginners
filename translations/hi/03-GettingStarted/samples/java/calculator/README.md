# मूलभूत कैलकुलेटर MCP सेवा

> [!NOTE]
> यह पाठ लक्षित करता है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Java 25 LTS का उपयोग करें (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 और LangChain4j 1.24.1।
> यह `MODERN` परिवहन स्वतंत्र POST अनुरोधों को सेवा देता है `/mcp`.

यह सेवा Model Context Protocol के माध्यम से मूलभूत कैलकुलेटर संचालन उपलब्ध कराती है (MCP) WebFlux Streamable HTTP परिवहन के साथ Spring Boot का उपयोग करके। इसे MCP कार्यान्वयनों के बारे में सीखने वाले शुरुआती लोगों के लिए एक सरल उदाहरण के रूप में बनाया गया है।

अधिक जानकारी के लिए, देखें [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) संदर्भ दस्तावेज़।

## आप क्या सीखेंगे

एक स्थानीय कैलकुलेटर सर्वर बनाएँ, इसके टूल खोजें और इनमें अंतर समझें
ऑफ़लाइन प्रोटोकॉल परीक्षण और मॉडल-समर्थित क्लाइंट के बीच।

## आवश्यकताएँ

देखें [पहले-सर्वर वाला पाठ](../../../01-first-server/README.md) और
Java 25 इंस्टॉल करें। ज़रूरत पड़ने पर शामिल Maven wrapper, Maven डाउनलोड करता है।
Inspector के लिए Node.js 26.14.0 आवश्यक है; वैकल्पिक मॉडल क्लाइंट के लिए यह भी चाहिए
Microsoft Foundry परिनियोजन और क्रेडेंशियल।

## अवलोकन

यह सेवा निम्नलिखित सुविधाएँ दिखाती है:
- Streamable HTTP परिवहन के लिए समर्थन (`/mcp` एंडपॉइंट)
- Spring AI के उपयोग से स्वचालित टूल पंजीकरण `@Tool` एनोटेशन
- मूलभूत कैलकुलेटर फ़ंक्शन:
  - जोड़, घटाव, गुणा, भाग
  - घात की गणना और वर्गमूल
  - मॉड्यूलो (शेषफल) और निरपेक्ष मान
  - संचालन के विवरण के लिए सहायता फ़ंक्शन

## सेवा का उपयोग करें

यह सेवा MCP प्रोटोकॉल के माध्यम से निम्नलिखित API एंडपॉइंट उपलब्ध कराती है:

- `add(a, b)`: दो संख्याओं को जोड़ें
- `subtract(a, b)`: पहली संख्या में से दूसरी संख्या घटाएँ
- `multiply(a, b)`: दो संख्याओं को गुणा करें
- `divide(a, b)`: पहली संख्या को दूसरी संख्या से भाग दें (शून्य की जाँच के साथ)
- `power(base, exponent)`: किसी संख्या की घात की गणना करें
- `squareRoot(number)`: वर्गमूल की गणना करें (ऋणात्मक संख्या की जाँच के साथ)
- `modulus(a, b)`: भाग देने पर प्राप्त शेषफल की गणना करें
- `absolute(number)`: निरपेक्ष मान की गणना करें
- `help()`: उपलब्ध संचालनों के बारे में जानकारी प्राप्त करें

## क्लाइंट का परीक्षण करें

इसमें एक साधारण परीक्षण क्लाइंट शामिल है `com.microsoft.mcp.sample.client` पैकेज। `SDKClient` क्लास कैलकुलेटर सेवा के उपलब्ध संचालन दिखाती है।

## LangChain4j क्लाइंट का उपयोग करें

इस प्रोजेक्ट में LangChain4j का एक उदाहरण क्लाइंट शामिल है
`com.microsoft.mcp.sample.client.LangChain4jClient` जो दिखाता है कि कैसे
कैलकुलेटर सेवा को Microsoft Foundry मॉडल के साथ एकीकृत करें।

### आवश्यकताएँ

1. Microsoft Foundry संसाधन बनाएँ और कोई सक्रिय मॉडल परिनियोजित करें, जैसे
   `gpt-5.1`.
2. मॉडल एंडपॉइंट, API कुंजी और परिनियोजन नाम सेट करें:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   PowerShell में, यह चलाएँ:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. जाँचें
   [Microsoft Foundry मॉडल सेवानिवृत्ति का समय-निर्धारण](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   परिनियोजन चुनने से पहले।
4. सुनिश्चित करें कि कैलकुलेटर सर्वर इस पते पर चल रहा है `localhost:8080`.

### LangChain4j क्लाइंट चलाएँ

यह उदाहरण निम्नलिखित दिखाता है:
- Streamable HTTP परिवहन के माध्यम से कैलकुलेटर MCP सर्वर से कनेक्ट करना (`http://localhost:8080/mcp`)
- कैलकुलेटर संचालन का उपयोग करने वाला चैट बॉट बनाने के लिए LangChain4j का उपयोग करना
- परिनियोजित Microsoft Foundry मॉडल के साथ एकीकरण

कार्यक्षमता दिखाने के लिए क्लाइंट निम्नलिखित नमूना प्रश्न भेजता है:
1. दो संख्याओं का योग निकालना
2. किसी संख्या का वर्गमूल निकालना
3. उपलब्ध कैलकुलेटर संचालन के बारे में सहायता जानकारी प्राप्त करना

सर्वर चालू होने पर, इस प्रोजेक्ट डायरेक्टरी में दूसरा टर्मिनल खोलें और
क्लाइंट चलाएँ। क्लाइंट परीक्षण स्रोतों में है, इसलिए इसे परीक्षण
क्लासपाथ चाहिए:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

PowerShell में, यह चलाएँ:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

कंसोल आउटपुट देखें कि मॉडल कैलकुलेटर टूल का उपयोग कैसे करता है।
प्रतिक्रियाएँ परिनियोजित मॉडल पर निर्भर करती हैं। क्लाइंट अनुरोध और
प्रतिक्रियाएँ लॉग करता है, इसलिए संवेदनशील जानकारी वाले लॉग साझा न करें।

### Microsoft Foundry मॉडल कॉन्फ़िगरेशन

LangChain4j क्लाइंट Microsoft Foundry द्वारा उपलब्ध कराए गए Azure OpenAI v1-संगत एंडपॉइंट का उपयोग करता है:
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

`AZURE_OPENAI_DEPLOYMENT` का नाम, मॉडल को दिया गया नाम ही होना चाहिए
परिनियोजित करते समय, जो अंतर्निहित मॉडल के नाम से अलग हो सकता है।

## निर्भरताएँ

इस प्रोजेक्ट के लिए निम्नलिखित प्रमुख निर्भरताएँ आवश्यक हैं:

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

सर्वर Streamable HTTP परिवहन पर स्विच करता है `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## प्रोजेक्ट बनाएँ

Maven का उपयोग करके प्रोजेक्ट बनाएँ:
```bash
./mvnw clean verify
```

Windows पर चलाएँ `.\mvnw.cmd clean verify`. परीक्षण एक यादृच्छिक लूपबैक
पोर्ट शुरू करते हैं और हर कैलकुलेटर टूल को खोजने तथा कॉल करने के लिए MCP Java SDK 2.2.0 और LangChain4j 1.24.1 का उपयोग करते हैं।
हर कैलकुलेटर टूल।
क्लाउड क्रेडेंशियल की आवश्यकता नहीं है। Microsoft Foundry को लाइव कॉल करना एक
अलग चरण है, जिसके लिए क्रेडेंशियल आवश्यक हैं।

सर्वर इस पते पर बाइंड होता है `127.0.0.1` और Host तथा Origin हेडर को
लूपबैक अनुमति-सूचियों के विरुद्ध सत्यापित करता है। हर अनुरोध अपना संस्करण और क्षमताएँ साथ लेकर आता है।

## सर्वर चलाएँ

### Java का उपयोग करें

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### MCP Inspector का उपयोग करें

MCP सेवाओं के साथ इंटरैक्ट करने के लिए MCP Inspector एक उपयोगी टूल है। इस कैलकुलेटर सेवा के साथ इसका उपयोग करने के लिए:

1. **MCP Inspector इंस्टॉल करें और चलाएँ** एक नई टर्मिनल विंडो में:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **वेब UI खोलें** ऐप द्वारा दिखाए गए URL पर क्लिक करके (आमतौर पर http://localhost:6274)

3. **कनेक्शन कॉन्फ़िगर करें**:
   - परिवहन प्रकार को "Streamable HTTP" पर सेट करें
   - URL को अपने चालू सर्वर के MCP एंडपॉइंट पर सेट करें: `http://127.0.0.1:8080/mcp`
   - "Connect" पर क्लिक करें

4. **टूल का उपयोग करें**:
   - उपलब्ध कैलकुलेटर संचालन देखने के लिए "List Tools" पर क्लिक करें
   - कोई टूल चुनें और संचालन चलाने के लिए "Run Tool" पर क्लिक करें

निम्नलिखित ऐतिहासिक Inspector v0.10.2 स्क्रीनशॉट केवल एक `divide`
परिणाम दिखाता है। इसका SSE परिवहन और `/sse` URL ऊपर दिए गए मौजूदा सेटअप से मेल नहीं खाते।

![पुराने Inspector में 1 को 2 से भाग देने पर 0.50 का सफल परिणाम दिखाया गया है।](../../../../../../translated_images/hi/tool.c75a0b2380efcf1a.webp)

मौजूदा प्रोटोकॉल की निश्चितता से जाँच करने के लिए, प्रोटोकॉल युग स्पष्ट रूप से दें:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

टूल यह लौटाता है `5.00 + 3.00 = 8.00`. अन्यथा, तदर्थ Inspector लक्ष्य
पुराने प्रोटोकॉल युग को डिफ़ॉल्ट मानते हैं।

### Docker का उपयोग करें

इस प्रोजेक्ट में कंटेनर परिनियोजन के लिए Dockerfile शामिल है:

1. **Docker इमेज बनाएँ**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Docker कंटेनर चलाएँ**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

इससे ये काम होंगे:
- Maven 3.9.16 और Eclipse Temurin 25 के साथ बहु-चरणीय Docker इमेज बनाएँ
- अनुकूलित कंटेनर इमेज बनाएँ
- सेवा को पोर्ट 8080 पर उपलब्ध कराएँ
- कंटेनर के भीतर MCP कैलकुलेटर सेवा शुरू करें

सेवा को यहाँ एक्सेस कर सकते हैं `http://localhost:8080` कंटेनर चालू होने पर।
`SERVER_ADDRESS` कंटेनर पोर्ट फ़ॉरवर्डिंग की अनुमति देता है; प्रकाशित होस्ट पोर्ट
केवल लूपबैक तक सीमित रहता है। किसी भी गैर-स्थानीय परिनियोजन से पहले अनुमति-सूचियों और प्राधिकरण की समीक्षा करें।
कंटेनर में चलाना Maven परीक्षणों से अलग है।

## समस्या निवारण

### मॉडल कनेक्शन की सामान्य समस्याएँ

1. **प्रमाणीकरण त्रुटियाँ**: पुष्टि करें कि `AZURE_OPENAI_API_KEY` इससे संबंधित है
   जिस संसाधन की पहचान इससे होती है `AZURE_OPENAI_ENDPOINT`.
2. **परिनियोजन नहीं मिला**: पुष्टि करें कि `AZURE_OPENAI_DEPLOYMENT` बिल्कुल मेल खाता है
   Microsoft Foundry में परिनियोजन नाम से।
3. **दर सीमा**: परिनियोजन कोटा देखें और सेवा द्वारा लौटाए गए
   अंतराल के बाद फिर से प्रयास करें।
4. **कैलकुलेटर कनेक्शन अस्वीकृत**: पुष्टि करें कि सर्वर पोर्ट पर चल रहा है
   8080. LangChain4j क्लाइंट उपयोग करता है `localhost`, जबकि सर्वर सुनता है
   IPv4 लूपबैक (`127.0.0.1`)पर। यदि `localhost` आपकी मशीन पर IPv6 में रिज़ॉल्व होता है, तो Maven क्लाइंट शुरू करने से पहले Java को IPv4 को प्राथमिकता देने के लिए कॉन्फ़िगर करें:
   आपकी मशीन पर, Java को IPv4 को प्राथमिकता देने के लिए Maven क्लाइंट शुरू करने से पहले कॉन्फ़िगर करें:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   POSIX शेल में, यह उपयोग करें
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` इसके बजाय।

अधिक सहायता के लिए देखें
[LangChain4j दस्तावेज़](https://github.com/langchain4j/langchain4j) और
[Microsoft Foundry दस्तावेज़](https://learn.microsoft.com/azure/ai-foundry/).

## अपनी समझ जाँचें

क्या सफल स्थानीय परीक्षण के लिए लाइव मॉडल परिनियोजन आवश्यक है? नहीं। Maven परीक्षण
स्थानीय फ़िक्स्चर का उपयोग करते हैं; लाइव मॉडल कॉल के लिए अलग क्रेडेंशियल और परिनियोजन चाहिए।

## सारांश

कैलकुलेटर स्थानीय Streamable HTTP पर अंकगणितीय टूल उपलब्ध कराता है। ऑफ़लाइन
परीक्षण MCP सेवा को वैकल्पिक मॉडल क्लाइंट से अलग करके जाँचते हैं।

## आगे क्या

आगे बढ़ें [अपने पहले क्लाइंट के साथ](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->