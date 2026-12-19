# TypeScript मा बहु-राउन्ड-ट्रिप इनपुट

यो पाठको लक्ष्य [MCP विशिष्टता 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

टाइपयुक्त elicitation helpers, हस्ताक्षरित state, स्पष्ट प्रयोगकर्ता इनपुट, र नयाँ ID सहितको पुनःप्रयास सिक्नुहोस्।
पढ्नुहोस् [पहिचान र replay सीमाहरू](../../README.md#protect-continuation-state).

## पूर्वापेक्षा र सेटअप

मानक library test runner का लागि Node.js 26.14.0 र Python 3.13.17 प्रयोग गर्नुहोस्।
यस डाइरेक्टरीमा:

```powershell
npm ci
npm run build
```

मोड्युलर क्लाइन्ट/सर्भर/कोर प्याकेजहरू 2.4.0 मा निश्चित गरिएका छन्, र Node adapter
2.1.2, Zod 4.6.7, र TypeScript 6.0.3 मा निश्चित छन्। मोड्युलर SDK को समर्थनको न्यूनतम संस्करण
2.0.0 हो; यो नमुनाले रिपोजिटरीको अझ नयाँ लक्ष्य प्रयोग गर्छ।

यो `cross-spawn` override ले upstream 7.1.1 रिलीज कमिटलाई निश्चित गर्छ
`f408280b07671b1c24d22c7282259016da80403a`, रिपोजिटरीको परम्पराअनुसार
प्याच गरिएको Windows process-spawning निर्भरताका लागि। npm ले
lockfile को अभिलेख अखण्डता जाँच गर्छ; TLS बाइपास आवश्यक पर्दैन।

## चलाउनुहोस्

```powershell
npm run client
```

अपेक्षा गर्नुहोस् `input_required: original request has ended`. टाइप गर्नुहोस् `brief` जब
प्रम्प्ट गरिन्छ। `complete:` सामग्री एरेमा समावेश हुन्छ `brief note about MCP`.
यसका साथ फेरि प्रयास गर्नुहोस् `decline` वा `cancel`; नोट नभएको त्रुटि परिणाम अपेक्षा गर्नुहोस्।

HTTP का लागि, यो सर्भर चलाइराख्नुहोस्:

```powershell
npm start -- --http
```

अर्को टर्मिनलमा:

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

अन्तर्क्रिया उस्तै छ। Ctrl+C थिचेर सर्भर रोक्नुहोस्।

## प्रमाणित गर्नुहोस्

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

पाँचवटा परीक्षण सफल भएको र यो अपेक्षा गर्नुहोस् `preview_note` टुल। परीक्षणहरूले आफ्नै सर्भरहरू सुरु र बन्द गर्छन्।
तिनका। Inspector ले खोजी जाँच गर्छ; SDK क्लाइन्टका परीक्षणहरूले पूर्ण राउन्ड-ट्रिप जाँच गर्छन्।
हेर्नुहोस् [API स्रोत र प्रमाण](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->