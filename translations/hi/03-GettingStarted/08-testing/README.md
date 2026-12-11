# परीक्षण और डीबगिंग

यह पाठ लक्षित करता है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** मध्यम। **अनुमानित समय:** सेटअप के समय को छोड़कर, 45–90 मिनट।
**पूर्वापेक्षा:** [Inspector](../13-mcp-inspector/README.md) और सुरक्षा
में वर्णित [सीखने का मार्ग](../README.md#your-learning-path).

**यात्रा:**
[पिछला: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[अगला: परिनियोजन](../09-deployment/README.md).

अपने MCP सर्वर का परीक्षण शुरू करने से पहले, डीबगिंग के लिए उपलब्ध टूल और सर्वोत्तम तरीकों को समझना ज़रूरी है। प्रभावी परीक्षण यह सुनिश्चित करता है कि आपका सर्वर अपेक्षा के अनुसार काम करे और समस्याओं को जल्दी पहचानने तथा हल करने में आपकी मदद करता है। अगले भाग में आपके MCP कार्यान्वयन को सत्यापित करने के सुझाए गए तरीके बताए गए हैं।

## अवलोकन

इस पाठ में सही परीक्षण तरीका चुनने और सबसे प्रभावी परीक्षण टूल के बारे में बताया गया है।

पिन किया गया अपस्ट्रीम गेट [पिन किया गया अपस्ट्रीम गेट](../../.github/conformance/README.md) अब परीक्षण करता है
दोनों भूमिकाओं का: सर्वर के 37 आवश्यक परिदृश्य और Python SDK क्लाइंट के 32 आवश्यक परिदृश्य
नकारात्मक नियंत्रणों और सहेजे गए वायर साक्ष्य के साथ। सफल
बेसलाइन-जागरूक सर्वर जॉब भी अपनी ज्ञात विफलताएँ रिपोर्ट करता है; यह एक साफ़
अनुरूपता पास नहीं है। क्लाइंट गेट में विफलता की कोई बेसलाइन नहीं है, और इसका दस्तावेज़ीकृत
लीगेसी-मॉक अपवाद जुलाई का वायर साक्ष्य नहीं है।

## सीखने के उद्देश्य

इस पाठ के अंत तक, आप यह कर पाएँगे:

- परीक्षण के विभिन्न तरीकों का वर्णन करना।
- अपने कोड का प्रभावी ढंग से परीक्षण करने के लिए अलग-अलग टूल का उपयोग करना।


## MCP सर्वरों का परीक्षण

MCP आपके सर्वरों का परीक्षण और डीबग करने में मदद के लिए टूल प्रदान करता है:

- **MCP Inspector**: एक कमांड-लाइन टूल, जिसे CLI टूल और दृश्य टूल—दोनों रूपों में चलाया जा सकता है।
- **मैन्युअल परीक्षण**: वेब अनुरोध करने के लिए आप curl जैसे टूल का इस्तेमाल कर सकते हैं, लेकिन HTTP चलाने में सक्षम कोई भी टूल काम करेगा।
- **यूनिट परीक्षण**: सर्वर और क्लाइंट—दोनों की सुविधाओं का परीक्षण करने के लिए आप अपनी पसंद के परीक्षण फ़्रेमवर्क का इस्तेमाल कर सकते हैं।

### MCP Inspector का उपयोग

Inspector, Node.js के साथ बनाया गया है। `npx` कमांड कोई पैकेज डाउनलोड कर सकता है
अगर वह पहले से स्थानीय रूप से उपलब्ध न हो; npm डाउनलोड किए गए पैकेज को कैश कर सकता है।

यह [MCP Inspector](https://github.com/modelcontextprotocol/inspector) इन कामों में मदद करता है:

- **सर्वर की क्षमताएँ खोजें**: उपलब्ध संसाधनों, टूल और प्रॉम्प्ट का अपने आप पता लगाएँ
- **टूल के निष्पादन का परीक्षण करें**: अलग-अलग पैरामीटर आज़माएँ और प्रतिक्रियाएँ तुरंत देखें
- **सर्वर का मेटाडेटा देखें**: सर्वर की जानकारी, स्कीमा और कॉन्फ़िगरेशन जाँचें

बनाएँ [TypeScript का पहला सर्वर](../01-first-server/solution/typescript/README.md)
और उसकी डायरेक्टरी से यह कमांड चलाएँ:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

यह कमांड Inspector और चुने गए स्थानीय सर्वर को शुरू करता है। दिखाए गए
लिंक से वेब इंटरफ़ेस खोलें, आधुनिक प्रोटोकॉल युग चुनें, और
सर्वर के टूल, संसाधनों और प्रॉम्प्ट का निरीक्षण करने के लिए कनेक्ट करें।

नीचे दी गई छवि, स्थानीय सर्वर से कनेक्ट करने से पहले Inspector 0.10.2 दिखाती है;
मौजूदा इंटरफ़ेस अलग हो सकता है।

![पुराने Inspector में डिस्कनेक्ट किया हुआ Node stdio सर्वर दिखाया गया है।](../../../../translated_images/hi/connect.141db0b2bd05f096.webp)

आप इस टूल को CLI मोड में भी चला सकते हैं; इसके लिए आपको `--cli` विकल्प जोड़ना होगा। यहाँ एक उदाहरण है कि टूल को "CLI" मोड में कैसे चलाएँ, जिसमें सर्वर के सभी टूल सूचीबद्ध होते हैं:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

अगर आपकी npm रजिस्ट्री में Inspector 2.18.0 नहीं मिलता है, तो CLI के विकल्प के लिए
[सोर्स-बिल्ड निर्देशों](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
का उपयोग करें।

### मैन्युअल परीक्षण

सर्वर की क्षमताओं का परीक्षण करने के लिए Inspector टूल चलाने के अलावा, एक और मिलता-जुलता तरीका है HTTP का उपयोग करने में सक्षम क्लाइंट चलाना, जैसे कि curl।

आधुनिक HTTP अनुरोध स्वतंत्र होते हैं। इनमें न तो आरंभीकरण हैंडशेक होता है और न ही
प्रोटोकॉल सत्र ID। शुरू करें [बुनियादी प्रमाणीकृत TypeScript सर्वर](../11-simple-auth/code/basic/typescript/README.md)
पर `http://127.0.0.1:8000/mcp`और दोनों शेल में स्थानीय रूप से बनाया गया `MCP_TOKEN` सीक्रेट सेट करें। नीचे दिए गए Bash उदाहरण में curl का उपयोग किया गया है; PowerShell में
इसके बजाय,
का उपयोग करें `curl.exe` और पर्यावरण चर का संगत सिंटैक्स इस्तेमाल करें।

```bash
# Discovery, including the mandatory per-request metadata.
curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: server/discover" \
  -d '{"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/list" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/call" \
  -H "Mcp-Name: get-current-time" \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get-current-time","arguments":{},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'
```

सफल वायर परिणामों में `resultType: "complete"`शामिल होता है। खोज और सूचियों
में कैश मेटाडेटा भी होता है, जैसे `ttlMs` और `cacheScope`। Inspector और SDK के
सुविधाजनक तरीके इन फ़ील्ड को सामान्यीकृत करके हटा सकते हैं: वायर अनुबंध
सत्यापित करते समय कच्ची प्रतिक्रियाएँ जाँचें। असमर्थित संशोधनों पर त्रुटि
`-32022`मिलती है। क्रेडेंशियल न होने पर HTTP 401 मिलता है; अस्वीकृत Hosts और Origins
पर 403 मिलता है। नमूने में कोई स्वतंत्र GET स्ट्रीम उपलब्ध नहीं है।

इन अनुबंधों को क्लाउड क्रेडेंशियल के बिना दोबारा जाँचने के लिए [स्वचालित JS/TS प्रोटोकॉल सूट](../tests/javascript/README.md) का उपयोग करें
।

### यूनिट परीक्षण

यह सुनिश्चित करने के लिए अपने टूल और संसाधनों के यूनिट परीक्षण बनाएँ कि वे अपेक्षा के अनुसार काम करते हैं। यहाँ परीक्षण कोड का एक उदाहरण है।
इंस्टॉल करें [साझा Python परीक्षण आवश्यकताएँ](../tests/python/README.md),
इस उदाहरण को इस नाम से सहेजें `test_example.py`और इसे उसी वातावरण में चलाएँ:

```sh
python -m pytest -q test_example.py
```

सफल रन में एक परीक्षण रिपोर्ट होता है।

```python
from mcp.types import DiscoverResult
import pytest
from mcp import Client
from mcp.server import MCPServer

@pytest.fixture
def anyio_backend():
    return "asyncio"

@pytest.mark.anyio
async def test_modern_tools():
    server = MCPServer("test")

    @server.tool()
    def add(a: int, b: int) -> int:
        return a + b

    async with Client(server, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        assert "2026-07-28" in discovery.supported_versions
        first = await client.list_tools()
        second = await client.list_tools()
        assert [tool.name for tool in first.tools] == ["add"]
        assert first.model_dump() == second.model_dump()
        result = await client.call_tool("add", {"a": 2, "b": 3})
        assert not result.is_error
        assert result.structured_content == {"result": 5}
        assert (await client.call_tool("add", {"a": "invalid", "b": 3})).is_error
```

ऊपर दिया गया कोड ये काम करता है:

- pytest फ़्रेमवर्क का उपयोग करता है, जिससे आप फ़ंक्शन के रूप में परीक्षण बना सकते हैं और assert कथनों का उपयोग कर सकते हैं।
- एक MCP सर्वर बनाता है, जिसमें एक `add` टूल होता है।
- शर्तें पूरी हुई हैं या नहीं, यह जाँचने के लिए `assert` कथन का उपयोग करता है।

और उदाहरणों के लिए देखें [Python SDK की सूची-विधि परीक्षण](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

ऊपर दी गई फ़ाइल के आधार पर, आप यह सुनिश्चित करने के लिए अपने सर्वर का परीक्षण कर सकते हैं कि क्षमताएँ अपेक्षित रूप से बनाई गई हैं।

सभी प्रमुख SDK में परीक्षण से जुड़े ऐसे ही अनुभाग होते हैं, ताकि आप उन्हें अपने चुने हुए रनटाइम के अनुसार ढाल सकें।

### तीन टूल, तीन सवाल

किसी एक टूल का सफल परिणाम दूसरे टूल के सवाल का जवाब नहीं देता:

| साक्ष्य | यह किस सवाल का जवाब देता है | यह क्या साबित नहीं करता |
| --- | --- | --- |
| Inspector 2.18.0 में सफल कॉल | क्या यह क्लाइंट इस सर्वर तक पहुँच सकता है और एक बार परिणाम पा सकता है? | कौन-सा प्रोटोकॉल संशोधन चला, या सर्वर गलत इनपुट को कैसे संभालता है |
| पैकेज रीस्टोर | क्या पिन किया गया SDK संस्करण इंस्टॉल हुआ? | यह कि कोड आधुनिक API का उपयोग करता है या उससे बातचीत करता है `2026-07-28` |
| सफल अपस्ट्रीम अनुरूपता परिदृश्य | क्या सर्वर विनिर्देश की किसी नामित आवश्यकता को पूरा करता है? | यह कि आपके टूल सही हैं, या आपके न चलाए गए परिदृश्य सफल होंगे |

यह रिपॉज़िटरी CI में पिन किया गया अपस्ट्रीम अनुरूपता गेट चलाती है।
[अनुरूपता गेट गाइड](../../.github/conformance/README.md) इसमें सटीक
पैकेज संस्करण, कमिट और परिदृश्यों के नाम दिए गए हैं, और इसमें जानबूझकर खराब बनाया गया
सर्वर शामिल है, जिसके कारण जॉब विफल होना चाहिए। इसे अपनी CI के लिए नमूने के तौर पर इस्तेमाल करें:
सुइट को पिन करें, दर्ज करें कि कौन-से परिदृश्य चले, और एक नकारात्मक फ़िक्चर रखें।

## अपनी समझ जाँचें

अमान्य टूल आर्ग्युमेंट का परीक्षण क्यों करें? इससे जाँच होती है कि अमान्य इनपुट पर
त्रुटि मिलती है, न कि उसे गलती से सफल परिणाम समझ लिया जाता है।

## सारांश

इंटरैक्टिव पड़ताल के लिए Inspector, वायर विवरणों के लिए कच्चे HTTP अनुरोध, और
बार-बार किए जा सकने वाले परीक्षणों के लिए स्वचालित परीक्षण इस्तेमाल करें।

## नमूने 

- [Java कैलकुलेटर](../samples/java/calculator/README.md)
- [.NET कैलकुलेटर](../samples/csharp/README.md)
- [JavaScript कैलकुलेटर](../samples/javascript/README.md)
- [TypeScript कैलकुलेटर](../samples/typescript/README.md)
- [Python कैलकुलेटर](../samples/python/README.md)

## अतिरिक्त संसाधन

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## आगे क्या है

- अगला: [परिनियोजन](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->