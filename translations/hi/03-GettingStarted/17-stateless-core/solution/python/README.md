# Python में स्टेटलेस कोर

यह पाठ लक्षित है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

खोज, प्रति-कॉल मेटाडेटा, स्पष्ट हैंडल और प्रतिकृति-पार
प्राधिकरण सीखें। HTTP मोड चलाने से पहले पढ़ें [पाठ और केवल-स्थानीय पहचान संबंधी चेतावनी](../../README.md)
।

## पूर्वापेक्षाएँ और सेटअप

Python 3.13.17 का उपयोग करें। इस डायरेक्टरी में वर्चुअल एनवायरनमेंट बनाएँ और सक्रिय करें,
फिर सटीक पिन किए गए संस्करण इंस्टॉल करें:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS पर/Linux पर, सक्रिय करें `source .venv/bin/activate` इसके बजाय।
पिन किए गए संस्करण हैं: MCP SDK 2.3.0, Uvicorn 0.54.0 और httpx2 2.17.0।
SDK का न्यूनतम समर्थित संस्करण 2.0.0 है; रिपॉज़िटरी का लक्षित संस्करण 2.3.0 है।

## चलाएँ

```powershell
python -W error client.py
```

इसकी खोज होने की अपेक्षा करें: `2026-07-28`और जानबूझकर असमर्थित
संस्करण (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`को अस्वीकार किए जाने की; साथ ही
`Documents: guide`। दोनों STDIO कॉल प्रतिकृति की रिपोर्ट करते हैं `stdio`.

HTTP के लिए, इस सर्वर को चालू रखें:

```powershell
python -W error server.py --http
```

उसी एनवायरनमेंट वाले दूसरे टर्मिनल में:

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

निर्माण और आगे जारी रखने के लिए अलग-अलग प्रतिकृतियों की अपेक्षा करें, साथ ही `Documents: guide`.
सर्वर को Ctrl+C से रोकें।

गेटवे प्रतिक्रिया के खंडों को तुरंत आगे भेजता है, जिसमें सदस्यता की
पुष्टियाँ भी शामिल हैं। केवल `subscriptions/listen` में पढ़ने का टाइमआउट नहीं है; सामान्य
कॉल में अपस्ट्रीम टाइमआउट पाँच सेकंड का ही रहता है। डाउनस्ट्रीम स्ट्रीम समाप्त होने पर यह अपस्ट्रीम प्रतिक्रिया को
बंद कर देता है। देखें [पाठ 3.19](../../../19-subscriptions/README.md)
परिवर्तन घटनाओं और दोबारा सुनना शुरू करने के लिए; इस बास्केट की सूची नहीं बदलती।
स्पष्ट सर्वर संस्करण, अनुशंसित प्रतिक्रिया पहचान
मेटाडेटा देता है। वह पहचान शिक्षण क्रेडेंशियल का स्थान कभी नहीं लेती।

## सत्यापित करें

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

पाँच परीक्षणों के सफल होने और दो टूल सूचीबद्ध होने की अपेक्षा करें। परीक्षण अपने
सर्वर स्वयं शुरू और बंद करते हैं। API की उत्पत्ति और साक्ष्य की सीमाएँ [पाठ में दी गई हैं](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->