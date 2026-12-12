# Python में स्टेटलेस कोर

यह पाठ लक्षित करता है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

खोज, प्रति-कॉल मेटाडेटा, स्पष्ट हैंडल और प्रतिकृतियों के बीच
प्राधिकरण। पढ़ें [पाठ और केवल-स्थानीय पहचान संबंधी चेतावनी](../../README.md)
HTTP मोड चलाने से पहले।

## पूर्वापेक्षाएँ और सेटअप

Python 3.13.17 का उपयोग करें। इस निर्देशिका में वर्चुअल एनवायरनमेंट बनाएँ और सक्रिय करें,
फिर पिन किए गए सटीक संस्करण इंस्टॉल करें:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS/Linux, सक्रिय करें `source .venv/bin/activate` इसके बजाय।
पिन किए गए संस्करण MCP SDK 2.3.0, Uvicorn 0.54.0 और httpx2 2.17.0 हैं।
SDK के लिए समर्थन की न्यूनतम सीमा 2.0.0 है; 2.3.0 रिपॉज़िटरी का लक्ष्य है।

## चलाएँ

```powershell
python -W error client.py
```

खोज की अपेक्षा करें `2026-07-28`, जानबूझकर असमर्थित
संस्करण (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`, और
`Documents: guide`। दोनों STDIO कॉल रेप्लिका की रिपोर्ट करते हैं `stdio`.

HTTP के लिए, इस सर्वर को चालू रखें:

```powershell
python -W error server.py --http
```

उसी एनवायरनमेंट वाले दूसरे टर्मिनल में:

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

निर्माण और जारी रखने के लिए अलग-अलग रेप्लिका की अपेक्षा करें, साथ ही `Documents: guide`.
सर्वर को Ctrl+C से रोकें।

गेटवे प्रतिक्रिया के हिस्सों को तुरंत अग्रेषित करता है, जिसमें सब्सक्रिप्शन
पुष्टियाँ भी शामिल हैं। केवल `subscriptions/listen` में रीड टाइमआउट नहीं है; सामान्य कॉल में अपस्ट्रीम टाइमआउट पाँच सेकंड का बना रहता है। यह अपस्ट्रीम प्रतिक्रिया को
डाउनस्ट्रीम स्ट्रीम समाप्त होने पर बंद करता है। देखें
इवेंट में बदलाव और फिर से सूची बनाने के लिए [पाठ 3.19](../../../19-subscriptions/README.md)
; इस बास्केट की कैटलॉग में बदलाव नहीं होता।
सर्वर का स्पष्ट संस्करण अनुशंसित प्रतिक्रिया-पहचान
मेटाडेटा देता है। वह पहचान कभी भी शिक्षण क्रेडेंशियल की जगह नहीं लेती।

## सत्यापित करें

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

पाँच सफल परीक्षणों और सूचीबद्ध दो टूल की अपेक्षा करें। परीक्षण अपने
सर्वर शुरू और बंद करते हैं। API का स्रोत और साक्ष्य की सीमाएँ इस [पाठ में हैं](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->