# चलाउन मिल्ने उन्नत MCP उदाहरणहरू

यी नमुनाहरूले लक्ष्य राख्छन् [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python प्रयोग गर्नुहोस् **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, र
`azure-ai-ml` **1.35.2**, पूर्ण पिनहरूका साथ
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt)। परीक्षणहरूले प्रयोग गर्छन् `pytest` **9.2.0**.
बहु-चरण अनुरोधहरू (MRTR) सर्भरलाई क्लाइन्टले अनुरोध पुनः प्रयास गर्नुअघि इनपुट माग्न दिन्छन्
र प्रतिक्रियासहित कार्य पुनः प्रयास गर्छन्।

यसलाई पालना गर्नुहोस् [मोड्युल सेटअप](../README.md#run-and-validate) बनाउन र सक्रिय गर्न
भर्चुअल वातावरण। बाट `05-AdvancedTopics`चलाउनुहोस्:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| स्रोत | पाठ | बाह्य सेवा |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) र [क्लाइन्ट](../../../../05-AdvancedTopics/samples/advanced_client.py) | सन्दर्भ ह्यान्डलहरू, रुटिङ, मिडिया, प्रगति, स्रोतहरू, प्रम्प्टहरू, MRTR | कुनै पनि छैन; सार्वजनिक कृत्रिम फिक्स्चरहरू |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | स्टेटलेस Streamable HTTP, Host/Origin जाँचहरू | कुनै पनि छैन; केवल अंकगणित, स्थानीय र प्रमाणीकरणरहित |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | सीमित स्ट्रिम एडाप्टर र सफाइ | कुनै पनि छैन; प्रक्रियाभित्रका SDK लामहरू |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Sampling का लागि प्रत्यक्ष प्रदायक प्रतिस्थापन | कन्फिगर गरिएको Foundry मोडेल डिप्लोयमेन्ट |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | समीक्षा गरिएको Azure ML कार्य र दर्ता गरिएको मोडेल उपकरण | कन्फिगर गरिएको कार्यक्षेत्र, कार्य र मोडेल |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | साझा MCP प्रमाणका आधारमा दुई विपरीत एजेन्ट र एक निर्णायक | इन्जेक्ट गरिएको प्रदायक क्लाइन्ट |
| [खोज सर्भर](../../../../05-AdvancedTopics/web-search-mcp/server.py) | चार SerpAPI उपकरणहरू | प्रत्यक्ष प्रयोगका लागि SerpAPI कुञ्जी |
| [Foundry ब्रिज](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | आधुनिक MCP मार्फत स्वीकृत एजेन्ट फङ्सन कलहरू | कन्फिगर गरिएको Foundry परियोजना |

परीक्षणहरूले सशुल्क/क्लाउड प्रदायकहरूलाई तिनको सीमामा नक्कल गर्छन्, उत्पादनको
विकल्पका रूपमा होइन। स्थानीय परीक्षणहरूले प्रत्यक्ष Azure/Foundry, SerpAPI वा
वितरित ब्रोकरहरू प्रयोग गर्दैनन्; तिनका लागि उपलब्ध गराइएका स्रोतसाधन र प्रमाणपत्रहरू चाहिन्छ। कुनै पनि
स्थानीय परीक्षण सफल हुँदैमा क्लाउडमा अनुमति वा क्षमता रहेको दाबी हुँदैन।

सन्दर्भ सर्भरको पहिचान बाँध्ने आधार सुरु गर्ने OS प्रयोगकर्ता हो, जुन
स्थानीय stdio का लागि मात्र उपयुक्त छ। यसलाई साझा HTTP सेवाका रूपमा खुला नगर्नुहोस्। प्रयोग गर्नुहोस्
[OAuth उदाहरण](../mcp-oauth2-demo/README.md) र
[सुरक्षा मार्गदर्शन](../mcp-security/README.md) सुरक्षित रिमोट स्रोतहरूका लागि।

आधारभूत SDK API हरूका लागि, हेर्नुहोस्
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[Foundry फङ्सन कलिङ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
र [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

फिर्ता जानुहोस् [मोड्युल अनुक्रमणिका](../README.md) पाठ र त्यसको अभ्यास छान्न।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->