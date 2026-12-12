# Python में गेटवे नीति

> यह पाठ लक्षित करता है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

एक नीति गेटवे, एक MCP सर्वर और एक प्रोवाइडर स्टब को loopback पर चलाएँ, फिर
देखें कि होस्ट क्लाइंट हेडर कैसे प्रतिबिंबित करता है, स्कोप बढ़ाता है, एक ट्रेस आगे ले जाता है और
खोई हुई राइट को सुरक्षित रूप से दोबारा आज़माता है। पहले पढ़ें [पाठ का अवलोकन](../../README.md) ।

## पूर्वापेक्षाएँ और सेटअप

Python 3.13.17 का उपयोग करें। इस डायरेक्टरी में:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS पर/Linux पर, सक्रिय करने के लिए चलाएँ `source .venv/bin/activate` इसके बजाय।
एकमात्र पिन MCP SDK 2.3.0 है। लैब यह भी इम्पोर्ट करती है `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`, और `opentelemetry-api`, जिन्हें
SDK की यह रिलीज़ इंस्टॉल करती है।

## चलाएँ

```powershell
python -W error client.py
```

क्लाइंट प्रोवाइडर, MCP सर्वर और गेटवे को उपलब्ध
loopback पोर्ट पर शुरू करता है, एक वॉकथ्रू चलाता है और JSON की पाँच पंक्तियाँ प्रिंट करता है। उनकी तुलना करें
से [अपेक्षित आउटपुट](../../README.md#run-the-lab).

स्टैक को चालू रखने के लिए, ताकि आप अपने अनुरोध भेज सकें, चलाएँ
`python gateway.py --port 8765`। यह गेटवे URL और लैब issuer प्रिंट करता है,
और तब तक चलता है जब तक आप Ctrl+C नहीं दबाते। इस डायरेक्टरी में किसी दूसरे टर्मिनल में, एक
लैब टोकन बनाएँ, जो उस गेटवे के लिए हो:

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

इसे इस रूप में भेजें `Authorization: Bearer <token>` और उन रूटिंग हेडर के साथ, जिनका
वर्णन पाठ में है। गेटवे ऐसे किसी भी अनुरोध को अस्वीकार करता है जिसमें `Origin` हेडर हो,
इसलिए किसी गैर-ब्राउज़र क्लाइंट का उपयोग करें, जैसे `curl`.

## फ़ाइलें

| फ़ाइल | इसमें क्या है |
| --- | --- |
| `gateway.py` | नीति गेटवे, `running_stack()` हेल्पर और छोड़े गए रिस्पॉन्स की गड़बड़ी। |
| `server.py` | `MCPServer` के साथ `get_forecast` और `book_slot`, idempotent `BookingStore`और `ProviderStub`. |
| `client.py` | `HostClient`: हेडर प्रतिबिंबन, सीमित स्कोप वृद्धि, ट्रेस संदर्भ और सुरक्षित पुनःप्रयास। |
| `tokens.py` | लैब issuer: HS256 टोकन, स्कोप पदानुक्रम, सहमति और इनके साथ कोड एक्सचेंज `iss`. |
| `tracing.py` | W3C `traceparent` पार्सिंग, baggage फ़िल्टरिंग और इन-मेमरी span लॉग। |
| `test_gateway.py` | मानदंड के अनुसार समूहित 44 परीक्षण। |

## सत्यापित करें

```powershell
python -W error -m unittest -v test_gateway
```

44 परीक्षण सफल होने की अपेक्षा करें। ये ऑफ़लाइन हैं और केवल `127.0.0.1` पर
अस्थायी पोर्ट से जुड़ते हैं। `python -m pytest -q` वही परीक्षण चलाता है।

| टेस्ट क्लास | मानदंड |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`, और प्रोटोकॉल संस्करण, बॉडी से मेल खाते हैं; `tools/list` के बिना `Mcp-Name` सफल होता है। |
| `McpParamTests` | एक मान्य `Region` एनोटेशन, अमान्य एनोटेशन और हेडर/बॉडी के मेल न खाने के मामले। |
| `AuthorizationTests` | Issuer, audience, expiry और signature की विफलताएँ (401) स्कोप की विफलताओं से अलग हैं (403); हेडर कभी प्राधिकरण नहीं देते। |
| `StepUpTests` | चैलेंज, सहमति, स्कोप का यूनियन, एक पुनःप्रयास, अस्वीकृति, सीमित पुनःप्रयास और RFC 9207 `iss`. |
| `TraceTests` | प्रोवाइडर तक समान ट्रेस ID और parent लिंक, जिन्हें सुरक्षित रखा जाता है `tracestate`, जबकि संवेदनशील baggage हटा दिया जाता है। |
| `DroppedResponseTests` | समान operation key वाला नया अनुरोध ID एक बुकिंग करता है। |
| `DemoTests` | `client.py` पाठ में दर्ज आउटपुट प्रिंट करता है। |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->