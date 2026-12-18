# Python में खोज करना, भरोसा करने जैसा नहीं है

> यह पाठ लक्षित करता है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

स्थानीय रजिस्ट्री सूची को मान्य करें, व्यक्ति द्वारा अनुमोदित टूल परिभाषाओं को पिन करें,
और टूल आउटपुट को उद्धृत डेटा के रूप में रखें। पहले पढ़ें [लैब का अवलोकन](../../README.md)
।

## पूर्वापेक्षाएँ और सेटअप

Python 3.13.17 का उपयोग करें। इस डायरेक्टरी में:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS पर/Linux, सक्रिय करने के लिए उपयोग करें `source .venv/bin/activate` इसके बजाय। एकमात्र
पिन MCP SDK 2.3.0 है। स्कीमा जाँच में उपयोग होता है `jsonschema`, जिसे SDK
पहले से इंस्टॉल करता है।

## चलाएँ

```powershell
python -W error client.py
```

क्लाइंट इन तीन सूचियों को मान्य करता है `fixtures`, शुरू करता है `server.py` के ज़रिए
तीन बार stdio, और JSON रिपोर्ट प्रिंट करता है। इसकी तुलना करें
[अपेक्षित आउटपुट](../../README.md#run-the-lab).

वैकल्पिक सुविधा Beta है और ऐच्छिक है। हर रन फ़िक्स्चर को एक खाली
`127.0.0.1` पोर्ट पर शुरू करता है, फिर उसे रोक देता है:

```powershell
python -W error server_card_elective.py --card accurate
python -W error server_card_elective.py --card drifted
python -W error server_card_elective.py --card invalid
```

## फ़ाइलें

| फ़ाइल | उद्देश्य |
| --- | --- |
| `trust_gate.py` | सूची का सत्यापन, पैकेज का मिलान, origin-keyed allow-list, परिभाषा की हैशिंग, टूल गेट और उद्धृत आउटपुट |
| `server.py` | यह `MCPServer` फ़िक्स्चर। इसे इसके साथ चलाएँ `--variant trusted` या `--variant changed` stdio पर। वैकल्पिक सुविधा के लिए, `loopback_http` इसे इस पते पर उपलब्ध कराता है `127.0.0.1` AI Catalog और Server Card के साथ। |
| `client.py` | तीन-रन का वॉकथ्रू |
| `server_card.py` | Beta वैकल्पिक सुविधा में कार्ड प्राप्त करना, सत्यापन करना और तुलना करना `server/discover` |
| `server_card_elective.py` | एक कार्ड वैरिएंट के लिए वैकल्पिक सुविधा चलाता है |
| `skill_gate.py` | Skills वैकल्पिक सुविधा का होस्ट-साइड गेट: मैनिफ़ेस्ट जाँच, origin-बद्ध अनुमोदन, ज़रूरत पड़ने पर सत्यापित रीड और `allowed-tools` अनुमतियाँ देता है |
| `fixtures/skills.json` | तीन रिकॉर्ड किए गए `skills/list` स्नैपशॉट: विश्वसनीय, एक जोड़ी गई फ़ाइल और बदला हुआ विवरण |
| `test_discover_vs_trust.py` | 37 ऑफ़लाइन टेस्ट |
| `fixtures/` | एक मान्य सूची, एक अमान्य सूची, गलत namespace वाली एक सूची और उसके मार्कर सहित स्थानीय पैकेज मेटाडेटा `mcp-name` मार्कर |
| `schema/` | पिन किए गए रजिस्ट्री और Server Card स्कीमा, उनके लाइसेंस और [`SOURCE.txt`](../../../../../../06-CommunityContributions/discover-vs-trust/solution/python/schema/SOURCE.txt) URL, commit और SHA-256 हैश सहित |

## सत्यापन करें

```powershell
python -W error -m unittest -v test_discover_vs_trust
```

37 टेस्ट पास होने चाहिए। इन्हें इससे भी चला सकते हैं
`python -m pytest -q -p no:cacheprovider test_discover_vs_trust.py`.

टेस्ट नेटवर्क का उपयोग केवल `127.0.0.1` के आगे नहीं करते और किसी क्रेडेंशियल की ज़रूरत नहीं होती; फ़िक्स्चर
कहीं भी कभी कुछ नहीं लिखता। ज़्यादातर टेस्ट इन-प्रोसेस सर्वर से जुड़ते हैं। वैकल्पिक सुविधा के
टेस्ट HTTP फ़िक्स्चर को खाली loopback पोर्ट पर शुरू करते हैं, और दस्तावेज़ीकृत स्क्रिप्ट वाले
टेस्ट चलाते हैं `client.py` और `server_card_elective.py` को subprocesses के रूप में, जिनमें
चेतावनियों को त्रुटियाँ माना जाता है।

| टेस्ट क्लास | यह क्या साबित करता है |
| --- | --- |
| `ListingTests` | मान्य सूची पास होती है। अमान्य सूची पिन किए गए स्कीमा पर विफल होती है, और गलत namespace वाली सूची namespace और स्वामित्व की जाँच पर विफल होती है। मिलते-जुलते namespace, पैकेज का मेल न खाना, गलत npm या OCI मार्कर, वर्ज़न रेंज और बदले हुए स्कीमा बाइट अस्वीकार किए जाते हैं। |
| `DiscoveryIsNotPermissionTests` | खोजे गए टूल को allow-list में शामिल किए बिना कॉल नहीं किया जा सकता। `readOnlyHint` से अनुमोदन नहीं मिलता। अनुमोदन कॉन्फ़िगर किए गए origin के अनुसार होता है, न कि `serverInfo`. |
| `ToolPoisoningTests` | बदली नहीं गई परिभाषा पास होती है। बदला हुआ विवरण, नया टूल या केवल एनोटेशन में बदलाव तब तक रोका जाता है, जब तक कोई व्यक्ति उसे अनुमोदित न करे। बदला हुआ आउटपुट और इंजेक्ट किया गया टेक्स्ट अपने origin के साथ उद्धृत डेटा ही रहते हैं। |
| `ServerCardElectiveTests` | Beta वैकल्पिक सुविधा: सटीक कार्ड इससे मेल खाता है `server/discover` और कुछ भी अनुमति नहीं देता; बदला हुआ कार्ड इससे हार जाता है `server/discover`, अमान्य कार्ड स्कीमा जाँच में विफल होता है, loopback के बाहर plain HTTP अस्वीकार किया जाता है, और Catalog प्रविष्टि में इनमें से ठीक एक होना ज़रूरी है `url` या `data`. |
| `DocumentedScriptsTests` | दोनों स्क्रिप्ट इससे चलती हैं `-W error`, stderr पर कुछ नहीं लिखतीं और मुख्य परिणाम प्रिंट करती हैं। |

वापस जाएँ [लैब के अवलोकन पर](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->