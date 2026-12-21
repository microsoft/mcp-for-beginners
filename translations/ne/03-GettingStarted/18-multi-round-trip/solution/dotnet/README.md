# .NET सँग बहु-चक्रिय इनपुट

यो पाठ लक्षित गर्छ [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

सिक्नुहोस् `InputRequiredException`, समय-सीमित संरक्षित अवस्था, र SDK
वास्तविक प्रयोगकर्ताको निर्णय सोध्ने elicitation ह्यान्डलर। पढ्नुहोस्
[पहिचान र replay का सीमाहरू](../../README.md#protect-continuation-state).

## पूर्वापेक्षा र सेटअप

मानक library परीक्षण रनरका लागि .NET SDK 10.0.404 र Python 3.13.17 प्रयोग गर्नुहोस्।
यो डाइरेक्टरीमा:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` र `ModelContextProtocol.AspNetCore` लाई निश्चित गरिएको छ
2.4.1, लक्ष्य गर्दै `net10.0`। SDK को समर्थन न्यूनतम संस्करण 2.0.0 हो; यो नमुनाले प्रयोग गर्छ
नयाँ repository लक्ष्य। कम्पाइल गर्दा चेतावनीहरूलाई त्रुटि मानिन्छ।

## चलाउनुहोस्

```powershell
dotnet run --no-build -- --client
```

अपेक्षा गर्नुहोस् `input_required: original request has ended`। टाइप गर्नुहोस् `brief` भन्ने संकेत आएपछि
त्यसपछि अपेक्षा गर्नुहोस् `complete: brief note about MCP`सँग दोहोर्याउनुहोस् `decline`
वा `cancel`; कुनै सूचना नआएको अपेक्षा गर्नुहोस्। SDK ले अवस्था प्रतिध्वनित गर्छ र पुनः प्रयास गर्छ, तर त्यसपछि मात्र जब
ह्यान्डलरले प्रयोगकर्ताको निर्णय फर्काउँछ।

HTTP का लागि, यो सर्भर चलिरहेको राख्नुहोस्:

```powershell
dotnet run --no-build -- --http
```

अर्को टर्मिनलमा:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

अन्तरक्रिया उस्तै हुन्छ। Ctrl+C थिचेर सर्भर रोक्नुहोस्।

## प्रमाणित गर्नुहोस्

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

पाँचवटा परीक्षण सफल हुने र `preview_note` उपकरण। परीक्षणहरूले आफ्नै सर्भरहरू सुरु र बन्द गर्छन्।
आफ्नै सर्भरहरू। Inspector ले खोज जाँच गर्छ; SDK client परीक्षणहरूले पूरा round trip जाँच गर्छन्। हेर्नुहोस्
हेर्नुहोस् [API स्रोतहरू र प्रमाण](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->