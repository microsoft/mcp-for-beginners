# .NET का पहला सर्वर

यह पाठ लक्ष्य करता है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) आधिकारिक C# SDK 2.4.1।

एक स्थानीय .NET सर्वर चलाएँ, जो जोड़ने का एक टूल उपलब्ध कराता है।

## आप क्या सीखेंगे

सर्वर को stdio के ज़रिए शुरू करें और उसका टूल देखें।

## आवश्यकताएँ

इस्तेमाल करें [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15)। Inspector 2.18.0 के लिए, इंस्टॉल करें [Node.js 26.14.0 LTS](https://nodejs.org/).
नीचे दिए गए कमांड इस डायरेक्टरी से चलाएँ।
देखें [पहले सर्वर का पाठ](../../README.md).

SDK संभालता है `server/discover`, हर अनुरोध के लिए version और capability metadata, तथा `resultType` फ़ील्ड को। स्वचालित टेस्ट protocol version को पिन करता है, ताकि यह चुपचाप पुराने handshake पर वापस न जा सके।

## -1- निर्भरताएँ इंस्टॉल करें

```bash
dotnet restore
```

## -2- सैंपल चलाएँ

```bash
dotnet run
```

सर्वर stdio transport का इस्तेमाल करता है: यह stdin पर किसी client की प्रतीक्षा करता है और अपने log messages stderr पर लिखता है। इसे रोकने के लिए दबाएँ `Ctrl+C` ।

## -3- सैंपल को टेस्ट करें

Inspector सर्वर की अपनी कॉपी शुरू करता है, इसलिए आपको चरण 2 वाला सर्वर चालू रखने की ज़रूरत नहीं है। यह कमांड चलाएँ:

पहले build करें, फिर compiled सर्वर शुरू करें, ताकि package restoration या build output protocol में बाधा न डाले:

```powershell
dotnet build --configuration Debug
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\dotnet.dll
```

इससे एक वेब सर्वर शुरू होना चाहिए, जिसमें सैंपल को टेस्ट करने के लिए दृश्य इंटरफ़ेस होगा।

सर्वर कनेक्ट हो जाने के बाद, tools की सूची देखने की कोशिश करें और चलाएँ `add`, args 2 और 4 के साथ; आपको परिणाम में `Sum 6` दिखना चाहिए।

### CLI mode में टेस्ट करना

आप यह कमांड चलाकर इसे सीधे CLI mode में शुरू कर सकते हैं:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/list --protocol-era modern
```

सूची में `add` और इसके integer arguments `a` और `b`शामिल होने चाहिए। पूरे
responses में protocol fields शामिल होते हैं, जैसे `resultType`, `ttlMs`, और
`cacheScope`। सर्वर के logs stderr पर भी दिखाई दे सकते हैं।

> [!NOTE]
> C# method को कॉल किया जाता है `Add`, लेकिन MCP C# SDK टूल के नाम snake_caseमें प्रकाशित करता है, इसलिए टूल को कहा जाता है `add`.

किसी टूल को चलाने के लिए यह लिखें:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
```

टूल के परिणाम में यह शामिल होना चाहिए `Sum 3`.

> [!TIP]
> इसके बारे में और पढ़ें [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### स्वचालित protocol टेस्ट

पूरी repository clone से, इन निर्देशों का पालन करें [.NET टेस्ट के निर्देश](../../../tests/dotnet/README.md)। वे इस सर्वर को build करते हैं और discovery, tool listing, `add`तथा असमर्थित protocol version को अस्वीकार किए जाने की जाँच करते हैं।

अगर आपकी npm registry में Inspector की पिन की गई release मौजूद नहीं है, तो लिंक किए गए
टेस्ट निर्देश बताते हैं कि इसे source से कैसे build करें। इस्तेमाल करें
`--protocol-era modern` ताकि CLI के legacy default से बचा जा सके।

## समस्या निवारण

अगर Inspector सर्वर शुरू नहीं कर पाता, तो जाँचें कि `dotnet build` पूरा हुआ है और
compiled DLL ऊपर दिखाए गए path पर मौजूद है।

## अपनी समझ जाँचें

Inspector शुरू करने से पहले build क्यों करें? Compiled सर्वर शुरू करने से बचा जाता है
कि build output stdio protocol stream में चला जाए।

## सारांश

Inspector सर्वर शुरू करता है और stdio के ज़रिए उसका जोड़ने वाला टूल कॉल करता है।

## आगे क्या

जारी रखें [अपने पहले client के साथ](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->