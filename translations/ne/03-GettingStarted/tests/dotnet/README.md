# स्थानीय रूपमा .NET नमुनाहरू परीक्षण गर्नुहोस्

यो पाठले लक्षित गर्छ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
यसले आधिकारिक C# SDK 2.4.1।

## तपाईंले के सिक्नुहुनेछ

यो वैकल्पिक, मध्यवर्ती सन्दर्भ यससँग प्रयोग गर्नुहोस्
[परीक्षण र डिबगिङ](../../08-testing/README.md).
सेटअप समय बाहेक, यो त्यस पाठको ४५–९० मिनेटको अनुमानित अवधिको अंश हो।
तपाईंले नमुनाहरू निर्माण गर्नुहुनेछ, पाँच सर्भरमा एउटा स्थानीय जाँच चलाउनुहुनेछ, र
उपकरणको नतिजा र लाइभ मोडेलको परीक्षणबीचको फरक बताउनुहुनेछ।

## पूर्वापेक्षाहरू

पूरा गर्नुहोस् [.NET को पहिलो सर्भर](../../01-first-server/solution/dotnet/README.md).
क्लाइन्ट, उपकरण र ट्रान्सपोर्टबारे पुनः जानकारी लिन, हेर्नुहोस्
[मुख्य अवधारणाहरू](../../../01-CoreConcepts/README.md).
पूर्ण repository clone, PowerShell 7, र
[.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15)। runtime मात्रले नमुनाहरू निर्माण गर्न सक्दैन।

यदि SDK `PATH`मा छैन भने, सेट गर्नुहोस् `DOTNET_HOST_PATH` लाई यसको `dotnet`
executable मा र `DOTNET_ROOT` लाई यसको स्थापना निर्देशिकामा।

## जाँच कसरी काम गर्छ

एउटा *स्मोक टेस्टले* केही अत्यावश्यक कार्यहरू सुरुदेखि अन्त्यसम्म जाँच्छ। यसले सुरु गर्छ
कम्पाइल गरिएका Debug assemblies (DLLs)को, प्रत्येक सर्भरका सुविधाहरू पत्ता लगाउँछ, र
यसका उपकरणहरू चलाउँछ। स्थानीय विकल्पले मोडेलको अनुरोधको जवाफ दिन्छ; कुनै क्लाउड
प्रमाणिकरण विवरण आवश्यक पर्दैन।

## निर्माण गर्नुहोस् र चलाउनुहोस्

### चरण १: नमुनाहरू निर्माण गर्नुहोस्

repository को मूलबाट, यो PowerShell block चलाउनुहोस्:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$projects = @(
    "03-GettingStarted/01-first-server/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/02-client/solution/server/server.csproj",
    "03-GettingStarted/02-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/03-llm-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/05-stdio-server/solution/dotnet/server.csproj",
    "03-GettingStarted/06-http-streaming/solution/dotnet/server.csproj",
    "03-GettingStarted/samples/csharp/src/calculator.csproj"
)
foreach ($project in $projects) {
    & $dotnet build $project --configuration Debug
    if ($LASTEXITCODE -ne 0) { throw "Build failed: $project" }
}
```

### चरण २: स्मोक टेस्ट चलाउनुहोस्

उही टर्मिनलमा, चलाउनुहोस्:

```powershell
& $dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

सफलतापूर्वक चलेको अवस्थामा अन्तिम दुई लाइन यस्ता हुन्छन्:

```text
PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

यदि PowerShell ले SDK फेला पार्न सकेन भने, चलाउनुहोस् `& $dotnet --list-sdks` र खोज्नुहोस्
`10.0.404`। DLL हराइरहेको छ भने, repository को मूलबाट चरण १ फेरि चलाउनुहोस्:
runner ले खोज्छ `bin/Debug/net10.0`, Release build होइन।

## परीक्षणहरूले के जाँच्छन्

क्लाइन्टले अनुरोध गर्छ `2026-07-28` पुरानो संस्करणमा नफर्कीकन।
यसले प्रयोग गर्छ `server/discover` प्रत्येक सर्भरले के समर्थन गर्छ भनेर पत्ता लगाउन, `tools/list`
यसका उपकरणहरू सूचीबद्ध गर्न, र `tools/call` प्रत्येकलाई चलाउन। परीक्षणहरूले यी कुराहरू पनि जाँच्छन्
नतिजाका प्रकार, क्याससम्बन्धी जानकारी, दोहोर्‍याउन मिल्ने क्रम र असमर्थित
संस्करण त्रुटि (`-32022`)। HTTP अनुरोधमा आफ्नै routing जानकारी हुन्छ;
तिनलाई पुरानो initialization handshake वा session header आवश्यक पर्दैन।

अंकगणितका unit test ले क्याल्कुलेटरलाई प्रत्यक्ष जाँच्छन्, अभाज्य सङ्ख्या
र शून्यले भाग गर्नेसहित। आधारभूत क्लाइन्टले छाप्नुपर्छ `Result: Sum 4`।
model client का लागि, स्थानीय विकल्पले यो चलाउन अनुरोध गर्छ `add`; अन्तरक्रियात्मक स्वीकृति नहुँदा
क्लाइन्टले MCP सर्भरमा पठाउनुअघि नै अनुरोध अस्वीकार गर्छ।

runner ले वास्तविक `02-client/client_example_csharp.cs`
लाई अस्थायी project मा कम्पाइल गरेर वास्तविक stdio सर्भरमा चलाउँछ।

तीनवटा contract जाँचले SDK का त्यस्ता व्यवहार निश्चित गर्छन्, जुन संस्करण बढाउँदा बदलिन सक्छन्।
प्रत्येकले एउटै प्रक्रियाभित्र सर्भर र क्लाइन्ट चलाउँछ र तारमार्फत जाने JSON पढ्छ:

- **प्रोटोकल निश्चितता.** क्लाइन्टमा `McpClientOptions.ProtocolVersion` लाई
  `2026-07-28` मा सेट गर्दा, प्रत्येक अनुरोधको `_meta`मा त्यो संस्करण पठाइन्छ। यस्तो सर्भरसँग
  ले मात्र समर्थन गर्ने `2025-11-25`मा नफर्की, यो असफल हुन्छ
  `initialize`.
- **Nullable संरचित आउटपुट.** एउटा `null` सदस्य, जसलाई उपकरणको आउटपुट
  schema ले अनिवार्य ठान्छ, लाई `null`का रूपमा लेखिन्छ, र scalar `null` नतिजा
  स्वीकार गरिन्छ। अनुमति नदिने schema ले `null` यसलाई अस्वीकार गर्छ।
- **टिप्पणीसहितको सामग्री.** सामग्री `annotations` (का audience र priority) र
  resource-link `icons` लाई जस्ताको तस्तै फिर्ता गर्छ। अज्ञात audience भूमिका अस्वीकार गरिन्छ।

Nullable र टिप्पणीसहितका जाँचहरू C# SDK 2.4.0 मा असफल हुन्छन्, जसले हटायो
अनिवार्य `null` सदस्यहरू र टिप्पणीसहितको सामग्रीका लागि फर्कायो `-32603` । संस्करण
2.4.1 ले दुवै समस्या समाधान गर्‍यो।

यी सर्भरले उपकरणहरू उपलब्ध गराउँछन्, resources वा prompts होइन। परीक्षण-सङ्ग्रहले
लाइभ क्लाउड कल, Docker, deployment, अन्तरक्रियात्मक सम्पादक वा native
ahead-of-time प्रकाशन (स्वतन्त्र रूपमा चल्ने executable निर्माण गर्नु).
जाँच्दैन। कुनै प्रमाणिकरण विवरण वा शुल्क लाग्ने सेवा आवश्यक छैन।

## Inspector CLI जाँचहरू

कुनै एउटा नतिजा आफैँ हेर्न, Node.js 26.14.0 LTS र
[Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0).
प्रयोग गर्नुहोस्। यो वैकल्पिक चरण SDK परीक्षणहरूभन्दा अलग हो।

पास गर्नुहोस् `--protocol-era modern` यो पाठको प्रोटोकल परीक्षण गर्न। एउटा
को सट्टा कम्पाइल गरिएको DLL चलाउनुहोस् `dotnet run` ताकि build को आउटपुट
कनेक्सनमा नदेखियोस्। तपाईंको registry मा Inspector को निश्चित
संस्करण छैन भने, पुरानो संस्करणको सट्टा त्यससँग मेल खाने source release प्रयोग गर्नुहोस्।

पालना गर्नुहोस् [Inspector को source-build मार्गदर्शिका](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
संस्करण जाँचसम्म। त्यो PowerShell सत्रमा, `$inspector` ले राख्छ
निर्माण गरिएको CLI फाइलको पूर्ण path। यस repository को मूलमा फर्कनुहोस्,
त्यसपछि पहिलो सर्भरका उपकरणहरू सूचीबद्ध गर्नुहोस् र चलाउनुहोस् `add`:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$assembly = "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll"
$cli = @($inspector, $dotnet, $assembly)
$options = @("--protocol-era", "modern", "--connect-timeout", "15000",
    "--format", "json")
node @cli --method tools/list @options
node @cli --method tools/call --tool-name add --tool-arg a=2 b=4 @options
```

सूचीमा `add`समावेश हुन्छ; चलाउँदा पाठ `Sum 6`फर्काउँछ। HTTP का लागि, पहिले
HTTP नमुना सुरु गर्नुहोस् र executable तथा DLL का argument लाई
`http://127.0.0.1:3001/mcp --transport http`ले बदल्नुहोस्। उपकरणको नाम प्रयोग गर्नुहोस् `add_numbers`;
; यसको नतिजाको पाठ `6`हुन्छ। CLI को JSON आउटपुटले उपकरणको डेटा यसमा समेट्छ `result`.
यी आदेशहरूले अन्तरक्रियात्मक Inspector UI जाँच्दैनन्।

## Native dependency स्क्यान

project हरू र तिनमा निर्भर package हरू जाँच्न, त्यही
चरण १ को PowerShell सत्र प्रयोग गर्नुहोस्:

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

स्क्यानरको निस्कने कोडसँगै यसको आउटपुट पनि पढ्नुहोस्। आदेश सफल भए पनि
कमजोरी भएका package हरू देखाउन सक्छ; सल्लाह-स्रोत उपलब्ध नहुनु भनेको
स्क्यान सफा हुनु होइन।

## आफ्नो बुझाइ जाँच्नुहोस्

नक्कल गरिएको model call ले उपकरण किन चलाउँदैन? परीक्षण अन्तरक्रियात्मक
स्वीकृतिबिना चल्छ, त्यसैले क्लाइन्टले प्रस्तावित कल अस्वीकार गर्छ।

## सारांश र अर्को चरण

स्थानीय जाँचहरूले लाइभ
model लाई कल नगरी वास्तविक क्लाइन्टलाई नमुनाहरूसँग जोड्छन्। फर्कनुहोस् [परीक्षण र डिबगिङ](../../08-testing/README.md) मा
र आफ्नो सर्भरका लागि जाँच छान्नुहोस्।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->