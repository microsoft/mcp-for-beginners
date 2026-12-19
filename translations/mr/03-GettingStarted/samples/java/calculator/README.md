# मूलभूत कॅल्क्युलेटर MCP सेवा

> [!NOTE]
> हा धडा यासाठी आहे [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Java 25 LTS वापरा (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 आणि LangChain4j 1.24.1.
> हे `MODERN` ट्रान्सपोर्ट येथे स्वतंत्र POST विनंत्या हाताळते `/mcp`.

ही सेवा Model Context Protocol द्वारे कॅल्क्युलेटरची मूलभूत कार्ये पुरवते (MCP) WebFlux Streamable HTTP ट्रान्सपोर्टसह Spring Boot वापरून. MCP अंमलबजावणी शिकणाऱ्या नवशिक्यांसाठी हे एक साधे उदाहरण म्हणून तयार केले आहे.

अधिक माहितीसाठी, पहा [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) संदर्भ दस्तऐवजीकरण.

## तुम्ही काय शिकाल

स्थानिक कॅल्क्युलेटर सर्व्हर तयार करा, त्याची साधने शोधा आणि फरक ओळखा
ऑफलाइन प्रोटोकॉल चाचणी आणि मॉडेल-आधारित क्लायंट यांमधील.

## पूर्वतयारी

पुनरावलोकन करा [पहिल्या सर्व्हरचा धडा](../../../01-first-server/README.md) आणि
Java 25 स्थापित करा. आवश्यकतेनुसार समाविष्ट Maven wrapper Maven डाउनलोड करतो.
Inspector साठी Node.js 26.14.0 आवश्यक आहे; पर्यायी मॉडेल क्लायंटसाठी
Microsoft Foundry deployment आणि credentials देखील आवश्यक आहेत.

## आढावा

ही सेवा पुढील गोष्टींचे उदाहरण देते:
- Streamable HTTP ट्रान्सपोर्टसाठी समर्थन (`/mcp` endpoint)
- Spring AI चे वापर करून स्वयंचलित साधन नोंदणी `@Tool` अॅनोटेशन
- कॅल्क्युलेटरची मूलभूत कार्ये:
  - बेरीज, वजाबाकी, गुणाकार, भागाकार
  - घातांकाची गणना आणि वर्गमूळ
  - बाकी (शेष) आणि निरपेक्ष मूल्य
  - गणनांच्या वर्णनांसाठी मदत कार्य

## सेवा वापरा

MCP प्रोटोकॉलद्वारे सेवा पुढील API endpoints उपलब्ध करून देते:

- `add(a, b)`: दोन संख्यांची बेरीज करा
- `subtract(a, b)`: पहिल्या संख्येतून दुसरी संख्या वजा करा
- `multiply(a, b)`: दोन संख्यांचा गुणाकार करा
- `divide(a, b)`: पहिल्या संख्येला दुसऱ्या संख्येने भागा (शून्याची तपासणीसह)
- `power(base, exponent)`: एखाद्या संख्येचा घात काढा
- `squareRoot(number)`: वर्गमूळ काढा (ऋण संख्येची तपासणीसह)
- `modulus(a, b)`: भागाकार करताना उरलेली बाकी काढा
- `absolute(number)`: निरपेक्ष मूल्य काढा
- `help()`: उपलब्ध गणनांबद्दल माहिती मिळवा

## चाचणी क्लायंट

एक साधा चाचणी क्लायंट समाविष्ट आहे `com.microsoft.mcp.sample.client` पॅकेज. हे `SDKClient` वर्ग कॅल्क्युलेटर सेवेची उपलब्ध कार्ये दाखवतो.

## LangChain4j क्लायंट वापरा

प्रकल्पात LangChain4j चे उदाहरण क्लायंट समाविष्ट आहे
`com.microsoft.mcp.sample.client.LangChain4jClient` जे दाखवते की कसे
कॅल्क्युलेटर सेवा Microsoft Foundry मॉडेलसह एकत्रित करावी.

### पूर्वतयारी

1. Microsoft Foundry संसाधन तयार करा आणि सक्रिय मॉडेल तैनात करा, उदाहरणार्थ
   `gpt-5.1`.
2. मॉडेलचा endpoint, API key आणि deployment नाव सेट करा:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   PowerShell मध्ये, हे वापरा:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. तपासा
   [Microsoft Foundry मॉडेल निवृत्तीचे वेळापत्रक](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   deployment निवडण्यापूर्वी.
4. कॅल्क्युलेटर सर्व्हर येथे चालू असल्याची खात्री करा `localhost:8080`.

### LangChain4j क्लायंट चालवा

हे उदाहरण पुढील गोष्टी दाखवते:
- Streamable HTTP ट्रान्सपोर्टद्वारे कॅल्क्युलेटर MCP सर्व्हरशी जोडणे (`http://localhost:8080/mcp`)
- कॅल्क्युलेटर कार्यांचा वापर करणारा चॅटबॉट तयार करण्यासाठी LangChain4j वापरणे
- तैनात केलेल्या Microsoft Foundry मॉडेलसह एकत्रीकरण

कार्यक्षमता दाखवण्यासाठी क्लायंट पुढील नमुना क्वेरी पाठवतो:
1. दोन संख्यांची बेरीज काढणे
2. एखाद्या संख्येचे वर्गमूळ काढणे
3. उपलब्ध कॅल्क्युलेटर कार्यांबद्दल मदत माहिती मिळवणे

सर्व्हर चालू असताना, या प्रकल्पाच्या डिरेक्टरीमध्ये दुसरे टर्मिनल उघडा आणि
क्लायंट चालवा. क्लायंट चाचणी स्रोतांमध्ये असल्याने, त्याला चाचणी
classpath आवश्यक आहे:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

PowerShell मध्ये, हे वापरा:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

मॉडेल कॅल्क्युलेटर साधने कशी वापरते हे पाहण्यासाठी कन्सोल आउटपुट तपासा.
प्रतिसाद तैनात केलेल्या मॉडेलवर अवलंबून असतात. क्लायंट विनंत्या आणि
प्रतिसाद नोंदवतो; त्यामुळे संवेदनशील माहिती असलेल्या नोंदी शेअर करू नका.

### Microsoft Foundry मॉडेल संरचना

LangChain4j क्लायंट Microsoft Foundry द्वारे उपलब्ध केलेला Azure OpenAI v1-सुसंगत endpoint वापरतो:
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

`AZURE_OPENAI_DEPLOYMENT` हे मॉडेलला दिलेल्या नावाशी जुळले पाहिजे
तैनात करताना, जे अंतर्निहित मॉडेलच्या नावापेक्षा वेगळे असू शकते.

## अवलंबित्वे

प्रकल्पाला पुढील महत्त्वाच्या अवलंबित्वांची आवश्यकता आहे:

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

सर्व्हर Streamable HTTP ट्रान्सपोर्टवर स्विच करतो `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## प्रकल्प बिल्ड करा

Maven वापरून प्रकल्प बिल्ड करा:
```bash
./mvnw clean verify
```

Windows वर चालवा `.\mvnw.cmd clean verify`. चाचण्या यादृच्छिक loopback
port वापरतात आणि प्रत्येक कॅल्क्युलेटर साधन शोधण्यासाठी व वापरण्यासाठी MCP Java SDK 2.2.0 आणि LangChain4j 1.24.1 वापरतात.
प्रत्येक कॅल्क्युलेटर साधन.
क्लाउड credentials ची गरज नाही. Microsoft Foundry वरील थेट कॉल ही
वेगळी, credentials वर अवलंबून असलेली पायरी आहे.

सर्व्हर येथे bind होतो `127.0.0.1` आणि Host व Origin headers ची तपासणी
loopback allowlists नुसार करतो. प्रत्येक विनंतीमध्ये तिची स्वतःची आवृत्ती आणि क्षमता असतात.

## सर्व्हर चालवा

### Java वापरा

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### MCP Inspector वापरा

MCP सेवांशी संवाद साधण्यासाठी MCP Inspector हे एक उपयुक्त साधन आहे. या कॅल्क्युलेटर सेवेसह ते वापरण्यासाठी:

1. **MCP Inspector स्थापित करा आणि चालवा** नवीन टर्मिनल विंडोमध्ये:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **वेब UI उघडा** अॅपने दाखवलेल्या URL वर क्लिक करून (सामान्यतः http://localhost:6274)

3. **कनेक्शन कॉन्फिगर करा**:
   - ट्रान्सपोर्ट प्रकार "Streamable HTTP" वर सेट करा
   - URL तुमच्या चालू सर्व्हरच्या MCP endpoint वर सेट करा: `http://127.0.0.1:8080/mcp`
   - "Connect" वर क्लिक करा

4. **साधने वापरा**:
   - उपलब्ध कॅल्क्युलेटर कार्ये पाहण्यासाठी "List Tools" वर क्लिक करा
   - एखादे साधन निवडा आणि कार्य चालवण्यासाठी "Run Tool" वर क्लिक करा

खालील ऐतिहासिक Inspector v0.10.2 स्क्रीनशॉटमध्ये फक्त `divide`
परिणाम दाखवला आहे. त्याचा SSE ट्रान्सपोर्ट आणि `/sse` URL वरील सध्याच्या सेटअपचा भाग नाही.

![जुन्या Inspector मध्ये 1 ला 2 ने भागल्यावर 0.50 असा यशस्वी परिणाम दिसतो.](../../../../../../translated_images/mr/tool.c75a0b2380efcf1a.webp)

सध्याच्या प्रोटोकॉलची निश्चित CLI तपासणी करण्यासाठी, प्रोटोकॉलचा कालखंड स्पष्टपणे द्या:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

साधन पुढील परिणाम देते `5.00 + 3.00 = 8.00`. अन्यथा, तात्पुरती Inspector लक्ष्ये
जुन्या प्रोटोकॉल कालखंडाला default मानतात.

### Docker वापरा

कंटेनरमध्ये तैनातीसाठी प्रकल्पात Dockerfile समाविष्ट आहे:

1. **Docker image बिल्ड करा**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Docker container चालवा**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

यामुळे पुढील गोष्टी होतील:
- Maven 3.9.16 आणि Eclipse Temurin 25 वापरून बहु-टप्प्यांची Docker image बिल्ड होईल
- ऑप्टिमाइझ केलेली container image तयार होईल
- सेवा 8080 पोर्टवर उपलब्ध होईल
- कंटेनरमध्ये MCP कॅल्क्युलेटर सेवा सुरू होईल

तुम्ही सेवेला येथे प्रवेश करू शकता `http://localhost:8080` कंटेनर चालू झाल्यावर.
`SERVER_ADDRESS` कंटेनर पोर्ट फॉरवर्डिंगची परवानगी देते; प्रकाशित host port
फक्त loopback साठी उपलब्ध राहतो. स्थानिक नसलेल्या कोणत्याही
तैनातीपूर्वी allowlists आणि authorization तपासा. कंटेनरमधील अंमलबजावणी Maven चाचण्यांपासून वेगळी आहे.

## समस्यानिवारण

### मॉडेल कनेक्शनमधील सामान्य समस्या

1. **प्रमाणीकरण त्रुटी**: खात्री करा की `AZURE_OPENAI_API_KEY` याचा संबंध
   ने ओळखलेल्या संसाधनाशी आहे `AZURE_OPENAI_ENDPOINT`.
2. **Deployment आढळले नाही**: खात्री करा की `AZURE_OPENAI_DEPLOYMENT` अगदी तंतोतंत जुळते
   Microsoft Foundry मधील deployment नावाशी.
3. **दर मर्यादा**: deployment कोटा तपासा आणि सेवा प्रतिसादात दिलेल्या
   कालावधीनंतर पुन्हा प्रयत्न करा.
4. **कॅल्क्युलेटर कनेक्शन नाकारले**: सर्व्हर या पोर्टवर चालू असल्याची खात्री करा
   8080. LangChain4j क्लायंट वापरतो `localhost`, तर सर्व्हर येथे ऐकत असतो
   IPv4 loopback (`127.0.0.1`). जर `localhost` तुमच्या मशीनवर IPv6 ला resolve होत असेल, तर Maven क्लायंट सुरू करण्यापूर्वी Java ला IPv4 वापरण्यास प्राधान्य देण्यासाठी कॉन्फिगर करा:
   तुमच्या मशीनवर IPv6 ला resolve होत असेल, तर Maven क्लायंट सुरू करण्यापूर्वी Java ला IPv4 वापरण्यास प्राधान्य देण्यासाठी कॉन्फिगर करा:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   POSIX shell मध्ये, हे वापरा
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` त्याऐवजी.

अधिक मदतीसाठी, पहा
[LangChain4j दस्तऐवजीकरण](https://github.com/langchain4j/langchain4j) आणि
[Microsoft Foundry दस्तऐवजीकरण](https://learn.microsoft.com/azure/ai-foundry/).

## तुमची समज तपासा

स्थानिक चाचणी यशस्वी होण्यासाठी थेट मॉडेल deployment आवश्यक आहे का? नाही. Maven चाचण्या
स्थानिक fixtures वापरतात; थेट मॉडेल कॉलसाठी स्वतंत्र credentials आणि deployment आवश्यक आहे.

## सारांश

कॅल्क्युलेटर स्थानिक Streamable HTTP द्वारे अंकगणिताची साधने उपलब्ध करून देतो. ऑफलाइन
चाचण्या MCP सेवेची, पर्यायी मॉडेल क्लायंटपासून स्वतंत्रपणे चाचणी करतात.

## पुढे काय

पुढे सुरू ठेवा [तुमच्या पहिल्या क्लायंटसह](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->