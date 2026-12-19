# Python मा स्टेटलेस कोर

यो पाठले लक्ष्य राख्छ [MCP विशिष्टीकरण 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

खोज, प्रति-कल मेटाडेटा, स्पष्ट ह्यान्डलहरू र प्रतिकृति-पार
प्राधिकरण सिक्नुहोस्। चलाउनु अघि [पाठ र स्थानीय-मात्र पहिचानसम्बन्धी चेतावनी](../../README.md)
HTTP मोड चलाउनुहोस्।

## पूर्वावश्यकताहरू र सेटअप

Python 3.13.17 प्रयोग गर्नुहोस्। यस डाइरेक्टरीमा भर्चुअल वातावरण सिर्जना गरी सक्रिय गर्नुहोस्,
त्यसपछि निश्चित संस्करणहरू स्थापना गर्नुहोस्:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS मा/Linux मा, सक्रिय गर्न `source .venv/bin/activate` बरु प्रयोग गर्नुहोस्।
निश्चित संस्करणहरू MCP SDK 2.3.0, Uvicorn 0.54.0, र httpx2 2.17.0 हुन्।
SDK को न्यूनतम समर्थन संस्करण 2.0.0 हो; 2.3.0 भण्डारको लक्ष्य संस्करण हो।

## चलाउनुहोस्

```powershell
python -W error client.py
```

फेला पर्ने अपेक्षा गर्नुहोस् `2026-07-28`, जानाजानी असमर्थित
संस्करण (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`, र
`Documents: guide`। दुवै STDIO कलहरूले प्रतिकृति `stdio`.

HTTP का लागि, यो सर्भर चलाइराख्नुहोस्:

```powershell
python -W error server.py --http
```

उही वातावरण भएको अर्को टर्मिनलमा:

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

सिर्जना र निरन्तरताका लागि फरक प्रतिकृतिहरू अपेक्षा गर्नुहोस्, साथै `Documents: guide`.
Ctrl+C थिचेर सर्भर रोक्नुहोस्।

गेटवेले सदस्यता
स्वीकृतिहरूसहित प्रतिक्रिया खण्डहरू तुरुन्तै अगाडि पठाउँछ। केवल `subscriptions/listen` मा पढ्ने समयसीमा हुँदैन; सामान्य
कलहरूमा पाँच सेकेन्डको अपस्ट्रिम समयसीमा कायम रहन्छ। डाउनस्ट्रिम स्ट्रिम समाप्त हुँदा यसले अपस्ट्रिम प्रतिक्रिया बन्द गर्छ। हेर्नुहोस्
परिवर्तन घटनाहरू र पुनः-सुन्ने प्रक्रियाका लागि [पाठ 3.19](../../../19-subscriptions/README.md)
; यस बास्केटको क्याटलग परिवर्तन हुँदैन।
स्पष्ट सर्भर संस्करणले सिफारिस गरिएको प्रतिक्रिया पहिचान
मेटाडेटा प्रदान गर्छ। त्यो पहिचानले शिक्षणका लागि दिइएको प्रमाणपत्रलाई कहिल्यै प्रतिस्थापन गर्दैन।

## पुष्टि गर्नुहोस्

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

पाँचवटा परीक्षण सफल हुने र दुईवटा उपकरण सूचीबद्ध हुने अपेक्षा गर्नुहोस्। परीक्षणहरूले आफ्नै सर्भरहरू सुरु र बन्द गर्छन्।
API को उत्पत्ति र प्रमाणका सीमाहरू [पाठमा छन्](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->