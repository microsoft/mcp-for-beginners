# MCP के साथ शुरुआत करना

यह पाठ लक्षित है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** शुरुआती। **अनुमानित समय:** सेटअप को छोड़कर 45–90 मिनट।
**पूर्वापेक्षा:** [मुख्य अवधारणाएँ](../../01-CoreConcepts/README.md) और बुनियादी
अपनी चुनी हुई भाषा में प्रोग्रामिंग।

**यात्रा:** [पिछला: मुख्य अवधारणाएँ](../../01-CoreConcepts/README.md) |
[अगला: क्लाइंट बनाएँ](../02-client/README.md).

Model Context Protocol के साथ अपने पहले कदमों में आपका स्वागत है (MCP)! चाहे आप MCP के लिए नए हों या अपनी समझ को और गहरा करना चाहते हों, यह मार्गदर्शिका आपको आवश्यक सेटअप और विकास प्रक्रिया से परिचित कराएगी। आप जानेंगे कि MCP AI मॉडल और एप्लिकेशन के बीच सहज एकीकरण कैसे संभव बनाता है, और MCP-संचालित समाधान बनाने तथा उनका परीक्षण करने के लिए अपना परिवेश जल्दी से तैयार करना सीखेंगे।

> संक्षेप में; यदि आप AI ऐप बनाते हैं, तो आप जानते हैं कि अपने LLM में टूल और अन्य संसाधन जोड़ सकते हैं (बड़ा भाषा मॉडल), ताकि LLM को अधिक जानकारी हो। हालाँकि, यदि आप उन टूल और संसाधनों को किसी सर्वर पर रखते हैं, तो ऐप और सर्वर की क्षमताओं का उपयोग कोई भी क्लाइंट कर सकता है/LLM के बिना।

## अवलोकन

यह पाठ आपको एक बुनियादी MCP सर्वर बनाने और उसका परीक्षण करने का मार्गदर्शन देता है।
अगले पाठ में उससे कनेक्ट होने वाला क्लाइंट प्रस्तुत किया गया है।

Model Context Protocol (MCP) एक खुला प्रोटोकॉल है जो मानकीकृत करता है कि एप्लिकेशन LLM को संदर्भ कैसे उपलब्ध कराते हैं। MCP को AI एप्लिकेशन के लिए USB-C पोर्ट की तरह समझें—यह AI मॉडल को अलग-अलग डेटा स्रोतों और टूल से जोड़ने का एक मानकीकृत तरीका प्रदान करता है।

## सीखने के उद्देश्य

इस पाठ के अंत तक, आप यह कर सकेंगे:

- C में MCP के लिए विकास परिवेश सेट अप करना#, Java, Python, TypeScript और Rust
- भाषा-विशिष्ट टूल और संसाधनों वाला स्थानीय MCP सर्वर बनाना
- सर्वर का परीक्षण करना और सेटअप की आम समस्याओं का निवारण करना

## अपना MCP परिवेश सेट अप करना

MCP पर काम शुरू करने से पहले, अपना विकास परिवेश तैयार करना और बुनियादी कार्यप्रवाह समझना महत्वपूर्ण है। यह अनुभाग आपको शुरुआती सेटअप चरणों से परिचित कराएगा, ताकि MCP के साथ सहज शुरुआत हो सके।

### पूर्वापेक्षाएँ

MCP विकास शुरू करने से पहले, सुनिश्चित करें कि आपके पास ये हैं:

- **विकास परिवेश**: अपनी चुनी हुई भाषा के लिए (C#, Java, Python, TypeScript या Rust)
- **IDE/संपादक**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm या कोई भी आधुनिक कोड संपादक
- **पैकेज प्रबंधक**: NuGet, Maven/Gradle, pip, npm/yarn या Cargo
- **API कुंजियाँ**: स्थानीय सर्वर के लिए आवश्यक नहीं। AI सेवा को कॉल करने वाले उदाहरणों
  के लिए कुंजी की आवश्यकता हो सकती है; इसे कभी भी स्रोत नियंत्रण में कमिट न करें।

## बुनियादी MCP सर्वर संरचना

MCP सर्वर में आमतौर पर ये शामिल होते हैं:

- **सर्वर कॉन्फ़िगरेशन**: पोर्ट, प्रमाणीकरण और अन्य सेटिंग सेट अप करें
- **संसाधन**: LLM के लिए उपलब्ध कराया गया डेटा और संदर्भ
- **टूल**: ऐसी कार्यक्षमता जिसे मॉडल चला सकते हैं
- **प्रॉम्प्ट**: पाठ बनाने या उसकी संरचना तय करने के टेम्पलेट

अभ्यास में, आप एक सर्वर बनाएँगे, एक टूल पंजीकृत करेंगे और उसे शुरू करेंगे, ताकि वह
अनुरोधों को संभाल सके। TypeScript उदाहरण अभिवादन संसाधन
और कोड-समीक्षा प्रॉम्प्ट भी पंजीकृत करता है।

### एक अनुरोध और प्रतिक्रिया कैसी दिखती है

SDK आपके लिए JSON-RPC एनवेलप बनाता है, लेकिन लॉग या Inspector ट्रेस पढ़ते समय इसे
पहचानना उपयोगी है। यहाँ एक `tools/call` उस
`add` टूल का अनुरोध है जिसे आप बनाएँगे, और उसके बाद उसका परिणाम। इसकी संरचना मेल खाती है
पाठ्यक्रम के [साझा वायर ट्रांसक्रिप्ट से](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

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

| फ़ील्ड | इसका अर्थ |
| --- | --- |
| `jsonrpc`, `id` | JSON-RPC 2.0 फ़्रेमिंग। प्रतिक्रिया अनुरोध का `id` दोहराती है, ताकि क्लाइंट उनका मिलान कर सके। पुनः प्रयास में नया `id`. |
| `method`, `params.name`, `params.arguments` | क्या करना है: इस `add` टूल को इन तर्कों के साथ कॉल करें। |
| `_meta` › `protocolVersion` | हर अनुरोध में आवश्यक। यदि सर्वर इस संस्करण का समर्थन नहीं करता है, तो वह `-32022` जवाब देता है। |
| `_meta` › `clientCapabilities` | हर अनुरोध में आवश्यक, भले ही खाली हो। सर्वर को पहले के अनुरोधों से क्षमताओं का अनुमान नहीं लगाना चाहिए। |
| `_meta` › `clientInfo` | वैकल्पिक। क्लाइंट को इसे भेजना चाहिए। यह स्व-रिपोर्ट किया जाता है और सत्यापित नहीं होता, इसलिए सर्वर को सुरक्षा संबंधी निर्णयों के लिए इसका उपयोग नहीं करना चाहिए। क्रेडेंशियल परिवहन माध्यम में जाते हैं, जैसे HTTP `Authorization` हेडर में, यहाँ नहीं। |
| `result.resultType` | 2026-07-28 के परिणामों में आवश्यक। `complete` का अर्थ है कि यह अंतिम उत्तर है। |
| `result.content` | टूल का आउटपुट। विफल टूल कॉल भी एक परिणाम है, जिसमें `isError: true`. |
| `result._meta` › `serverInfo` | वैकल्पिक। सर्वर को इसे भेजना चाहिए; यह स्व-रिपोर्ट किया जाता है, जैसे `clientInfo`. |

इससे पहले कोई `initialize` हैंडशेक नहीं होता और कोई सत्र ID नहीं होती: हर
अनुरोध में अपना संस्करण और क्षमताएँ होती हैं। HTTP पर समान मान
इनमें भी प्रतिबिंबित होते हैं `Mcp-Method`, `Mcp-Name`, और `MCP-Protocol-Version`
हेडर में, जिनसे आपका परिचय होगा [HTTP स्ट्रीमिंग](../06-http-streaming/README.md).
प्रति-अनुरोध फ़ील्ड की पूरी सूची के लिए देखें
[सामान्य फ़ील्ड: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## परीक्षण और डिबगिंग

अपने MCP सर्वर का परीक्षण शुरू करने से पहले, डिबगिंग के उपलब्ध टूल और सर्वोत्तम तरीकों को समझना महत्वपूर्ण है। प्रभावी परीक्षण यह सुनिश्चित करता है कि आपका सर्वर अपेक्षा के अनुरूप काम करे और समस्याओं की जल्दी पहचान करके उन्हें हल करने में मदद करता है। निम्नलिखित अनुभाग में आपके MCP कार्यान्वयन को सत्यापित करने के सुझाए गए तरीके दिए गए हैं।

MCP सर्वर के परीक्षण और डिबगिंग में आपकी मदद के लिए टूल उपलब्ध कराता है:

- **Inspector टूल**, यह ग्राफ़िकल इंटरफ़ेस आपको अपने सर्वर से कनेक्ट करने और उसके टूल, प्रॉम्प्ट तथा संसाधनों का परीक्षण करने देता है।
- **curl**, आप curl जैसे कमांड-लाइन टूल या HTTP कमांड बनाने और चलाने में सक्षम अन्य क्लाइंट का उपयोग करके भी अपने सर्वर से कनेक्ट कर सकते हैं।

### MCP Inspector का उपयोग करना

यह [MCP Inspector](https://github.com/modelcontextprotocol/inspector) एक दृश्य परीक्षण टूल है जो आपकी मदद करता है:

1. **सर्वर की क्षमताएँ खोजें**: उपलब्ध संसाधनों, टूल और प्रॉम्प्ट का अपने-आप पता लगाएँ
2. **टूल निष्पादन का परीक्षण करें**: अलग-अलग पैरामीटर आज़माएँ और वास्तविक समय में प्रतिक्रियाएँ देखें
3. **सर्वर का मेटाडेटा देखें**: सर्वर की जानकारी, स्कीमा और कॉन्फ़िगरेशन जाँचें

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

निर्मित [TypeScript समाधान](./solution/typescript/README.md).
Inspector में आधुनिक प्रोटोकॉल युग चुनें, फिर सर्वर से कनेक्ट करें और
उसके टूल सूचीबद्ध करें। यदि आपके npm रजिस्ट्री में संस्करण 2.18.0 उपलब्ध नहीं है, तो देखें
यह [Inspector पाठ](../13-mcp-inspector/README.md#installation) आधिकारिक रिलीज़ के
विकल्प के लिए।

यह पुराना Inspector 0.8.0 स्क्रीनशॉट कनेक्ट किए गए stdio सर्वर का उदाहरण दिखाता है:
हरा **कनेक्टेड** संकेतक दिखाई देता है। इसका लेआउट और टैब
Inspector 2.18.0 के संदर्भ के रूप में उपयोग करने योग्य नहीं हैं।

![Inspector 0.8.0 में कनेक्ट किया गया stdio सर्वर और हरा कनेक्टेड संकेतक दिखाया गया है।](../../../../translated_images/hi/connected.73d1e042c24075d3.webp)

## सेटअप की आम समस्याएँ और समाधान

| समस्या | संभावित समाधान |
|-------|-------------------|
| कनेक्शन अस्वीकृत | जाँचें कि सर्वर चल रहा है और पोर्ट सही है |
| टूल निष्पादन संबंधी त्रुटियाँ | पैरामीटर सत्यापन और त्रुटि प्रबंधन की समीक्षा करें |
| प्रमाणीकरण विफलताएँ | API कुंजियों और अनुमतियों की पुष्टि करें |
| स्कीमा सत्यापन त्रुटियाँ | सुनिश्चित करें कि पैरामीटर निर्धारित स्कीमा से मेल खाते हैं |
| सर्वर शुरू नहीं हो रहा | पोर्ट टकराव या अनुपलब्ध निर्भरताएँ जाँचें |
| CORS त्रुटियाँ | क्रॉस-ओरिजिन अनुरोधों के लिए उचित CORS हेडर कॉन्फ़िगर करें |
| प्रमाणीकरण संबंधी समस्याएँ | टोकन की वैधता और अनुमतियों की पुष्टि करें |

## स्थानीय विकास

स्थानीय विकास में, क्लाइंट सर्वर को सबप्रोसेस के रूप में शुरू कर सकता है और
मानक इनपुट और आउटपुट के माध्यम से संदेशों का आदान-प्रदान कर सकता है (stdio)।
[TypeScript समाधान](./solution/typescript/README.md) इसे बनाने का तरीका बताता है
और चलाता है। यह stdin पर MCP संदेशों की प्रतीक्षा करता है और HTTP पोर्ट नहीं खोलता;
ब्राउज़र URL से इससे कनेक्ट करने का प्रयास न करें।

## अपना पहला MCP सर्वर बनाना

हमने पिछले पाठ में [मुख्य अवधारणाओं](../../01-CoreConcepts/README.md) पर चर्चा की; अब उस ज्ञान को उपयोग में लाने का समय है।

### सर्वर क्या कर सकता है

कोड लिखना शुरू करने से पहले, आइए याद कर लें कि सर्वर क्या कर सकता है:

उदाहरण के लिए, MCP सर्वर ये कर सकता है:

- स्थानीय फ़ाइलों और डेटाबेस तक पहुँच
- दूरस्थ API से कनेक्ट
- गणनाएँ करना
- अन्य टूल और सेवाओं के साथ एकीकरण
- परस्पर क्रिया के लिए उपयोगकर्ता इंटरफ़ेस उपलब्ध कराना

अब जब हमें पता है कि हम इसके लिए क्या कर सकते हैं, तो कोड लिखना शुरू करें।

## अभ्यास: सर्वर बनाना

एक भाषा चुनें और प्रत्येक चरण में उसके अनुभाग का पालन करें। सर्वर बनाने के लिए:

- MCP SDK इंस्टॉल करें।
- प्रोजेक्ट बनाएँ और उसकी संरचना सेट अप करें।
- सर्वर कोड लिखें।
- सर्वर का परीक्षण करें।

### -1- प्रोजेक्ट बनाएँ

#### TypeScript

चेक-इन किया गया [TypeScript समाधान](solution/typescript/README.md)उपयोग करें, या नया ES मॉड्यूल प्रोजेक्ट बनाएँ:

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

Java के लिए, Spring Boot प्रोजेक्ट बनाएँ:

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

zip फ़ाइल निकालें:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

निम्नलिखित पूरा कॉन्फ़िगरेशन अपनी *pom.xml* फ़ाइल में जोड़ें:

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

चेक-इन किया गया नमूना Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK
2.2.0 और Java 25 का उपयोग करता है। किसी snapshot या milestone रिपॉज़िटरी की आवश्यकता नहीं है।

स्व-निहित आधुनिक प्रोटोकॉल चुनें, जिसे यहाँ पर सर्व किया जाता है `/mcp`,
*src/main/resources/application.properties*. ट्रांसपोर्ट के
डिफ़ॉल्ट पर निर्भर न रहें और न ही पुराने सत्र-आधारित Streamable HTTP मोड का विकल्प चुनें:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

स्थानीय HTTP सर्वर के लिए, चेक-इन की गई
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
को अपने प्रोजेक्ट में उसी पैकेज पथ पर कॉपी करें। यह लूपबैक एक्सेस के लिए Host और Origin हेडर को सत्यापित करता है। सर्वर स्थानीय उदाहरण है, सुरक्षित दूरस्थ
डिप्लॉयमेंट नहीं।
(यह स्थान रिक्त है)

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- निर्भरताएँ जोड़ें

अब जब आपने अपना प्रोजेक्ट बना लिया है, तो आगे निर्भरताएँ जोड़ें:

#### TypeScript

Node.js 26.14.0 LTS का उपयोग करें। विभाजित SDK इंस्टॉल करें, पुराना मोनोलिथिक पैकेज नहीं:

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

macOS या Linux पर, परिवेश सक्रिय करने के लिए इसके बजाय `source venv/bin/activate`
का उपयोग करें।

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

### -3- प्रोजेक्ट फ़ाइलें बनाएँ

#### TypeScript

इस [समाधान पैकेज](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) में पुनरुत्पादित किए जा सकने वाला lockfile और बिल्ड स्क्रिप्ट शामिल हैं। इसका उपयोग करें `tsconfig.json`, बनाएँ `src/index.ts`और इसके साथ बिल्ड करें `npm run build`.

#### Python

अपने संपादक में *server.py* नाम की फ़ाइल बनाएँ।

#### .NET

आवश्यक NuGet पैकेज इंस्टॉल करें (यह पाठ .NET 10 SDK का उपयोग करता है):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

Java Spring Boot प्रोजेक्ट के लिए, प्रोजेक्ट संरचना अपने-आप बनाई जाती है।

#### Rust

Rust के लिए, *src/main.rs* फ़ाइल डिफ़ॉल्ट रूप से बनती है, जब आप `cargo init`चलाते हैं। फ़ाइल खोलें और डिफ़ॉल्ट कोड मिटा दें।

### -4- सर्वर कोड बनाएँ

#### TypeScript

आधुनिक सर्वर और सर्विंग एंट्री इंपोर्ट करें। पंजीकरण को फ़ैक्टरी में रखें; सर्विंग एंट्री खोज, प्रति-अनुरोध मेटाडेटा और वायर परिणाम फ़ील्ड जोड़ती है।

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

Java के लिए, सर्वर के मुख्य घटक बनाएँ। पहले मुख्य एप्लिकेशन क्लास में संशोधन करें:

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

कैलकुलेटर सेवा बनाएँ *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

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
<summary>वैकल्पिक Java डायग्नोस्टिक घटक</summary>

ये अतिरिक्त चीज़ें उत्पादन परिवेश के लिए सर्वर को सुरक्षित नहीं करतीं
; दूरस्थ डिप्लॉयमेंट के लिए अतिरिक्त नियंत्रणों की आवश्यकता होती है।

स्टार्टअप कॉन्फ़िगरेशन बनाएँ *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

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

हेल्थ कंट्रोलर बनाएँ *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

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

एक्सेप्शन हैंडलर बनाएँ *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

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

कस्टम बैनर बनाएँ *src/main/resources/banner.txt*:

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

के शीर्ष पर निम्नलिखित कोड जोड़ें *src/main.rs* फ़ाइल में। इससे आपके MCP सर्वर के लिए आवश्यक लाइब्रेरी और मॉड्यूल इंपोर्ट होते हैं।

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

कैलकुलेटर सर्वर एक सरल सर्वर होगा, जो दो संख्याओं को जोड़ सकता है। कैलकुलेटर अनुरोध को दर्शाने के लिए एक struct बनाएँ।

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

इसके बाद, कैलकुलेटर सर्वर को दर्शाने के लिए एक struct बनाएँ। इस struct में टूल राउटर होगा, जिसका उपयोग टूल पंजीकृत करने के लिए किया जाता है।

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

अब, हम `Calculator` struct को लागू करके सर्वर का नया इंस्टेंस बना सकते हैं और सर्वर की जानकारी देने के लिए सर्वर हैंडलर लागू कर सकते हैं।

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

अंत में, सर्वर शुरू करने के लिए हमें main फ़ंक्शन लागू करना होगा। यह फ़ंक्शन `Calculator` struct का एक इंस्टेंस बनाएगा और इसे मानक इनपुट/आउटपुट के ज़रिए सर्व करेगा।

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

अब सर्वर अपने बारे में बुनियादी जानकारी देने के लिए तैयार है। इसके बाद, हम जोड़ करने वाला एक टूल जोड़ेंगे।

### -5- टूल और संसाधन जोड़ना

निम्नलिखित कोड जोड़कर एक टूल और संसाधन जोड़ें:

#### TypeScript

फ़ैक्टरी के भीतर, पूर्ण स्कीमा वाला एक टूल और एक संसाधन टेम्पलेट पंजीकृत करें:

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

टूल के परिणामों में `content`होते हैं; संसाधन के परिणामों में `contents`होते हैं। SDK `resultType: "complete"` को वायर सीमा पर जोड़ता है।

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

पिछले कोड में हमने:

- एक टूल परिभाषित किया `add` जो पैरामीटर लेता है `a` और `b`दोनों पूर्णांक हैं।
- एक संसाधन बनाया जिसका नाम `greeting` है और जो पैरामीटर लेता है `name`.

#### .NET

इसे अपनी Program.cs फ़ाइल में जोड़ें:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

पिछले चरण में टूल पहले ही बनाए जा चुके हैं।

#### Rust

एक नया टूल इसके अंदर जोड़ें `impl Calculator` ब्लॉक:

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- अंतिम कोड

आइए, सर्वर शुरू करने के लिए ज़रूरी आख़िरी कोड जोड़ें:

#### TypeScript

पुराने कनेक्शन को हाथ से जोड़ने के बजाय फ़ैक्टरी को सर्व करें। पूरा करें `src/index.ts`:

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

निम्नलिखित सामग्री वाली Program.cs फ़ाइल बनाएँ:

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

आपकी पूरी मुख्य एप्लिकेशन क्लास कुछ इस तरह दिखनी चाहिए:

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

Rust सर्वर का अंतिम कोड कुछ इस तरह दिखना चाहिए:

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

### -7- सर्वर का परीक्षण करें

निम्नलिखित कमांड से सर्वर शुरू करें:

#### TypeScript

क्लाइंट से कनेक्ट करने से पहले बिल्ड करें:

```sh
npm run build
```

`npm start` stdin पर JSON-RPC की प्रतीक्षा करता है। क्लाइंट या Inspector आम तौर पर इस प्रक्रिया को स्वयं शुरू करता है।

#### Python

```sh
mcp run server.py
```

सर्वर stdio के ज़रिए क्लाइंट की प्रतीक्षा करता है। शुरू करने से पहले इसे Ctrl+C से रोकें
Inspector, जो अपनी सर्वर प्रक्रिया शुरू करता है।

#### .NET

प्रोजेक्ट डायरेक्टरी से:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

सर्वर को फ़ॉर्मैट करने और चलाने के लिए निम्नलिखित कमांड चलाएँ:

```sh
cargo fmt
cargo run
```

### -8- Inspector का उपयोग करके चलाएँ

Inspector एक शानदार टूल है, जो आपका सर्वर शुरू कर सकता है और आपको उससे इंटरैक्ट करने देता है, ताकि आप जाँच सकें कि यह काम करता है। आइए, इसे शुरू करें:

> [!NOTE]
> "command" फ़ील्ड में यह अलग दिख सकता है, क्योंकि इसमें आपके खास रनटाइम के साथ सर्वर चलाने की कमांड होती है/

#### TypeScript

आधुनिक डिस्कवरी सक्षम करके Inspector 2.18.0 चलाएँ:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

प्रोटोकॉल युग चुनें **modern** Inspector UI में भी। क्लाइंट को `2026-07-28`पर पिन करना होगा; SDK क्लाइंट का डिफ़ॉल्ट legacy है।

#### Python

उस डायरेक्टरी से जिसमें `server.py`मौजूद है, पिन किया हुआ Inspector शुरू करें:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

यदि आप ऐसे टूल या IDE का उपयोग कर रहे हैं, जो स्क्रिप्ट चलाने के लिए कमांड और आर्ग्युमेंट कॉन्फ़िगर करने देता है, तो 
इसे `python` फ़ील्ड में `Command` और `server.py` को `Arguments`के रूप में सेट करना न भूलें। इससे स्क्रिप्ट सही ढंग से चलेगी।

#### .NET

प्रोजेक्ट डायरेक्टरी से:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

सुनिश्चित करें कि आपका कैलकुलेटर सर्वर चल रहा है, फिर Inspector शुरू करें:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

Inspector के वेब इंटरफ़ेस में:

1. ट्रांसपोर्ट प्रकार के रूप में "Streamable HTTP" चुनें
2. URL को इस पर सेट करें: `http://127.0.0.1:8080/mcp`
3. "Connect" पर क्लिक करें

नीचे दिया गया Inspector 0.10.2 का पुराना स्क्रीनशॉट टूल का परिणाम दिखाता है। यह
मौजूदा Java सेटअप का नहीं, बल्कि पदावनत HTTP+SSE ट्रांसपोर्ट का दृश्य दिखाता है।

![Inspector 0.10.2 में पुराने HTTP+SSE पर divide परिणाम दिख रहा है।](../../../../translated_images/hi/tool.163d33e3ee307e20.webp)

इसके बाद, सर्वर के साथ इंटरैक्ट करें।

अगले दो स्क्रीनशॉट में अलग stdio सर्वर के साथ Inspector 0.8.0 दिखाया गया है।
ये केवल कनेक्शन की स्थिति दिखाते हैं, Java कॉन्फ़िगरेशन या
मौजूदा Inspector लेआउट नहीं।

![Inspector 0.8.0 में डिस्कनेक्ट किया हुआ stdio सर्वर और Connect बटन दिख रहा है।](../../../../translated_images/hi/connect.141db0b2bd05f096.webp)

1. सर्वर से कनेक्ट करें। नीचे दिए गए पुराने स्क्रीनशॉट में हरा
   **Connected** संकेतक दिख रहा है।

   ![Inspector 0.8.0 में कनेक्ट किया हुआ stdio सर्वर और हरा Connected संकेतक दिख रहा है।](../../../../translated_images/hi/connected.73d1e042c24075d3.webp)

1. चुनें **Tools**, टूलों की सूची देखने के लिए, टूल चुनें `add`और पैरामीटर मान भरें।

   नीचे दिया गया पुराना stdio स्क्रीनशॉट एक `add` परिणाम दिखाता है:

   ![Inspector 0.8.0 में 7 और 9 के इनपुट जोड़ने पर 16 का परिणाम दिख रहा है।](../../../../translated_images/hi/ran-tool.a5a6ee878c1369ec.webp)

बधाई हो, आपने अपना पहला सर्वर बना लिया है और उसे चला भी लिया है!

#### Rust

MCP Inspector CLI के साथ Rust सर्वर चलाने के लिए, निम्नलिखित कमांड का उपयोग करें:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### आधिकारिक SDK

MCP कई भाषाओं के लिए आधिकारिक SDK उपलब्ध कराता है:

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Microsoft के सहयोग से रखरखाव किया जाता है
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - Spring AI के सहयोग से रखरखाव किया जाता है
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - आधिकारिक TypeScript कार्यान्वयन
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - आधिकारिक Python कार्यान्वयन
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - आधिकारिक Kotlin कार्यान्वयन
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - Loopwork AI के सहयोग से रखरखाव किया जाता है
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - आधिकारिक Rust कार्यान्वयन

## मुख्य बातें

- भाषा-विशिष्ट SDK की मदद से MCP डेवलपमेंट परिवेश सेट करना आसान है
- MCP सर्वर बनाने में स्पष्ट स्कीमा वाले टूल बनाना और पंजीकृत करना शामिल है
- विश्वसनीय MCP कार्यान्वयन के लिए परीक्षण और डीबगिंग ज़रूरी हैं

## अपनी समझ जाँचें

जब कोई क्लाइंट सर्वर टूल को कॉल करता है, तो क्या होता है? सर्वर टूल
हैंडलर चलाता है और उसका परिणाम क्लाइंट को लौटाता है। सुरक्षित हैंडलर को अपने
इनपुट की पुष्टि करनी चाहिए।

## नमूने

- [Java कैलकुलेटर](../samples/java/calculator/README.md)
- [.NET कैलकुलेटर](../../../../03-GettingStarted/samples/csharp)
- [JavaScript कैलकुलेटर](../samples/javascript/README.md)
- [TypeScript कैलकुलेटर](../samples/typescript/README.md)
- [Python कैलकुलेटर](../../../../03-GettingStarted/samples/python)
- [Rust कैलकुलेटर](../../../../03-GettingStarted/samples/rust)

## असाइनमेंट

अपनी पसंद के टूल वाला एक सरल MCP सर्वर बनाएँ:

1. अपनी पसंदीदा भाषा में टूल लागू करें (.NET, Java, Python, TypeScript या Rust).
2. इनपुट पैरामीटर और लौटाए जाने वाले मान परिभाषित करें।
3. यह सुनिश्चित करने के लिए Inspector टूल चलाएँ कि सर्वर अपेक्षा के अनुसार काम करता है।
4. अलग-अलग इनपुट के साथ कार्यान्वयन का परीक्षण करें।

## समाधान

[समाधान](./solution/README.md)

## अतिरिक्त संसाधन

- [Azure पर Model Context Protocol का उपयोग करके एजेंट बनाएँ](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## आगे क्या

अगला: [MCP क्लाइंट के साथ शुरुआत करें](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->