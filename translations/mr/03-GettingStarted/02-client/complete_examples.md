# स्वतंत्र MCP क्लायंटची उदाहरणे

या धड्यात [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ही स्वतंत्र उदाहरणे यांना पूरक आहेत [क्लायंट ट्युटोरियल](./README.md).
सर्व्हर कसा शोधायचा आणि त्याची साधने कशी वापरायची हे पाहण्यासाठी एक भाषा निवडा.
सर्व उदाहरणांमध्ये सारख्याच क्रिया उपलब्ध नाहीत.

## तुम्ही काय शिकाल

ट्रान्सपोर्ट ओळखा, क्लायंट सुरू करा आणि त्याच्या साधनांचे परिणाम तपासा.

## पूर्वतयारी

पूर्ण करा [पहिला सर्व्हर](../01-first-server/README.md) आणि
[पहिला क्लायंट](./README.md) हे धडे. भाषेचा रनटाइम आणि
तुम्ही निवडलेल्या उदाहरणासाठी दिलेल्या अवलंबनांची स्थापना करा. Java आधीपासून
चालू असलेल्या सर्व्हरशी जोडते; इतर उदाहरणे त्यांचा सर्व्हर मानक इनपुट आणि
आउटपुटद्वारे (stdio).

## उपलब्ध क्लायंट

### 1. Java क्लायंट (`client_example_java.java`)

- **ट्रान्सपोर्ट**: Streamable HTTP
- **लक्ष्य सर्व्हर**: `http://127.0.0.1:8080/mcp`
- **वैशिष्ट्ये**:
  - आधुनिक शोध आणि सर्व्हर क्षमता
  - साधनांची यादी
  - कॅल्क्युलेटर क्रिया (बेरीज, वजाबाकी, गुणाकार, भागाकार, मदत)
  - साधनांचे परिणाम छापते

**चालवण्यासाठी:**

या फाइलमध्ये घोषित केले आहे `SDKClient` आणि अधिकृत आधुनिक Java SDK 2.2.0 वापरले आहे.
Java चा पहिला सर्व्हर सुरू करा, मग या डिरेक्टरीमधून Java 25
आणि Maven 3.9.16 वापरून ही स्वतंत्र प्रत संकलित करा. या PowerShell उदाहरणात तात्पुरती
आउटपुट डिरेक्टरी वापरली आहे, त्यामुळे सोल्यूशनचा स्रोत बदलत नाही:

```powershell
mvn -B -ntp -f solution/java/pom.xml dependency:build-classpath "-Dmdep.outputFile=target/classpath.txt"
$classpath = Get-Content solution/java/target/classpath.txt -Raw
$output = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item $output -ItemType Directory | Out-Null
Copy-Item client_example_java.java "$output/SDKClient.java"
javac -cp $classpath -d $output "$output/SDKClient.java"
java -cp "$output$([System.IO.Path]::PathSeparator)$classpath" com.microsoft.mcp.sample.client.SDKClient
```

काम झाल्यावर ती विशिष्ट तात्पुरती डिरेक्टरी काढून टाका.
आउटपुटमध्ये उपलब्ध साधने आणि कॅल्क्युलेटर
क्रिया तसेच मदत साधनाचे परिणाम समाविष्ट आहेत.

### 2. C# क्लायंट (`client_example_csharp.cs`)

- **ट्रान्सपोर्ट**: Stdio (मानक इनपुट/आउटपुट)
- **लक्ष्य सर्व्हर**: संकलित .NET पहिला सर्व्हर, जो यासह सुरू केला आहे `dotnet`
- **वैशिष्ट्ये**:
  - stdio ट्रान्सपोर्टद्वारे सर्व्हर आपोआप सुरू होतो
  - साधनांची यादी
  - ते `add` साधन (C# SDK ही पद्धत प्रकाशित करते `Add` म्हणून `add`)
  - यामधून मजकूर परिणाम काढणे `CallToolResult`

**चालवण्यासाठी:** .NET SDK 10.0.404 वापरा. या डिरेक्टरीमधून सर्व्हर बिल्ड करा,
त्यानंतर उदाहरणाच्या शेजारी कन्सोल प्रोजेक्ट तयार करा:

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

साधनांची यादी आणि `Add 5 + 3 = Sum 8` आउटपुटमध्ये दिसतात.
नवीन `csharp-example` डिरेक्टरी निवडा, म्हणजे आधीच्या फाइल्सवर लिहून जाणार नाही.

### 3. TypeScript क्लायंट (`client_example_typescript.ts`)

- **ट्रान्सपोर्ट**: Stdio (मानक इनपुट/आउटपुट)
- **लक्ष्य सर्व्हर**: यामधील TypeScript सर्व्हर `01-first-server/solution/typescript`
- **वैशिष्ट्ये**:
  - साधनांची यादी आणि `add` साधन
  - संसाधन टेम्पलेटची यादी आणि वाचन `greeting://World`
  - प्रॉम्प्टची यादी आणि `review-code` प्रॉम्प्ट
  - प्रक्रिया बाहेर पडावी म्हणून कनेक्शन बंद करते

**चालवण्यासाठी:** Node.js 26.14.0 वापरून, क्लायंट सर्व्हर सुरू करतो
`node build/index.js`, त्यामुळे तो first-server TypeScript प्रोजेक्टमधून चालवा.
तपासा की `src/client_example_typescript.ts` कॉपी करण्यापूर्वी अस्तित्वात नाही:

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

आउटपुटमध्ये समाविष्ट आहे `Add 5 + 3 = 8`, अभिवादन संसाधन आणि पुनरावलोकन प्रॉम्प्ट.
प्रत first-server प्रोजेक्टच्या `src` डिरेक्टरीमध्येच राहते.

### 4. Python क्लायंट (`client_example_python.py`)

- **ट्रान्सपोर्ट**: Stdio (मानक इनपुट/आउटपुट)  
- **लक्ष्य सर्व्हर**: यामधील Python सर्व्हर `01-first-server/solution/python`
- **वैशिष्ट्ये**:
  - Async/क्रियांसाठी await पद्धत
  - साधन शोध आणि `add` आणि `subtract` साधने
  - संसाधन टेम्पलेटची यादी आणि वाचन `greeting://World`

**चालवण्यासाठी:** या डिरेक्टरीमधून CPython 3.13.17 आणि व्हर्च्युअल एन्व्हायर्नमेंट वापरा
ज्यात MCP Python SDK स्थापित केलेले आहे. पाहा
[Python पहिल्या-सर्व्हरचे मार्गदर्शक](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

आउटपुटमध्ये साधनांची यादी, बेरीज आणि वजाबाकीचे परिणाम आणि अभिवादन दिसते.
संरचित परिणामांचे नेमके सादरीकरण SDK वर अवलंबून असते.

## अंमलबजावणींमधील मुख्य फरक

| भाषा | ट्रान्सपोर्ट | सर्व्हर सुरू करणे | अंमलबजावणी | SDK |
| --- | --- | --- | --- | --- |
| Java | Streamable HTTP | बाह्य | सिंक्रोनस | Java MCP SDK |
| C# | Stdio | स्वयंचलित | Async/await | .NET MCP SDK |
| TypeScript | Stdio | स्वयंचलित | Async/await | Node MCP SDK |
| Python | Stdio | स्वयंचलित | AsyncIO | Python MCP SDK |

## तुमची समज तपासा

कोणत्या उदाहरणासाठी सर्व्हर वेगळा सुरू करावा लागतो? Java क्लायंट; stdio
क्लायंट त्यांचे सर्व्हर सुरू करतात.

## सारांश

हे क्लायंट HTTP किंवा stdio वापरून शोध आणि साधनांचे कॉल दाखवतात.

## पुढे काय

पुढे सुरू ठेवा [LLM क्लायंटचा धडा](../03-llm-client/README.md).

## समस्यानिवारण

### सामान्य समस्या

1. **कनेक्शन नाकारले**: Java साठी सर्व्हर आणि एंडपॉइंट तपासा.
2. **मॉड्यूल सापडले नाही**: तुमच्या भाषेसाठी आवश्यक MCP SDK स्थापित करा
3. **परवानगी नाकारली**: stdio ट्रान्सपोर्टसाठी फाइल परवानग्या तपासा
4. **साधन सापडले नाही**: सर्व्हर अपेक्षित साधने लागू करतो याची खात्री करा

### डीबग टिपा

1. **तपशीलवार लॉगिंग सक्षम करा** तुमच्या MCP SDK मध्ये
2. **सर्व्हर लॉग तपासा** त्रुटी संदेशांसाठी
3. **साधनांची नावे आणि स्वाक्षऱ्या तपासा** क्लायंट आणि सर्व्हरमध्ये जुळतात का
4. **MCP Inspector वापरून चाचणी करा** सर्व्हरची कार्यक्षमता तपासण्यासाठी आधी

## संबंधित दस्तऐवज

- [मुख्य क्लायंट ट्युटोरियल](./README.md)
- [MCP सर्व्हरची उदाहरणे](../01-first-server/README.md)
- [LLM एकत्रीकरणासह MCP](../03-llm-client/README.md)
- [अधिकृत MCP दस्तऐवज](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->