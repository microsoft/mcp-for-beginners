# .NET के साथ स्टेटलेस कोर

यह पाठ लक्षित करता है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

वास्तविक खोज, प्रति-अनुरोध मेटाडेटा, स्पष्ट हैंडल और प्रतिकृतियों के बीच
प्राधिकरण सीखें। इसे चलाने से पहले [पाठ और केवल स्थानीय पहचान संबंधी चेतावनी पढ़ें](../../README.md)
HTTP मोड चलाने से पहले।

## पूर्वापेक्षाएँ और सेटअप

मानक-लाइब्रेरी परीक्षण रनर के लिए .NET SDK 10.0.404 और Python 3.13.17 का उपयोग करें।
इस निर्देशिका में:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` और `ModelContextProtocol.AspNetCore` को इस संस्करण पर पिन किया गया है
2.4.1, जो लक्षित करता है `net10.0`. SDK के लिए न्यूनतम समर्थित संस्करण 2.0.0 है; यह नमूना उपयोग करता है
रिपॉज़िटरी के नए लक्ष्य संस्करण का। संकलन में चेतावनियों को त्रुटि माना जाता है।

## चलाएँ

```powershell
dotnet run --no-build -- --client
```

अपेक्षा करें `Discovered 2026-07-28`, दोनों टूल नाम और ऐसा परिणाम जिसमें शामिल हो `guide`.
क्लाइंट संशोधन को पिन करता है और पुराने फ़ॉलबैक के बिना वास्तविक खोज करता है।

HTTP के लिए, इस सर्वर को चालू रखें:

```powershell
dotnet run --no-build -- --http
```

किसी अन्य टर्मिनल में:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

ऐसे JSON परिणाम की अपेक्षा करें जिसमें शामिल हो `guide`. परीक्षण सत्यापित करते हैं कि निर्माण और
जारी रखने की प्रक्रिया अलग-अलग प्रतिकृतियों का उपयोग करती है। Ctrl+C से सर्वर रोकें।

## सत्यापित करें

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

पाँच परीक्षण पास होने और दो सूचीबद्ध टूल की अपेक्षा करें। परीक्षण अपने
सर्वर शुरू और बंद करते हैं। API की उत्पत्ति और साक्ष्य की सीमाएँ इस [पाठ में हैं](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->