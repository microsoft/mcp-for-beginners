# चलाने योग्य उन्नत MCP उदाहरण

ये नमूने लक्षित हैं [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python का उपयोग करें **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, और
`azure-ai-ml` **1.35.2**, इनमें पूरी पिन की गई निर्भरताओं के साथ
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). परीक्षण उपयोग करते हैं `pytest` **9.2.0**.
बहु-चक्र अनुरोध (MRTR) सर्वर को क्लाइंट द्वारा
प्रतिक्रिया के साथ किसी कार्रवाई को दोबारा आज़माने से पहले इनपुट माँगने देता है।

इन निर्देशों का पालन करें [मॉड्यूल सेटअप](../README.md#run-and-validate) बनाने और सक्रिय करने के लिए
एक वर्चुअल परिवेश। यहाँ से `05-AdvancedTopics`चलाएँ:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| स्रोत | पाठ | बाहरी सेवा |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) और [क्लाइंट](../../../../05-AdvancedTopics/samples/advanced_client.py) | संदर्भ हैंडल, रूटिंग, मीडिया, प्रगति, संसाधन, प्रॉम्प्ट, MRTR | कोई नहीं; सार्वजनिक कृत्रिम फ़िक्स्चर |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | स्टेटलेस स्ट्रीम करने योग्य HTTP, Host/Origin जाँच | कोई नहीं; केवल अंकगणित, स्थानीय और अप्रमाणीकृत |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | सीमित स्ट्रीम अडैप्टर और सफ़ाई | कोई नहीं; प्रक्रिया के भीतर SDK कतारें |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Sampling के लिए प्रत्यक्ष प्रदाता प्रतिस्थापन | कॉन्फ़िगर किया गया Foundry मॉडल डिप्लॉयमेंट |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | समीक्षित Azure ML जॉब और पंजीकृत-मॉडल टूल | कॉन्फ़िगर किया गया वर्कस्पेस, जॉब और मॉडल |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | साझा MCP साक्ष्यों पर दो विरोधी एजेंट और एक निर्णायक | प्रदत्त प्रदाता क्लाइंट |
| [खोज सर्वर](../../../../05-AdvancedTopics/web-search-mcp/server.py) | चार SerpAPI टूल | लाइव निष्पादन के लिए SerpAPI कुंजी |
| [Foundry ब्रिज](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | आधुनिक MCP के ज़रिए स्वीकृत एजेंट फ़ंक्शन कॉल | कॉन्फ़िगर किया गया Foundry प्रोजेक्ट |

परीक्षण सशुल्क/क्लाउड प्रदाताओं को उनकी सीमा पर मॉक करते हैं, कभी भी उत्पादन
फ़ॉलबैक के रूप में नहीं। स्थानीय परीक्षण लाइव Azure/Foundry, SerpAPI या
वितरित ब्रोकर का परीक्षण नहीं करते; इनके लिए प्रावधानित संसाधन और क्रेडेंशियल आवश्यक हैं। कोई भी
स्थानीय परीक्षण में सफल होना क्लाउड प्राधिकरण या क्षमता का दावा नहीं है।

संदर्भ सर्वर की पहचान-बाइंडिंग उसे लॉन्च करने वाला OS उपयोगकर्ता है, जो
केवल स्थानीय stdio के लिए उपयुक्त है। इसे साझा HTTP सेवा के रूप में उजागर न करें। संरक्षित दूरस्थ संसाधनों के लिए
[OAuth उदाहरण](../mcp-oauth2-demo/README.md) और
[सुरक्षा मार्गदर्शन](../mcp-security/README.md) का उपयोग करें।

अंतर्निहित SDK API के लिए, देखें
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[Foundry फ़ंक्शन कॉलिंग](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
और [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

वापस जाएँ [मॉड्यूल अनुक्रमणिका](../README.md) को, ताकि पाठ और उसका अभ्यास चुन सकें।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->