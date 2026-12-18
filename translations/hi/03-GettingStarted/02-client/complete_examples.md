# स्टैंडअलोन MCP क्लाइंट के उदाहरण

यह पाठ [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ये स्टैंडअलोन उदाहरण इनके पूरक हैं [क्लाइंट ट्यूटोरियल](./README.md).
यह देखने के लिए एक भाषा चुनें कि क्लाइंट सर्वर का पता कैसे लगाता है और उसके टूल कैसे चलाता है।
सभी उदाहरणों में एक जैसे ऑपरेशन उपलब्ध नहीं हैं।

## आप क्या सीखेंगे

ट्रांसपोर्ट पहचानें, क्लाइंट शुरू करें और उसके टूल के नतीजे देखें।

## आवश्यकताएँ

पूरा करें [पहला सर्वर](../01-first-server/README.md) और
[पहला क्लाइंट](./README.md) पाठ। भाषा का रनटाइम और
अपने चुने हुए उदाहरण के लिए सूचीबद्ध निर्भरताएँ इंस्टॉल करें। Java पहले से
चल रहे सर्वर से जुड़ता है; अन्य उदाहरण अपने सर्वर को मानक इनपुट और
आउटपुट (stdio).

## उपलब्ध क्लाइंट

### 1. Java क्लाइंट (`client_example_java.java`)

- **ट्रांसपोर्ट**: Streamable HTTP
- **लक्ष्य सर्वर**: `http://127.0.0.1:8080/mcp`
- **सुविधाएँ**:
  - आधुनिक खोज और सर्वर क्षमताएँ
  - टूल की सूची
  - कैलकुलेटर ऑपरेशन (जोड़ना, घटाना, गुणा करना, भाग देना, सहायता)
  - टूल के नतीजे प्रिंट करता है

**चलाने के लिए:**

फ़ाइल में `SDKClient` घोषित है और आधिकारिक आधुनिक Java SDK 2.2.0 का उपयोग करती है।
पहले Java सर्वर को शुरू करें, फिर इस स्टैंडअलोन प्रति को Java 25
और Maven 3.9.16 की मदद से इसी डायरेक्टरी से कंपाइल करें। यह PowerShell उदाहरण एक अस्थायी
आउटपुट डायरेक्टरी का उपयोग करता है और समाधान के स्रोत को नहीं बदलता:

```powershell
mvn -B -ntp -f solution/java/pom.xml dependency:build-classpath "-Dmdep.outputFile=target/classpath.txt"
$classpath = Get-Content solution/java/target/classpath.txt -Raw
$output = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item $output -ItemType Directory | Out-Null
Copy-Item client_example_java.java "$output/SDKClient.java"
javac -cp $classpath -d $output "$output/SDKClient.java"
java -cp "$output$([System.IO.Path]::PathSeparator)$classpath" com.microsoft.mcp.sample.client.SDKClient
```

काम पूरा होने पर उस खास अस्थायी डायरेक्टरी को हटा दें।
आउटपुट में उपलब्ध टूल और कैलकुलेटर ऑपरेशन तथा
सहायता टूल के नतीजे शामिल हैं।

### 2. C# # क्लाइंट (`client_example_csharp.cs`)

- **ट्रांसपोर्ट**: stdio (मानक इनपुट/आउटपुट)
- **लक्ष्य सर्वर**: कंपाइल किया गया .NET पहला सर्वर, जिसे इस कमांड के साथ शुरू किया गया है `dotnet`
- **सुविधाएँ**:
  - stdio ट्रांसपोर्ट के ज़रिए सर्वर अपने-आप शुरू होता है
  - टूल की सूची
  - यह `add` टूल (C# SDK विधि को प्रकाशित करता है `Add` के रूप में `add`)
  - से टेक्स्ट नतीजे निकालना `CallToolResult`

**चलाने के लिए:** .NET SDK 10.0.404 का उपयोग करें। इस डायरेक्टरी से सर्वर बनाएँ,
फिर उदाहरण के पास एक कंसोल प्रोजेक्ट बनाएँ:

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

टूल की सूची और `Add 5 + 3 = Sum 8` आउटपुट में दिखाई देते हैं।
नई `csharp-example` डायरेक्टरी चुनें, ताकि मौजूदा फ़ाइलें अधिलेखित न हों।

### 3. TypeScript क्लाइंट (`client_example_typescript.ts`)

- **ट्रांसपोर्ट**: stdio (मानक इनपुट/आउटपुट)
- **लक्ष्य सर्वर**: यहाँ दिया गया TypeScript सर्वर `01-first-server/solution/typescript`
- **सुविधाएँ**:
  - टूल की सूची और `add` टूल
  - संसाधन टेम्पलेट की सूची और उसे पढ़ना `greeting://World`
  - प्रॉम्प्ट की सूची और `review-code` प्रॉम्प्ट
  - कनेक्शन बंद करता है, ताकि प्रक्रिया समाप्त हो जाए

**चलाने के लिए:** Node.js 26.14.0 के साथ, क्लाइंट सर्वर को इस कमांड से शुरू करता है
`node build/index.js`इसलिए इसे first-server TypeScript प्रोजेक्ट से चलाएँ।
जाँच लें कि `src/client_example_typescript.ts` कॉपी करने से पहले मौजूद न हो:

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

आउटपुट में शामिल हैं `Add 5 + 3 = 8`, एक अभिवादन संसाधन और समीक्षा प्रॉम्प्ट।
कॉपी first-server प्रोजेक्ट की `src` डायरेक्टरी में रहती है।

### 4. Python क्लाइंट (`client_example_python.py`)

- **ट्रांसपोर्ट**: stdio (मानक इनपुट/आउटपुट)  
- **लक्ष्य सर्वर**: यहाँ दिया गया Python सर्वर `01-first-server/solution/python`
- **सुविधाएँ**:
  - Async/ऑपरेशन के लिए await पैटर्न
  - टूल की खोज और `add` और `subtract` टूल
  - संसाधन टेम्पलेट की सूची और उसे पढ़ना `greeting://World`

**चलाने के लिए:** इसी डायरेक्टरी से CPython 3.13.17 और एक वर्चुअल एनवायरनमेंट का उपयोग करें
जिसमें MCP Python SDK इंस्टॉल हो। देखें
[Python पहले-सर्वर गाइड](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

आउटपुट में टूल, जोड़ने और घटाने के नतीजे, और अभिवादन शामिल हैं।
स्ट्रक्चर्ड नतीजों का सटीक रूप SDK पर निर्भर करता है।

## कार्यान्वयनों के बीच मुख्य अंतर

| भाषा | ट्रांसपोर्ट | सर्वर का स्टार्टअप | निष्पादन | SDK |
| --- | --- | --- | --- | --- |
| Java | Streamable HTTP | बाहरी | सिंक्रोनस | Java MCP SDK |
| C## | stdio | स्वचालित | Async/await | .NET MCP SDK |
| TypeScript | stdio | स्वचालित | Async/await | Node MCP SDK |
| Python | stdio | स्वचालित | AsyncIO | Python MCP SDK |

## अपनी समझ जाँचें

किस उदाहरण के लिए सर्वर अलग से शुरू करना ज़रूरी है? Java क्लाइंट के लिए; stdio
क्लाइंट अपने सर्वर शुरू करते हैं।

## सारांश

ये क्लाइंट HTTP या stdio का उपयोग करके खोज और टूल कॉल करने का तरीका दिखाते हैं।

## आगे क्या

आगे बढ़ें [LLM क्लाइंट पाठ](../03-llm-client/README.md).

## समस्या निवारण

### आम समस्याएँ

1. **कनेक्शन अस्वीकार किया गया**: Java के लिए, सर्वर और एंडपॉइंट की जाँच करें।
2. **मॉड्यूल नहीं मिला**: अपनी भाषा के लिए आवश्यक MCP SDK इंस्टॉल करें
3. **अनुमति अस्वीकृत**: stdio ट्रांसपोर्ट के लिए फ़ाइल अनुमतियाँ जाँचें
4. **टूल नहीं मिला**: सत्यापित करें कि सर्वर अपेक्षित टूल लागू करता है

### डीबग करने के सुझाव

1. **विस्तृत लॉगिंग सक्षम करें** अपने MCP SDK में
2. **सर्वर लॉग जाँचें** त्रुटि संदेशों के लिए
3. **सत्यापित करें कि टूल के नाम और सिग्नेचर** क्लाइंट और सर्वर में मेल खाते हैं
4. **पहले MCP Inspector से जाँचें** ताकि सर्वर की कार्यक्षमता सत्यापित हो सके

## संबंधित दस्तावेज़

- [मुख्य क्लाइंट ट्यूटोरियल](./README.md)
- [MCP सर्वर के उदाहरण](../01-first-server/README.md)
- [LLM के साथ MCP एकीकरण](../03-llm-client/README.md)
- [आधिकारिक MCP दस्तावेज़](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->