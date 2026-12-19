# मूलभूत कॅल्क्युलेटर MCP सेवा

> [!NOTE]
> हा धडा पुढील विनिर्देशनासाठी आहे [MCP विनिर्देशन 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> यामध्ये Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK 2.2.0 आणि Java 25 LTS वापरले आहेत.
> हा `MODERN` transport येथे स्वतंत्र POST विनंत्या हाताळतो `/mcp`.

ही सेवा Model Context Protocol द्वारे कॅल्क्युलेटरची मूलभूत कार्ये पुरवते (MCP) Spring Boot आणि WebFlux Streamable HTTP transport वापरून. MCP अंमलबजावणी शिकणाऱ्या नवशिक्यांसाठी हे एक साधे उदाहरण म्हणून तयार केले आहे.

## तुम्ही काय शिकाल

स्थानिक HTTP सर्व्हर तयार करा आणि त्याची कॅल्क्युलेटर टूल्स शोधा किंवा वापरा.

अधिक माहितीसाठी, [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) संदर्भ दस्तऐवज पाहा.


## सेवा वापरा

सेवा MCP प्रोटोकॉलद्वारे पुढील टूल्स उपलब्ध करून देते:

- `add(a, b)`: दोन संख्यांची बेरीज करा
- `subtract(a, b)`: दुसरी संख्या पहिल्या संख्येतून वजा करा
- `multiply(a, b)`: दोन संख्यांचा गुणाकार करा
- `divide(a, b)`: पहिल्या संख्येला दुसऱ्या संख्येने भागा (शून्याची तपासणी करून)
- `power(base, exponent)`: संख्येचा घात काढा
- `squareRoot(number)`: वर्गमूळ काढा (ऋण संख्येची तपासणी करून)
- `modulus(a, b)`: भागाकारातील बाकी काढा
- `absolute(number)`: निरपेक्ष मूल्य काढा
- `help()`: उपलब्ध कॅल्क्युलेटर क्रियांची यादी दाखवा

## पूर्वतयारी

- Java 25 LTS (JDK), उदाहरणार्थ [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2). समाविष्ट Maven wrapper Maven 3.9.16 डाउनलोड करतो.
- [Node.js 26.14.0 LTS](https://nodejs.org/) याच्या साहाय्याने `npx`, सर्व्हरची चाचणी घेण्यासाठी
  MCP Inspector वापरून.

या निर्देशिकेतून खालील कमांड चालवा.

## अवलंबित्वे

या प्रकल्पासाठी खालील महत्त्वाची अवलंबित्वे आवश्यक आहेत:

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

transport ची निवड येथे केली जाते `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

सर्व्हर येथे बाइंड होतो `127.0.0.1`. त्याचा SDK header validator फक्त loopback
Host आणि Origin मूल्यांना परवानगी देतो. त्याला session किंवा initialization आवश्यक नाही
handshake: प्रत्येक विनंतीमध्ये तिची आवृत्ती आणि capabilities असतात.
हे स्थानिक उदाहरण कॉल करणाऱ्यांचे प्रमाणीकरण करत नाही; ते सार्वजनिकपणे उपलब्ध करू नका.

## प्रकल्प बिल्ड करा

Maven wrapper वापरून प्रकल्प बिल्ड करा:

```bash
./mvnw clean verify
```

Windows वर वापरा `.\mvnw.cmd clean verify`. चाचण्या यादृच्छिक स्थानिक पोर्ट सुरू करतात,
सर्व नऊ टूल्स शोधण्यासाठी आणि वापरण्यासाठी अधिकृत SDK client वापरतात आणि
wire-level परिणामांचे प्रकार, cache policy, आवृत्तीतील विसंगती आणि Origin नाकारणे तपासतात.

## सर्व्हर चालवा

### Java वापरा

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

सर्व्हर येथे ऐकतो `127.0.0.1:8080`. चाचणी करताना तो चालू ठेवा,
कारण Inspector त्याच्याशी HTTP द्वारे जोडतो. त्याची तपासणी
`curl http://127.0.0.1:8080/health`करा; प्रतिसादात `"status":"UP"`.

### MCP Inspector वापरा

MCP सेवांशी संवाद साधण्यासाठी MCP Inspector हे उपयुक्त साधन आहे. या कॅल्क्युलेटर सेवेसह ते वापरण्यासाठी:

1. **MCP Inspector स्थापित करून चालवा** नवीन टर्मिनल विंडोमध्ये:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **वेब UI उघडा** अॅपमध्ये दाखवलेल्या URL वर क्लिक करून (सहसा http://localhost:6274)

3. **कनेक्शन कॉन्फिगर करा**:
   - transport प्रकार "Streamable HTTP" वर सेट करा
   - URL तुमच्या चालू सर्व्हरच्या MCP endpoint वर सेट करा:
     `http://127.0.0.1:8080/mcp`
   - "Connect" वर क्लिक करा

4. **टूल्स वापरा**:
   - उपलब्ध कॅल्क्युलेटर क्रिया पाहण्यासाठी "List Tools" वर क्लिक करा
   - एखादे टूल निवडा आणि क्रिया करण्यासाठी "Run Tool" वर क्लिक करा

या जुन्या Inspector 0.10.2 प्रतिमेत टूल कॉलचे उदाहरण दाखवले आहे. यात
कालबाह्य HTTP+SSE transport दाखवले आहे, वर दिलेल्या सध्याच्या कनेक्शन सेटिंग्ज नव्हे.

![भागाकाराची मूल्ये भरलेला आणि 0.50 चा यशस्वी परिणाम दाखवणारा जुना Inspector.](../../../../../../translated_images/mr/tool.40e180a7b0d0fe20.webp)

### MCP Inspector CLI मोडमध्ये वापरा

सर्व्हर चालू असताना, तुम्ही कमांड लाइनवरूनही त्याची चाचणी घेऊ शकता:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

या `add` परिणामाचा मजकूर `5.00 + 3.00 = 8.00`असा आहे. मधील इतर फील्ड
Inspector आउटपुटमध्ये बदलू शकतात.

हे स्पष्टपणे द्या: `--protocol-era modern` अन्यथा तात्पुरते Inspector targets
जुन्या प्रोटोकॉल कालखंडावर डीफॉल्ट होतात. Inspector त्याचे CLI आउटपुट प्रमाणित स्वरूपात देतो;
कच्च्या सर्व्हर प्रतिसादातही `resultType: "complete"`, याची चाचणी
स्वयंचलित wire चाचण्यांमध्ये केली जाते.

## समस्यानिवारण

क्लायंट जोडू शकत नसल्यास, सर्व्हर पोर्ट 8080 वर चालू आहे याची खात्री करा.
पिन केलेले Inspector पॅकेज तुमच्या npm registry मध्ये नसल्यास,
[सोर्स-बिल्ड सूचना](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
फक्त CLI वापरण्याचा पर्याय म्हणून वापरा.

## तुमची समज तपासा

Inspector वापरताना Java सर्व्हर चालू का ठेवावा? Inspector जोडतो
सर्व्हरचा आधीपासून चालू असलेला HTTP endpoint वापरून, सर्व्हर सुरू करून नव्हे.

## सारांश

स्थानिक सर्व्हर Streamable HTTP द्वारे कॅल्क्युलेटर टूल्स उपलब्ध करून देतो.

## पुढे काय

पुढे सुरू ठेवा [तुमच्या पहिल्या क्लायंटसह](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->