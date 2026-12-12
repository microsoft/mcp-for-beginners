# .NET के साथ मल्टी-राउंड-ट्रिप इनपुट

यह पाठ लक्षित करता है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

सीखें `InputRequiredException`, समय-सीमित संरक्षित स्थिति, और एक SDK
एलिसिटेशन हैंडलर के बारे में, जो उपयोगकर्ता से वास्तविक निर्णय पूछता है। पढ़ें
[पहचान और रीप्ले की सीमाएँ](../../README.md#protect-continuation-state).

## पूर्वापेक्षाएँ और सेटअप

मानक लाइब्रेरी टेस्ट रनर के लिए .NET SDK 10.0.404 और Python 3.13.17 का उपयोग करें।
इस डायरेक्टरी में:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` और `ModelContextProtocol.AspNetCore` को इस संस्करण पर पिन किया गया है
2.4.1, जो लक्षित करता है `net10.0`. SDK का न्यूनतम समर्थित संस्करण 2.0.0 है; यह नमूना
नए रिपॉज़िटरी लक्ष्य का उपयोग करता है। कंपाइलेशन में चेतावनियों को त्रुटि माना जाता है।

## चलाएँ

```powershell
dotnet run --no-build -- --client
```

अपेक्षा करें `input_required: original request has ended`। टाइप करें `brief` जब
प्रॉम्प्ट किया जाए, फिर अपेक्षा करें `complete: brief note about MCP`। इसके साथ दोहराएँ `decline`
या `cancel`; किसी नोट की अपेक्षा न करें। SDK स्थिति को प्रतिध्वनित करता है और तभी पुनः प्रयास करता है जब
हैंडलर उपयोगकर्ता का निर्णय लौटा देता है।

HTTP के लिए, इस सर्वर को चालू रखें:

```powershell
dotnet run --no-build -- --http
```

दूसरे टर्मिनल में:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

इंटरैक्शन वही है। Ctrl+C से सर्वर रोकें।

## सत्यापित करें

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

पाँच परीक्षण पास होने और `preview_note` टूल की अपेक्षा करें। परीक्षण अपने सर्वर शुरू और बंद करते हैं।
वे स्वयं के सर्वर शुरू और बंद करते हैं। Inspector डिस्कवरी की जाँच करता है; SDK क्लाइंट परीक्षण
पूरे राउंड ट्रिप को जाँचते हैं। देखें [API स्रोत और साक्ष्य](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->