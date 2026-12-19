# स्वतन्त्र MCP क्लाइन्टका उदाहरणहरू

यस पाठको लक्ष्य [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

यी स्वतन्त्र उदाहरणहरूले [क्लाइन्ट ट्युटोरियललाई पूरक बनाउँछन्](./README.md).
क्लाइन्टले सर्भर कसरी पत्ता लगाउँछ र त्यसका उपकरणहरू कसरी चलाउँछ भन्ने हेर्न एउटा भाषा छान्नुहोस्।
सबै उदाहरणहरूमा समान कार्यहरू उपलब्ध छैनन्।

## तपाईंले के सिक्नुहुनेछ

ट्रान्सपोर्ट पहिचान गर्नुहोस्, क्लाइन्ट सुरु गर्नुहोस्, र यसका उपकरणका नतिजाहरू निरीक्षण गर्नुहोस्।

## पूर्वापेक्षाहरू

पूरा गर्नुहोस् [पहिलो सर्भर](../01-first-server/README.md) र
[पहिलो क्लाइन्ट](./README.md) पाठहरू। भाषा रनटाइम र
तपाईंले छानेको उदाहरणका लागि सूचीबद्ध निर्भरताहरू स्थापना गर्नुहोस्। Java पहिले नै
चलिरहेको सर्भरमा जडान हुन्छ; अन्य उदाहरणहरूले मानक इनपुट र
आउटपुटमार्फत (stdio).

## उपलब्ध क्लाइन्टहरू

### १. Java क्लाइन्ट (`client_example_java.java`)

- **ट्रान्सपोर्ट**: Streamable HTTP
- **लक्ष्य सर्भर**: `http://127.0.0.1:8080/mcp`
- **सुविधाहरू**:
  - आधुनिक खोज र सर्भर क्षमताहरू
  - उपकरण सूचीकरण
  - क्याल्कुलेटरका कार्यहरू (जोड, घटाउ, गुणन, भाग, मद्दत)
  - उपकरणका नतिजाहरू प्रिन्ट गर्छ

**चलाउन:**

फाइलले `SDKClient` घोषणा गर्छ र आधिकारिक आधुनिक Java SDK 2.2.0 प्रयोग गर्छ।
पहिले Java सर्भर सुरु गर्नुहोस्, त्यसपछि Java 25
र Maven 3.9.16 प्रयोग गरेर यस डाइरेक्टरीबाट यो स्वतन्त्र प्रतिलिपि कम्पाइल गर्नुहोस्। यो PowerShell उदाहरणले समाधानको स्रोत फाइल प्रतिस्थापन नगरी अस्थायी
आउटपुट डाइरेक्टरी प्रयोग गर्छ:

```powershell
mvn -B -ntp -f solution/java/pom.xml dependency:build-classpath "-Dmdep.outputFile=target/classpath.txt"
$classpath = Get-Content solution/java/target/classpath.txt -Raw
$output = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item $output -ItemType Directory | Out-Null
Copy-Item client_example_java.java "$output/SDKClient.java"
javac -cp $classpath -d $output "$output/SDKClient.java"
java -cp "$output$([System.IO.Path]::PathSeparator)$classpath" com.microsoft.mcp.sample.client.SDKClient
```

काम सकिएपछि त्यो निश्चित अस्थायी डाइरेक्टरी हटाउनुहोस्।
आउटपुटमा उपलब्ध उपकरणहरू र क्याल्कुलेटरका कार्यहरू तथा
मद्दत उपकरणका नतिजाहरू समावेश हुन्छन्।

### २. C# क्लाइन्ट (`client_example_csharp.cs`)

- **ट्रान्सपोर्ट**: stdio (मानक इनपुट/आउटपुट)
- **लक्ष्य सर्भर**: कम्पाइल गरिएको .NET पहिलो सर्भर, जुन `dotnet`
- **सुविधाहरू**:
  - stdio ट्रान्सपोर्टमार्फत स्वचालित सर्भर सुरुआत
  - उपकरण सूचीकरण
  - उपकरण `add` उपकरण (C# SDK ले विधि प्रकाशित गर्छ `Add` को रूपमा `add`)
  - यसबाट पाठ नतिजा निकाल्ने `CallToolResult`

**चलाउन:** .NET SDK 10.0.404 प्रयोग गर्नुहोस्। यस डाइरेक्टरीबाट सर्भर बिल्ड गर्नुहोस्,
त्यसपछि उदाहरणको छेउमा कन्सोल प्रोजेक्ट सिर्जना गर्नुहोस्:

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

उपकरण सूची र `Add 5 + 3 = Sum 8` आउटपुटमा देखिन्छन्।
नयाँ `csharp-example` डाइरेक्टरी छान्नुहोस्, ताकि विद्यमान फाइलहरू नलेखियोस्।

### ३. TypeScript क्लाइन्ट (`client_example_typescript.ts`)

- **ट्रान्सपोर्ट**: stdio (मानक इनपुट/आउटपुट)
- **लक्ष्य सर्भर**: यसबाट TypeScript सर्भर `01-first-server/solution/typescript`
- **सुविधाहरू**:
  - उपकरण सूचीकरण र `add` उपकरण
  - स्रोत टेम्प्लेट सूचीकरण र पढाइ `greeting://World`
  - प्रम्प्ट सूचीकरण र `review-code` प्रम्प्ट
  - प्रक्रिया बन्द होस् भनेर जडान बन्द गर्छ

**चलाउन:** Node.js 26.14.0 प्रयोग गरेर, क्लाइन्टले सर्भरलाई यसरी सुरु गर्छ
`node build/index.js`, त्यसैले यसलाई first-server TypeScript प्रोजेक्टबाट चलाउनुहोस्।
जाँच गर्नुहोस् कि `src/client_example_typescript.ts` प्रतिलिपि गर्नुअघि अवस्थित छैन:

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

आउटपुटमा `Add 5 + 3 = 8`, अभिवादन स्रोत र समीक्षा प्रम्प्ट समावेश हुन्छन्।
प्रतिलिपि first-server प्रोजेक्टको `src` डाइरेक्टरीमा रहन्छ।

### ४. Python क्लाइन्ट (`client_example_python.py`)

- **ट्रान्सपोर्ट**: stdio (मानक इनपुट/आउटपुट)  
- **लक्ष्य सर्भर**: यसबाट Python सर्भर `01-first-server/solution/python`
- **सुविधाहरू**:
  - Async/कार्यहरूका लागि await ढाँचा
  - उपकरण खोज र `add` र `subtract` उपकरणहरू
  - स्रोत टेम्प्लेट सूचीकरण र पढाइ `greeting://World`

**चलाउन:** यस डाइरेक्टरीबाट CPython 3.13.17 र भर्चुअल वातावरण
प्रयोग गर्नुहोस्, जहाँ MCP Python SDK स्थापना गरिएको हो। हेर्नुहोस्
[Python पहिलो-सर्भर गाइड](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

आउटपुटमा उपकरणहरू, जोड र घटाउका नतिजाहरू, तथा अभिवादन सूचीबद्ध हुन्छन्।
संरचित नतिजाहरूको ठ्याक्कै प्रस्तुतीकरण SDK अनुसार फरक हुन्छ।

## कार्यान्वयनहरूबीचका मुख्य भिन्नताहरू

| भाषा | ट्रान्सपोर्ट | सर्भर सुरुआत | कार्यान्वयन | SDK |
| --- | --- | --- | --- | --- |
| Java | Streamable HTTP | बाह्य | सिंक्रोनस | Java MCP SDK |
| C# | stdio | स्वचालित | Async/await | .NET MCP SDK |
| TypeScript | stdio | स्वचालित | Async/await | Node MCP SDK |
| Python | stdio | स्वचालित | AsyncIO | Python MCP SDK |

## आफ्नो बुझाइ जाँच्नुहोस्

कुन उदाहरणका लागि सर्भर छुट्टै सुरु गर्नुपर्छ? Java क्लाइन्ट; stdio
क्लाइन्टहरूले आफ्ना सर्भरहरू आफैँ सुरु गर्छन्।

## सारांश

यी क्लाइन्टहरूले HTTP वा stdio प्रयोग गरेर खोज र उपकरण चलाउने तरिका देखाउँछन्।

## अब के गर्ने

अगाडि बढ्नुहोस् [LLM क्लाइन्ट पाठमा](../03-llm-client/README.md).

## समस्या समाधान

### सामान्य समस्याहरू

1. **जडान अस्वीकार गरियो**: Java का लागि सर्भर र एन्डपोइन्ट जाँच गर्नुहोस्।
2. **मोड्युल फेला परेन**: आफ्नो भाषाका लागि आवश्यक MCP SDK स्थापना गर्नुहोस्
3. **अनुमति अस्वीकार गरियो**: stdio ट्रान्सपोर्टका लागि फाइल अनुमति जाँच गर्नुहोस्
4. **उपकरण फेला परेन**: सर्भरले अपेक्षित उपकरणहरू कार्यान्वयन गरेको छ भनी पुष्टि गर्नुहोस्

### डिबग सुझावहरू

1. **विस्तृत लगिङ सक्षम गर्नुहोस्** आफ्नो MCP SDK मा
2. **सर्भरका लगहरू जाँच गर्नुहोस्** त्रुटि सन्देशहरूका लागि
3. **उपकरणका नाम र हस्ताक्षर** क्लाइन्ट र सर्भरमा मेल खान्छन् भनी पुष्टि गर्नुहोस्
4. **MCP Inspector प्रयोग गरेर परीक्षण गर्नुहोस्** सर्भरको कार्यक्षमता प्रमाणित गर्न पहिले

## सम्बन्धित दस्तावेज

- [मुख्य क्लाइन्ट ट्युटोरियल](./README.md)
- [MCP सर्भरका उदाहरणहरू](../01-first-server/README.md)
- [LLM एकीकरणसहित MCP](../03-llm-client/README.md)
- [आधिकारिक MCP दस्तावेज](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->