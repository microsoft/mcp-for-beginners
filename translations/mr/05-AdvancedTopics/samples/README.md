# चालवता येण्याजोगी प्रगत MCP उदाहरणे

ही नमुने यांना लक्ष्य करतात [MCP तपशील 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python वापरा **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, आणि
`azure-ai-ml` **1.35.2**, यातील आवृत्त्या पूर्णपणे पिन केलेल्या वापरा
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). चाचण्यांमध्ये वापरले आहे `pytest` **9.2.0**.
अनेक फेऱ्यांच्या विनंत्या (MRTR) क्लायंटने प्रतिसादासह एखादी क्रिया पुन्हा करण्यापूर्वी सर्व्हरला इनपुट मागता येऊ देते
त्या प्रतिसादासह क्रिया पुन्हा करतो.

याचे अनुसरण करा: [मॉड्यूल सेटअप](../README.md#run-and-validate) तयार करून सक्रिय करण्यासाठी
आभासी वातावरण. येथून `05-AdvancedTopics`चालवा:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| स्रोत | धडा | बाह्य सेवा |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) आणि [क्लायंट](../../../../05-AdvancedTopics/samples/advanced_client.py) | कॉन्टेक्स्ट हँडल्स, रूटिंग, मीडिया, प्रगती, संसाधने, प्रॉम्प्ट्स, MRTR | काहीही नाही; सार्वजनिक कृत्रिम चाचणी नमुने |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | स्टेटलेस Streamable HTTP, Host/Origin तपासण्या | काहीही नाही; फक्त अंकगणित, स्थानिक आणि प्रमाणीकरणाशिवाय |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | मर्यादित स्ट्रीम अडॅप्टर आणि क्लीनअप | काहीही नाही; प्रक्रियेतील SDK रांगा |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Sampling साठी थेट प्रदाता बदल | कॉन्फिगर केलेले Foundry मॉडेल डिप्लॉयमेंट |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | पुनरावलोकन केलेले Azure ML जॉब आणि नोंदणीकृत-मॉडेल साधन | कॉन्फिगर केलेले वर्कस्पेस, जॉब आणि मॉडेल |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | सामायिक MCP पुराव्यांवर आधारित दोन विरोधी एजंट आणि एक निर्णायक | इंजेक्ट केलेला प्रदाता क्लायंट |
| [शोध सर्व्हर](../../../../05-AdvancedTopics/web-search-mcp/server.py) | चार SerpAPI साधने | प्रत्यक्ष वापरासाठी SerpAPI की |
| [Foundry ब्रिज](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | आधुनिक MCP द्वारे मंजूर एजंट फंक्शन कॉल | कॉन्फिगर केलेला Foundry प्रकल्प |

चाचण्या सशुल्क/क्लाउड प्रदात्यांना त्यांच्या सीमारेषेवर मॉक करतात; उत्पादनातील
पर्यायी व्यवस्था म्हणून कधीच नाही. स्थानिक चाचण्या प्रत्यक्ष Azure/Foundry, SerpAPI किंवा
वितरित ब्रोकरची चाचणी करत नाहीत; त्यासाठी तरतूद केलेली संसाधने आणि प्रमाणपत्रे आवश्यक आहेत. कोणतीही
यशस्वी स्थानिक चाचणी म्हणजे क्लाउड अधिकृतता किंवा क्षमतेचा दावा नाही.

कॉन्टेक्स्ट सर्व्हरची ओळख-बांधणी म्हणजे तो सुरू करणारा OS वापरकर्ता; ती योग्य आहे
फक्त स्थानिक stdio साठी. तो सामायिक HTTP सेवा म्हणून उघड करू नका. वापरा
[OAuth उदाहरण](../mcp-oauth2-demo/README.md) आणि
[सुरक्षा मार्गदर्शन](../mcp-security/README.md) संरक्षित दूरस्थ संसाधनांसाठी.

अंतर्गत SDK API साठी, हे पहा:
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[Foundry फंक्शन कॉलिंग](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
आणि [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

परत जा [मॉड्यूल अनुक्रमणिकेकडे](../README.md) धडा आणि त्याचा सराव निवडण्यासाठी.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->