# MCP सह सुरुवात

हा धडा यावर आधारित आहे [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** नवशिक्यांसाठी. **अंदाजे वेळ:** सेटअपचा वेळ वगळून ४५–९० मिनिटे.
**पूर्वतयारी:** [मूलभूत संकल्पना](../../01-CoreConcepts/README.md) आणि निवडलेल्या भाषेतील मूलभूत
प्रोग्रामिंग.

**प्रवास:** [मागील: मूलभूत संकल्पना](../../01-CoreConcepts/README.md) |
[पुढील: क्लायंट तयार करा](../02-client/README.md).

Model Context Protocol मधील तुमच्या पहिल्या पावलांचे स्वागत (MCP)! तुम्ही MCP साठी नवीन असाल किंवा तुमची समज अधिक सखोल करू इच्छित असाल, तरी हे मार्गदर्शन तुम्हाला आवश्यक सेटअप आणि विकास प्रक्रियेतून घेऊन जाईल. MCP मुळे AI मॉडेल्स आणि ॲप्लिकेशन्स यांच्यात अखंड एकत्रीकरण कसे शक्य होते, हे तुम्हाला कळेल; तसेच MCP-आधारित उपाय तयार करण्यासाठी आणि तपासण्यासाठी तुमचे वातावरण पटकन कसे सज्ज करायचे, हेही शिकाल.

> थोडक्यात; तुम्ही AI ॲप्स तयार करत असाल, तर तुमच्या LLM मध्ये साधने आणि इतर संसाधने जोडता येतात हे तुम्हाला माहीत असेल (मोठे भाषा मॉडेल)यामुळे LLM अधिक माहितीपूर्ण होतो. मात्र ही साधने आणि संसाधने तुम्ही सर्व्हरवर ठेवली, तर ॲप आणि सर्व्हरची क्षमता कोणत्याही क्लायंटला वापरता येते/LLM शिवाय.

## आढावा

या धड्यात तुम्ही एक मूलभूत MCP सर्व्हर तयार करणे आणि त्याची चाचणी करणे शिकाल.
पुढील धड्यात त्याला जोडणाऱ्या क्लायंटची ओळख करून दिली आहे.

Model Context Protocol (MCP) हा एक खुला प्रोटोकॉल आहे, जो ॲप्लिकेशन्स LLMs ना संदर्भ कसा पुरवतात हे प्रमाणित करतो. MCP ला AI ॲप्लिकेशन्ससाठीच्या USB-C पोर्टसारखे समजा—AI मॉडेल्सना विविध डेटा स्रोत आणि साधनांशी जोडण्याचा तो प्रमाणित मार्ग उपलब्ध करून देतो.

## शिकण्याची उद्दिष्टे

हा धडा पूर्ण केल्यावर, तुम्ही हे करू शकाल:

- C मध्ये MCP साठी विकास वातावरण सेट अप करा#, Java, Python, TypeScript आणि Rust
- भाषेनुसार साधने आणि संसाधने असलेला स्थानिक MCP सर्व्हर तयार करा
- सर्व्हरची चाचणी करा आणि सेटअपमधील सामान्य समस्यांचे निवारण करा

## तुमचे MCP वातावरण सेट अप करणे

MCP सोबत काम सुरू करण्यापूर्वी, तुमचे विकास वातावरण तयार करणे आणि मूलभूत कार्यप्रवाह समजून घेणे महत्त्वाचे आहे. MCP सह सुरळीत सुरुवात व्हावी यासाठी या विभागात प्रारंभिक सेटअपची पावले सांगितली आहेत.

### पूर्वतयारी

MCP विकास सुरू करण्यापूर्वी, तुमच्याकडे पुढील गोष्टी असल्याची खात्री करा:

- **विकास वातावरण**: तुमच्या निवडलेल्या भाषेसाठी (C#, Java, Python, TypeScript किंवा Rust)
- **IDE/एडिटर**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm किंवा कोणताही आधुनिक कोड एडिटर
- **पॅकेज व्यवस्थापक**: NuGet, Maven/Gradle, pip, npm/yarn किंवा Cargo
- **API की**: स्थानिक सर्व्हरसाठी आवश्यक नाहीत. AI ला कॉल करणाऱ्या उदाहरणांना
  सेवेसाठी की लागू शकते; ती कधीही स्रोत नियंत्रणात कमिट करू नका.

## MCP सर्व्हरची मूलभूत रचना

MCP सर्व्हरमध्ये सामान्यतः पुढील घटक असतात:

- **सर्व्हर कॉन्फिगरेशन**: पोर्ट, प्रमाणीकरण आणि इतर सेटिंग्ज सेट अप करा
- **संसाधने**: LLMs साठी उपलब्ध करून दिलेला डेटा आणि संदर्भ
- **साधने**: मॉडेल्स वापरू शकतील अशी कार्यक्षमता
- **प्रॉम्प्ट्स**: मजकूर तयार करण्यासाठी किंवा त्याची रचना करण्यासाठीचे साचे

या सरावात, तुम्ही सर्व्हर तयार कराल, एक साधन नोंदणी कराल आणि तो सुरू करून
विनंत्या हाताळाल. TypeScript उदाहरणात अभिवादन संसाधनाचीही नोंदणी केली आहे
आणि कोड पुनरावलोकनासाठी प्रॉम्प्टही आहे.

### एक विनंती आणि प्रतिसाद कसा दिसतो

SDK तुमच्यासाठी JSON-RPC एन्व्हलप तयार करतो; तरी लॉग किंवा Inspector ट्रेसेस वाचताना तो ओळखता येणे उपयोगी ठरते. येथे एक
विनंती आहे `tools/call` तुम्ही तयार करणार असलेल्या
`add` साधनाची; त्यानंतर त्याचा परिणाम दिला आहे. हा आकार
अभ्यासक्रमातील [सामायिक वायर ट्रान्सक्रिप्टशी जुळतो](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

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

| फील्ड | त्याचा अर्थ |
| --- | --- |
| `jsonrpc`, `id` | JSON-RPC 2.0 फ्रेमिंग. प्रतिसादात विनंतीचा `id` पुन्हा येतो, त्यामुळे क्लायंट त्यांची जुळवणी करू शकतो. पुन्हा प्रयत्न करताना नवीन `id`. |
| `method`, `params.name`, `params.arguments` | काय करायचे: पुढील वितर्कांसह `add` साधनाला कॉल करा. |
| `_meta` › `protocolVersion` | प्रत्येक विनंतीसाठी आवश्यक. आवृत्ती समर्थित नसल्यास सर्व्हर `-32022` उत्तर देतो. |
| `_meta` › `clientCapabilities` | प्रत्येक विनंतीसाठी आवश्यक, रिकामी असली तरी. आधीच्या विनंत्यांवरून सर्व्हरने क्षमता गृहीत धरू नयेत. |
| `_meta` › `clientInfo` | पर्यायी. क्लायंटने हे पाठवावे. ही माहिती स्वतः दिलेली आणि अप्रमाणित असते, त्यामुळे सुरक्षा निर्णयांसाठी सर्व्हरने तिचा वापर करू नये. ओळखपत्रे HTTP सारख्या ट्रान्सपोर्टमध्ये पाठवली जातात `Authorization` हेडरमध्ये; येथे कधीही नाही. |
| `result.resultType` | 2026-07-28 च्या परिणामांमध्ये आवश्यक. `complete` याचा अर्थ हे अंतिम उत्तर आहे. |
| `result.content` | साधनाचे आउटपुट. साधन कॉल अयशस्वी झाला तरी तो परिणाम असतो; त्यात `isError: true`. |
| `result._meta` › `serverInfo` | पर्यायी. सर्व्हरने हे पाठवावे; ते स्वतः दिलेले असते, अगदी `clientInfo`. |

यापूर्वी `initialize` या विनंतीआधी हँडशेक किंवा सेशन ID नसतो: प्रत्येक
विनंतीमध्ये स्वतःची आवृत्ती आणि क्षमता असतात. HTTP वर तीच मूल्ये
यामध्येही प्रतिबिंबित होतात `Mcp-Method`, `Mcp-Name`आणि `MCP-Protocol-Version`
हेडर्स, ज्यांची ओळख तुम्हाला [HTTP स्ट्रीमिंगमध्ये](../06-http-streaming/README.md).
प्रति-विनंती फील्ड्सची संपूर्ण यादी पाहण्यासाठी, येथे पहा
[सामान्य फील्ड्स: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## चाचणी आणि डीबगिंग

तुमच्या MCP सर्व्हरची चाचणी सुरू करण्यापूर्वी, डीबगिंगसाठी उपलब्ध साधने आणि उत्तम पद्धती समजून घेणे महत्त्वाचे आहे. प्रभावी चाचणीमुळे सर्व्हर अपेक्षेप्रमाणे वागतो याची खात्री होते आणि समस्या पटकन शोधून सोडवता येतात. MCP अंमलबजावणीची पडताळणी करण्यासाठी शिफारस केलेले मार्ग पुढील विभागात दिले आहेत.

MCP सर्व्हरची चाचणी आणि डीबगिंग करण्यासाठी साधने उपलब्ध करून देतो:

- **Inspector साधन**, या ग्राफिकल इंटरफेसद्वारे तुम्ही सर्व्हरशी जोडून त्यातील साधने, प्रॉम्प्ट्स आणि संसाधनांची चाचणी करू शकता.
- **curl**, curl किंवा HTTP कमांड तयार करून चालवू शकणाऱ्या इतर क्लायंटसारख्या कमांड-लाइन साधनाद्वारेही तुम्ही सर्व्हरशी जोडू शकता.

### MCP Inspector वापरणे

हा [MCP Inspector](https://github.com/modelcontextprotocol/inspector) दृश्य चाचणी साधन आहे, जे तुम्हाला पुढील गोष्टी करू देते:

1. **सर्व्हरच्या क्षमता शोधा**: उपलब्ध संसाधने, साधने आणि प्रॉम्प्ट्स आपोआप शोधा
2. **साधनाची अंमलबजावणी तपासा**: वेगवेगळे पॅरामीटर्स वापरून पाहा आणि प्रतिसाद तत्काळ पाहा
3. **सर्व्हरचा मेटाडेटा पाहा**: सर्व्हरची माहिती, स्कीमा आणि कॉन्फिगरेशन्स तपासा

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

तयार केलेल्या [TypeScript सोल्यूशनमधून](./solution/typescript/README.md).
Inspector मध्ये आधुनिक प्रोटोकॉल युग निवडा, त्यानंतर सर्व्हरशी कनेक्ट करून
त्यातील साधनांची यादी पाहा. तुमच्या npm रजिस्ट्रीमध्ये आवृत्ती 2.18.0 उपलब्ध नसल्यास,
यासाठी [Inspector धडा](../13-mcp-inspector/README.md#installation) पहा; त्यात
अधिकृत-रिलीजचा पर्याय दिला आहे.

Inspector 0.8.0 च्या या जुन्या स्क्रीनशॉटमध्ये stdio सर्व्हरशी जोडलेले कनेक्शन दाखवले आहे:
हिरवा **जोडलेले** निर्देशक दिसतो. त्याची मांडणी आणि टॅब हे
Inspector 2.18.0 साठी संदर्भ नाहीत.

![Inspector 0.8.0 मध्ये जोडलेला stdio सर्व्हर आणि हिरवा Connected निर्देशक दिसत आहे.](../../../../translated_images/mr/connected.73d1e042c24075d3.webp)

## सेटअपमधील सामान्य समस्या आणि उपाय

| समस्या | संभाव्य उपाय |
|-------|-------------------|
| कनेक्शन नाकारले | सर्व्हर सुरू आहे का आणि पोर्ट योग्य आहे का ते तपासा |
| साधन चालवताना त्रुटी | पॅरामीटर प्रमाणीकरण आणि त्रुटी हाताळणी तपासा |
| प्रमाणीकरण अयशस्वी | API की आणि परवानग्या पडताळा |
| स्कीमा प्रमाणीकरण त्रुटी | पॅरामीटर्स परिभाषित स्कीमाशी जुळतात याची खात्री करा |
| सर्व्हर सुरू होत नाही | पोर्टचा संघर्ष किंवा गहाळ अवलंबित्वे आहेत का ते तपासा |
| CORS त्रुटी | क्रॉस-ओरिजिन विनंत्यांसाठी योग्य CORS हेडर्स कॉन्फिगर करा |
| प्रमाणीकरणाच्या समस्या | टोकनची वैधता आणि परवानग्या पडताळा |

## स्थानिक विकास

स्थानिक विकासासाठी, क्लायंट सबप्रोसेस म्हणून सर्व्हर सुरू करू शकतो आणि
मानक इनपुट आणि आउटपुटद्वारे संदेशांची देवाणघेवाण करू शकतो (stdio).
[TypeScript सोल्यूशनमध्ये](./solution/typescript/README.md) ते कसे तयार करायचे हे स्पष्ट केले आहे
आणि ते कसे चालवायचे. ते stdin वर MCP संदेशांची वाट पाहते आणि HTTP पोर्ट उघडत नाही;
ब्राउझर URL वापरून त्याला जोडण्याचा प्रयत्न करू नका.

## तुमचा पहिला MCP सर्व्हर तयार करणे

आपण [मूलभूत संकल्पना](../../01-CoreConcepts/README.md) मागील धड्यात पाहिल्या; आता त्या ज्ञानाचा उपयोग करण्याची वेळ आली आहे.

### सर्व्हर काय करू शकतो

कोड लिहायला सुरुवात करण्यापूर्वी, सर्व्हर काय करू शकतो याची उजळणी करूया:

उदाहरणार्थ, MCP सर्व्हर पुढील गोष्टी करू शकतो:

- स्थानिक फाइल्स आणि डेटाबेसेसमध्ये प्रवेश मिळवणे
- दूरस्थ API शी जोडणे
- गणना करणे
- इतर साधने आणि सेवांशी एकत्रीकरण करणे
- परस्परसंवादासाठी वापरकर्ता इंटरफेस उपलब्ध करून देणे

छान! आता आपण काय करू शकतो हे माहीत झाल्यावर, कोड लिहायला सुरुवात करूया.

## सराव: सर्व्हर तयार करणे

एक भाषा निवडा आणि प्रत्येक पायरीतील तिचा विभाग अनुसरा. सर्व्हर तयार करण्यासाठी:

- MCP SDK इन्स्टॉल करा.
- प्रोजेक्ट तयार करा आणि त्याची रचना सेट अप करा.
- सर्व्हरचा कोड लिहा.
- सर्व्हरची चाचणी करा.

### -१- प्रोजेक्ट तयार करा

#### TypeScript

चेक-इन केलेले [TypeScript सोल्यूशन](solution/typescript/README.md)वापरा किंवा नवीन ES मॉड्यूल प्रोजेक्ट तयार करा:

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

Java साठी Spring Boot प्रोजेक्ट तयार करा:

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

zip फाइल काढा:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

पुढील संपूर्ण कॉन्फिगरेशन तुमच्या *pom.xml* फाइलमध्ये जोडा:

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

चेक-इन केलेल्या नमुन्यात Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK
2.2.0 आणि Java 25 वापरले आहेत. स्नॅपशॉट किंवा माइलस्टोन रिपॉझिटरींची गरज नाही.

येथे सर्व्ह केलेला स्वतंत्र आधुनिक प्रोटोकॉल निवडा `/mcp`,
*src/main/resources/application.properties*. ट्रान्सपोर्टच्या
डीफॉल्टवर अवलंबून राहू नका किंवा जुन्या सेशन-आधारित Streamable HTTP मोडचा पर्याय वापरू नका:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

स्थानिक HTTP सर्व्हरसाठी, चेक-इन केलेली फाइल कॉपी करा
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
आणि तुमच्या प्रोजेक्टमधील त्याच पॅकेज पाथमध्ये ठेवा. ती लूपबॅक प्रवेशासाठी Host आणि Origin हेडर्सची पडताळणी करते.
हा सर्व्हर स्थानिक उदाहरण आहे; सुरक्षित दूरस्थ
डिप्लॉयमेंटसाठी नाही.

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -२- अवलंबित्वे जोडा

आता तुमचा प्रोजेक्ट तयार झाला आहे; पुढे अवलंबित्वे जोडूया:

#### TypeScript

Node.js 26.14.0 LTS वापरा. विभाजित SDK इन्स्टॉल करा; जुने एकसंध पॅकेज वापरू नका:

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

macOS किंवा Linux वर, वातावरण सक्रिय करण्यासाठी `source venv/bin/activate`
त्याऐवजी वापरा.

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

### -३- प्रोजेक्ट फाइल्स तयार करा

#### TypeScript

या [सोल्यूशन पॅकेजमध्ये](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) पुन्हा तयार करता येणारी lockfile आणि बिल्ड स्क्रिप्ट्स समाविष्ट आहेत. त्यातील `tsconfig.json`वापरा, `src/index.ts`आणि यांच्या साहाय्याने बिल्ड करा `npm run build`.

#### Python

तुमच्या एडिटरमध्ये *server.py* नावाची फाइल तयार करा.

#### .NET

आवश्यक NuGet पॅकेजेस इन्स्टॉल करा (या धड्यात .NET 10 SDK वापरले आहे):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

Java Spring Boot प्रोजेक्टसाठी, प्रोजेक्टची रचना आपोआप तयार होते.

#### Rust

Rust मध्ये, *src/main.rs* तुम्ही `cargo init`चालवल्यावर फाइल डीफॉल्टने तयार होते. फाइल उघडा आणि डीफॉल्ट कोड हटवा.

### -४- सर्व्हरचा कोड तयार करा

#### TypeScript

आधुनिक सर्व्हर आणि सर्व्ह करण्यासाठीची एंट्री इम्पोर्ट करा. नोंदणी एका फॅक्टरीमध्ये ठेवा; सर्व्हिंग एंट्रीमुळे डिस्कव्हरी, प्रति-विनंती मेटाडेटा आणि वायर परिणाम फील्ड्स जोडले जातात.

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

Java साठी, सर्व्हरचे मुख्य घटक तयार करा. प्रथम, मुख्य ॲप्लिकेशन क्लासमध्ये बदल करा:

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

कॅल्क्युलेटर सेवा तयार करा *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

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
<summary>Java मधील ऐच्छिक डायग्नोस्टिक घटक</summary>

या भरांमुळे उत्पादन वातावरणासाठी सर्व्हर सुरक्षित होत नाही
; दूरस्थ डिप्लॉयमेंटसाठी अतिरिक्त नियंत्रणांची आवश्यकता असते.

स्टार्टअप कॉन्फिगरेशन तयार करा *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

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

हेल्थ कंट्रोलर तयार करा *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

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

अपवाद हँडलर तयार करा *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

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

सानुकूल बॅनर तयार करा *src/main/resources/banner.txt*:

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

खालील कोडच्या सुरुवातीला जोडा *src/main.rs* फाइलमध्ये. हे तुमच्या MCP सर्व्हरसाठी आवश्यक लायब्ररी आणि मॉड्यूल्स आयात करते.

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

कॅल्क्युलेटर सर्व्हर हा दोन संख्या जोडणारा साधा सर्व्हर असेल. कॅल्क्युलेटर विनंती दर्शवण्यासाठी एक struct तयार करूया.

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

पुढे, कॅल्क्युलेटर सर्व्हर दर्शवण्यासाठी एक struct तयार करा. या struct मध्ये टूल राउटर असेल, जो टूल्सची नोंदणी करण्यासाठी वापरला जातो.

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

आता, आपण `Calculator` struct लागू करून सर्व्हरचे नवीन उदाहरण तयार करू शकतो आणि सर्व्हरची माहिती देण्यासाठी सर्व्हर हँडलर लागू करू शकतो.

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

शेवटी, सर्व्हर सुरू करण्यासाठी आपल्याला main फंक्शन लागू करावे लागेल. हे फंक्शन `Calculator` struct चे उदाहरण तयार करेल आणि ते मानक इनपुट/आउटपुटद्वारे सर्व्ह करेल.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

सर्व्हर आता स्वतःविषयी मूलभूत माहिती देण्यासाठी तयार आहे. पुढे, बेरीज करण्यासाठी आपण एक टूल जोडू.

### -५- टूल आणि रिसोर्स जोडणे

खालील कोड जोडून एक टूल आणि रिसोर्स जोडा:

#### TypeScript

फॅक्टरीमध्ये, पूर्ण स्कीमा आणि रिसोर्स टेम्पलेटसह टूलची नोंदणी करा:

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

टूलच्या परिणामांमध्ये `content`असतात; रिसोर्सच्या परिणामांमध्ये `contents`असतात. SDK जोडते `resultType: "complete"` वायर सीमारेषेवर.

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

वरील कोडमध्ये आपण:

- एक टूल परिभाषित केले `add` जे पॅरामीटर्स घेते `a` आणि `b`दोन्ही पूर्णांक आहेत.
- नावाचा रिसोर्स तयार केला `greeting` जो पॅरामीटर घेतो `name`.

#### .NET

हे तुमच्या Program.cs फाइलमध्ये जोडा:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

मागील टप्प्यात टूल्स आधीच तयार केली आहेत.

#### Rust

मध्ये एक नवीन टूल जोडा `impl Calculator` ब्लॉक:

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -६- अंतिम कोड

सर्व्हर सुरू करण्यासाठी आवश्यक असलेला शेवटचा कोड जोडूया:

#### TypeScript

जुने कनेक्शन हाताने जोडण्याऐवजी फॅक्टरी सर्व्ह करा. पूर्ण `src/index.ts`:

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

खालील मजकूर असलेली Program.cs फाइल तयार करा:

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

तुमचा संपूर्ण मुख्य ॲप्लिकेशन क्लास असा दिसला पाहिजे:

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

Rust सर्व्हरसाठीचा अंतिम कोड असा दिसला पाहिजे:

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

### -७- सर्व्हरची चाचणी करा

खालील कमांडने सर्व्हर सुरू करा:

#### TypeScript

क्लायंट कनेक्ट करण्यापूर्वी बिल्ड करा:

```sh
npm run build
```

`npm start` stdin वर JSON-RPC ची वाट पाहते. क्लायंट किंवा Inspector सहसा ही प्रक्रिया स्वतः सुरू करतो.

#### Python

```sh
mcp run server.py
```

सर्व्हर stdio द्वारे क्लायंटची वाट पाहतो. सुरू करण्यापूर्वी Ctrl+C दाबून तो थांबवा
Inspector, जो स्वतःची सर्व्हर प्रक्रिया सुरू करतो.

#### .NET

प्रोजेक्ट डिरेक्टरीमधून:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

सर्व्हरचे स्वरूपन करण्यासाठी आणि तो चालवण्यासाठी खालील कमांड्स चालवा:

```sh
cargo fmt
cargo run
```

### -८- Inspector वापरून चालवा

Inspector हे एक उत्तम साधन आहे. ते तुमचा सर्व्हर सुरू करू शकते आणि त्याच्याशी संवाद साधण्याची सुविधा देते, त्यामुळे तो कार्य करतो की नाही याची चाचणी तुम्ही करू शकता. चला, ते सुरू करूया:

> [!NOTE]
> "command" फील्डमध्ये वेगळे दिसू शकते, कारण त्यात तुमच्या विशिष्ट रनटाइमसह सर्व्हर चालवण्याची कमांड असते/

#### TypeScript

आधुनिक डिस्कव्हरी सक्षम करून Inspector 2.18.0 चालवा:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

प्रोटोकॉल युग निवडा **आधुनिक** Inspector UI मध्येही. क्लायंटने निश्चित करणे आवश्यक आहे `2026-07-28`; SDK क्लायंटचे डीफॉल्ट जुने आहे.

#### Python

असलेल्या डिरेक्टरीमधून `server.py`, निश्चित केलेला Inspector सुरू करा:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

स्क्रिप्ट चालवण्यासाठी कमांड्स आणि आर्ग्युमेंट्स कॉन्फिगर करण्याची सुविधा असलेले टूल किंवा IDE तुम्ही वापरत असल्यास, 
हे सेट केल्याची खात्री करा `python` मधील `Command` फील्ड आणि `server.py` म्हणून `Arguments`. यामुळे स्क्रिप्ट योग्यरीत्या चालते.

#### .NET

प्रोजेक्ट डिरेक्टरीमधून:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

तुमचा कॅल्क्युलेटर सर्व्हर चालू असल्याची खात्री करा, मग Inspector सुरू करा:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

Inspector वेब इंटरफेसमध्ये:

1. ट्रान्सपोर्ट प्रकार म्हणून "Streamable HTTP" निवडा
2. URL असे सेट करा: `http://127.0.0.1:8080/mcp`
3. "Connect" वर क्लिक करा

खालील जुन्या Inspector 0.10.2 स्क्रीनशॉटमध्ये टूलचा परिणाम दाखवला आहे. तो
सध्याच्या Java सेटअपऐवजी कालबाह्य HTTP+SSE ट्रान्सपोर्ट दाखवतो.

![जुन्या HTTP+SSE द्वारे भागाकाराचा परिणाम दाखवणारा Inspector 0.10.2.](../../../../translated_images/mr/tool.163d33e3ee307e20.webp)

पुढे, सर्व्हरशी संवाद साधा.

पुढील दोन स्क्रीनशॉट वेगळ्या stdio सर्व्हरसह Inspector 0.8.0 दाखवतात.
ते केवळ कनेक्शनची स्थिती दाखवतात, Java कॉन्फिगरेशन किंवा
सध्याची Inspector मांडणी नाही.

![डिस्कनेक्ट केलेला stdio सर्व्हर आणि Connect बटण दाखवणारा Inspector 0.8.0.](../../../../translated_images/mr/connect.141db0b2bd05f096.webp)

1. सर्व्हरशी कनेक्ट करा. खालील जुन्या स्क्रीनशॉटमध्ये हिरवा
   **कनेक्ट केलेले** निर्देशक दाखवला आहे.

   ![कनेक्ट केलेला stdio सर्व्हर आणि हिरवा Connected निर्देशक दाखवणारा Inspector 0.8.0.](../../../../translated_images/mr/connected.73d1e042c24075d3.webp)

1. निवडा **टूल्स**, टूल्सची यादी पाहण्यासाठी, निवडा `add`, आणि पॅरामीटरची मूल्ये भरा.

   खालील जुन्या stdio स्क्रीनशॉटमध्ये एक `add` परिणाम दाखवला आहे:

   ![बेरीजसाठी ७ आणि ९ ही इनपुट मूल्ये आणि १६ हा परिणाम दाखवणारा Inspector 0.8.0.](../../../../translated_images/mr/ran-tool.a5a6ee878c1369ec.webp)

अभिनंदन, तुम्ही तुमचा पहिला सर्व्हर तयार करून चालवला आहे!

#### Rust

MCP Inspector CLI वापरून Rust सर्व्हर चालवण्यासाठी, खालील कमांड वापरा:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### अधिकृत SDKs

MCP अनेक भाषांसाठी अधिकृत SDKs उपलब्ध करून देते:

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Microsoft सोबतच्या सहकार्याने देखभाल केली जाते
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - Spring AI सोबतच्या सहकार्याने देखभाल केली जाते
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - अधिकृत TypeScript अंमलबजावणी
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - अधिकृत Python अंमलबजावणी
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - अधिकृत Kotlin अंमलबजावणी
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - Loopwork AI सोबतच्या सहकार्याने देखभाल केली जाते
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - अधिकृत Rust अंमलबजावणी

## मुख्य मुद्दे

- भाषेनुसार उपलब्ध SDKs मुळे MCP विकास वातावरण सेट करणे सोपे आहे
- MCP सर्व्हर तयार करण्यासाठी स्पष्ट स्कीमांसह टूल्स तयार करून त्यांची नोंदणी करावी लागते
- विश्वसनीय MCP अंमलबजावणीसाठी चाचणी आणि डीबगिंग आवश्यक आहेत

## तुमचे आकलन तपासा

क्लायंटने सर्व्हर टूल कॉल केल्यावर काय होते? सर्व्हर टूल
हँडलर चालवतो आणि त्याचा परिणाम क्लायंटला परत करतो. सुरक्षित हँडलरने त्याच्या
इनपुटचे प्रमाणीकरण केले पाहिजे.

## नमुने

- [Java कॅल्क्युलेटर](../samples/java/calculator/README.md)
- [.NET कॅल्क्युलेटर](../../../../03-GettingStarted/samples/csharp)
- [JavaScript कॅल्क्युलेटर](../samples/javascript/README.md)
- [TypeScript कॅल्क्युलेटर](../samples/typescript/README.md)
- [Python कॅल्क्युलेटर](../../../../03-GettingStarted/samples/python)
- [Rust कॅल्क्युलेटर](../../../../03-GettingStarted/samples/rust)

## असाइनमेंट

तुमच्या पसंतीचे टूल असलेला एक साधा MCP सर्व्हर तयार करा:

1. तुमच्या पसंतीच्या भाषेत टूल लागू करा (.NET, Java, Python, TypeScript किंवा Rust).
2. इनपुट पॅरामीटर्स आणि परताव्याची मूल्ये परिभाषित करा.
3. सर्व्हर अपेक्षेप्रमाणे कार्य करतो याची खात्री करण्यासाठी Inspector टूल चालवा.
4. वेगवेगळ्या इनपुटसह अंमलबजावणीची चाचणी करा.

## उपाय

[उपाय](./solution/README.md)

## अतिरिक्त संसाधने

- [Azure वर Model Context Protocol वापरून एजंट तयार करा](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## पुढे काय

पुढे: [MCP क्लायंटसह सुरुवात](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->