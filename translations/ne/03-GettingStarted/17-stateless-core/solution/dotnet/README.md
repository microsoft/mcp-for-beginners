# .NET सहितको स्टेटलेस कोर

यो पाठको लक्ष्य [MCP specification 2026-07-28 हो](https://modelcontextprotocol.io/specification/2026-07-28).

वास्तविक खोज, प्रत्येक अनुरोधका मेटाडेटा, स्पष्ट ह्यान्डलहरू, र प्रतिकृतिहरूबीचको
प्राधिकरण। पढ्नुहोस् [पाठ र स्थानीय-मात्र पहिचानसम्बन्धी चेतावनी](../../README.md)
HTTP मोड चलाउनुअघि।

## पूर्वापेक्षा र सेटअप

मानक-लाइब्रेरी परीक्षण रनरका लागि .NET SDK 10.0.404 र Python 3.13.17 प्रयोग गर्नुहोस्।
यस डाइरेक्टरीमा:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` र `ModelContextProtocol.AspNetCore` को संस्करण निश्चित गरिएको छ
2.4.1, लक्ष्य गर्दै `net10.0`। SDK को न्यूनतम समर्थित संस्करण 2.0.0 हो; यो नमुनाले
रिपोजिटरीको नयाँ लक्ष्य प्रयोग गर्छ। कम्पाइल गर्दा चेतावनीहरूलाई त्रुटिका रूपमा लिइन्छ।

## चलाउनुहोस्

```powershell
dotnet run --no-build -- --client
```

अपेक्षा गर्नुहोस् `Discovered 2026-07-28`, दुवै उपकरणका नामहरू, र यसमा समावेश भएको नतिजा `guide`.
क्लाइन्टले संशोधन निश्चित गर्छ र पुरानो वैकल्पिक प्रणालीमा नफर्की वास्तविक खोज गर्छ।

HTTP का लागि, यो सर्भर चलिरहने गरी राख्नुहोस्:

```powershell
dotnet run --no-build -- --http
```

अर्को टर्मिनलमा:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

यसमा समावेश भएको JSON नतिजा अपेक्षा गर्नुहोस् `guide`। परीक्षणहरूले सिर्जना र
निरन्तरताले फरक प्रतिकृतिहरू प्रयोग गर्छन् भनी जाँच्छन्। Ctrl+C थिचेर सर्भर बन्द गर्नुहोस्।

## प्रमाणित गर्नुहोस्

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

पाँचवटा परीक्षण सफल भएको र दुईवटा उपकरण सूचीबद्ध भएको अपेक्षा गर्नुहोस्। परीक्षणहरूले आफ्नै सर्भरहरू सुरु र बन्द गर्छन्।
API को उत्पत्ति र प्रमाणका सीमाहरू [पाठमा छन्](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->