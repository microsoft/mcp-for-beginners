# बुनियादी कैलकुलेटर MCP सेवा

> [!NOTE]
> यह पाठ लक्षित करता है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> यह Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK 2.2.0 और Java 25 LTS का उपयोग करता है।
> यह `MODERN` पर स्वतंत्र POST अनुरोधों को संभालता है `/mcp`.

यह सेवा Model Context Protocol के माध्यम से कैलकुलेटर के बुनियादी संचालन उपलब्ध कराती है (MCP) WebFlux Streamable HTTP ट्रांसपोर्ट के साथ Spring Boot का उपयोग करके। इसे MCP कार्यान्वयनों के बारे में सीख रहे शुरुआती लोगों के लिए एक सरल उदाहरण के रूप में बनाया गया है।

## आप क्या सीखेंगे

एक स्थानीय HTTP सर्वर बनाएँ और उसके कैलकुलेटर टूल खोजें या कॉल करें।

अधिक जानकारी के लिए, देखें [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) संदर्भ दस्तावेज़।


## सेवा का उपयोग करें

यह सेवा MCP प्रोटोकॉल के माध्यम से निम्नलिखित टूल उपलब्ध कराती है:

- `add(a, b)`: दो संख्याओं को जोड़ें
- `subtract(a, b)`: पहली संख्या में से दूसरी संख्या घटाएँ
- `multiply(a, b)`: दो संख्याओं का गुणा करें
- `divide(a, b)`: पहली संख्या को दूसरी संख्या से भाग दें (शून्य की जाँच के साथ)
- `power(base, exponent)`: किसी संख्या की घात की गणना करें
- `squareRoot(number)`: वर्गमूल की गणना करें (ऋणात्मक संख्या की जाँच के साथ)
- `modulus(a, b)`: भाग देने पर बचा शेषफल निकालें
- `absolute(number)`: निरपेक्ष मान की गणना करें
- `help()`: उपलब्ध कैलकुलेटर संचालन सूचीबद्ध करें

## आवश्यकताएँ

- Java 25 LTS (JDK), उदाहरण के लिए [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2)। शामिल Maven wrapper, Maven 3.9.16 डाउनलोड करता है।
- [Node.js 26.14.0 LTS](https://nodejs.org/) के लिए `npx`, सर्वर का परीक्षण करने हेतु
  MCP Inspector के साथ।

नीचे दिए गए कमांड इस डायरेक्टरी से चलाएँ।

## निर्भरताएँ

इस प्रोजेक्ट के लिए निम्नलिखित प्रमुख निर्भरताएँ आवश्यक हैं:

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

ट्रांसपोर्ट का चयन यहाँ किया जाता है `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

सर्वर इस पते पर बाइंड होता है `127.0.0.1`। इसका SDK हेडर वैलिडेटर केवल लूपबैक
Host और Origin मानों की अनुमति देता है। इसके लिए सेशन या इनिशियलाइज़ेशन
हैंडशेक की आवश्यकता नहीं है: हर अनुरोध में उसका संस्करण और क्षमताएँ शामिल होती हैं।
यह स्थानीय उदाहरण कॉल करने वालों को प्रमाणित नहीं करता; इसे सार्वजनिक रूप से उपलब्ध न कराएँ।

## प्रोजेक्ट बनाएँ

Maven wrapper का उपयोग करके प्रोजेक्ट बनाएँ:

```bash
./mvnw clean verify
```

Windows पर उपयोग करें `.\mvnw.cmd clean verify`। परीक्षण एक रैंडम स्थानीय पोर्ट शुरू करते हैं,
सभी नौ टूल खोजने और कॉल करने के लिए आधिकारिक SDK क्लाइंट का उपयोग करते हैं, और जाँचते हैं
वायर-स्तर के परिणाम प्रकार, कैश नीति, संस्करण बेमेल और Origin अस्वीकृति।

## सर्वर चलाएँ

### Java का उपयोग करें

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

सर्वर इस पते पर सुनता है `127.0.0.1:8080`। परीक्षण करते समय इसे चालू रखें,
क्योंकि Inspector HTTP के माध्यम से इससे जुड़ता है। इसे जाँचें
`curl http://127.0.0.1:8080/health`; प्रतिक्रिया में शामिल है `"status":"UP"`.

### MCP Inspector का उपयोग करें

MCP सेवाओं के साथ बातचीत करने के लिए MCP Inspector एक उपयोगी टूल है। इस कैलकुलेटर सेवा के साथ इसका उपयोग करने के लिए:

1. **MCP Inspector इंस्टॉल करें और चलाएँ** एक नई टर्मिनल विंडो में:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **वेब UI खोलें** ऐप द्वारा दिखाए गए URL पर क्लिक करके (आमतौर पर http://localhost:6274)

3. **कनेक्शन कॉन्फ़िगर करें**:
   - ट्रांसपोर्ट प्रकार को "Streamable HTTP" पर सेट करें
   - URL को अपने चालू सर्वर के MCP एंडपॉइंट पर सेट करें:
     `http://127.0.0.1:8080/mcp`
   - "Connect" पर क्लिक करें

4. **टूल का उपयोग करें**:
   - उपलब्ध कैलकुलेटर संचालन देखने के लिए "List Tools" पर क्लिक करें
   - कोई टूल चुनें और संचालन चलाने के लिए "Run Tool" पर क्लिक करें

यह ऐतिहासिक Inspector 0.10.2 छवि एक टूल कॉल दिखाती है। इसमें
अप्रचलित HTTP+SSE ट्रांसपोर्ट दिखाया गया है, न कि ऊपर दी गई मौजूदा कनेक्शन सेटिंग्स।

![पुराना Inspector दृश्य, जिसमें भाग देने के इनपुट और 0.50 का सफल परिणाम दिखाया गया है।](../../../../../../translated_images/hi/tool.40e180a7b0d0fe20.webp)

### MCP Inspector को CLI मोड में उपयोग करें

सर्वर चालू होने पर, आप कमांड लाइन से भी इसका परीक्षण कर सकते हैं:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

यह `add` परिणाम का पाठ है `5.00 + 3.00 = 8.00`। इसके अन्य फ़ील्ड
Inspector आउटपुट में अलग-अलग हो सकते हैं।

स्पष्ट रूप से पास करें `--protocol-era modern` ; अन्यथा तदर्थ Inspector लक्ष्य पुराने प्रोटोकॉल युग पर
डिफ़ॉल्ट होते हैं। Inspector अपने CLI आउटपुट को सामान्यीकृत करता है;
कच्ची सर्वर प्रतिक्रिया में यह भी शामिल होता है `resultType: "complete"`, जिसकी जाँच
स्वचालित वायर परीक्षणों में की जाती है।

## समस्या निवारण

यदि क्लाइंट कनेक्ट नहीं कर पा रहा है, तो जाँचें कि सर्वर पोर्ट 8080 पर चल रहा है।
यदि npm रजिस्ट्री में पिन किया गया Inspector पैकेज उपलब्ध नहीं है, तो
[सोर्स-बिल्ड निर्देशों](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
का उपयोग CLI-केवल विकल्प के लिए करें।

## अपनी समझ जाँचें

Inspector का उपयोग करते समय Java सर्वर को चालू रखना क्यों ज़रूरी है? Inspector
सर्वर शुरू करने के बजाय उसके पहले से मौजूद HTTP एंडपॉइंट से कनेक्ट होता है।

## सारांश

स्थानीय सर्वर Streamable HTTP पर कैलकुलेटर टूल उपलब्ध कराता है।

## आगे क्या

आगे बढ़ें [अपना पहला क्लाइंट](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->