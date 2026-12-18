# परीक्षण और डीबगिंग

यह पाठ लक्षित करता है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** मध्यम। **अनुमानित समय:** सेटअप को छोड़कर 45–90 मिनट।
**पूर्वापेक्षा:** [Inspector](../13-mcp-inspector/README.md) और सुरक्षा
में वर्णित चरण [सीखने के पथ का](../README.md#your-learning-path).

**यात्रा:**
[पिछला: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[अगला: परिनियोजन](../09-deployment/README.md).

अपने MCP सर्वर का परीक्षण शुरू करने से पहले, डीबगिंग के लिए उपलब्ध टूल और सर्वोत्तम तरीकों को समझना महत्वपूर्ण है। प्रभावी परीक्षण यह सुनिश्चित करता है कि आपका सर्वर अपेक्षा के अनुसार व्यवहार करे और समस्याओं को तुरंत पहचानने तथा हल करने में आपकी मदद करता है। निम्नलिखित अनुभाग में आपके MCP कार्यान्वयन को सत्यापित करने के लिए अनुशंसित तरीके बताए गए हैं।

## अवलोकन

इस पाठ में सही परीक्षण तरीका और सबसे प्रभावी परीक्षण टूल चुनने का तरीका शामिल है।

अब [पिन किया गया अपस्ट्रीम गेट](../../.github/conformance/README.md) दोनों भूमिकाओं का परीक्षण करता है: सर्वर के लिए आवश्यक 37 परिदृश्य और Python SDK क्लाइंट के लिए आवश्यक 32
परिदृश्य, नकारात्मक नियंत्रणों और सुरक्षित रखे गए वायर साक्ष्यों के साथ। सफल
बेसलाइन-जागरूक सर्वर जॉब अब भी अपनी ज्ञात विफलताओं की रिपोर्ट करती है; यह
अनुरूपता की स्वच्छ जांच नहीं है। क्लाइंट गेट में विफलता की कोई बेसलाइन नहीं है, और उसका प्रलेखित
पुराने मॉक का अपवाद जुलाई का वायर साक्ष्य नहीं है।
सीखने के उद्देश्य

## इस पाठ के अंत तक, आप ये कर सकेंगे:

परीक्षण के विभिन्न तरीकों का वर्णन करना।

- अपने कोड का प्रभावी ढंग से परीक्षण करने के लिए अलग-अलग टूल का उपयोग करना।
- MCP सर्वरों का परीक्षण


## MCP आपके सर्वरों का परीक्षण और डीबग करने में मदद के लिए टूल उपलब्ध कराता है:

MCP Inspector

- **एक कमांड-लाइन टूल, जिसे CLI टूल और विज़ुअल टूल—दोनों रूपों में चलाया जा सकता है।**: मैन्युअल परीक्षण
- **वेब अनुरोध भेजने के लिए आप curl जैसे टूल का उपयोग कर सकते हैं, लेकिन HTTP अनुरोध भेजने में सक्षम कोई भी टूल काम करेगा।**: यूनिट परीक्षण
- **सर्वर और क्लाइंट—दोनों की सुविधाओं का परीक्षण करने के लिए आप अपनी पसंद के परीक्षण फ़्रेमवर्क का उपयोग कर सकते हैं।**: MCP Inspector का उपयोग

### Inspector Node.js से बनाया गया है।

कमांड कोई पैकेज डाउनलोड कर सकता है `npx` अगर वह पहले से स्थानीय रूप से उपलब्ध न हो; npm डाउनलोड किए गए पैकेज को कैश कर सकता है।
MCP Inspector

आपकी मदद करता है: [सर्वर की क्षमताओं का पता लगाना](https://github.com/modelcontextprotocol/inspector) उपलब्ध संसाधनों, टूल और प्रॉम्प्ट का अपने-आप पता लगाना

- **टूल के निष्पादन का परीक्षण करना**: अलग-अलग पैरामीटर आज़माना और वास्तविक समय में प्रतिक्रियाएँ देखना
- **सर्वर का मेटाडेटा देखना**: सर्वर की जानकारी, स्कीमा और कॉन्फ़िगरेशन की जाँच करना
- **TypeScript का पहला सर्वर बनाएँ**: और उसकी डायरेक्टरी से निम्नलिखित कमांड चलाएँ:

यह कमांड Inspector और चुने हुए स्थानीय सर्वर को शुरू करता है। [वेब इंटरफ़ेस का प्रदर्शित लिंक खोलें, आधुनिक प्रोटोकॉल युग चुनें, और](../01-first-server/solution/typescript/README.md)
सर्वर के टूल, संसाधनों और प्रॉम्प्ट की जाँच करने के लिए कनेक्ट करें।

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

निम्नलिखित चित्र में स्थानीय सर्वर से कनेक्ट करने से पहले Inspector 0.10.2 दिखाया गया है;
मौजूदा इंटरफ़ेस अलग हो सकता है।
पहले का Inspector, जिसमें Node stdio सर्वर डिस्कनेक्टेड दिख रहा है।

आप इस टूल को CLI मोड में भी चला सकते हैं; इस स्थिति में आप
विशेषता जोड़ते हैं। यहाँ "CLI" मोड में टूल चलाने का एक उदाहरण है, जो सर्वर के सभी टूल सूचीबद्ध करता है:

![अगर आपकी npm रजिस्ट्री को Inspector 2.18.0 नहीं मिलता है, तो CLI-केवल विकल्प के लिए](../../../../translated_images/hi/connect.141db0b2bd05f096.webp)

सोर्स-बिल्ड निर्देशों `--cli` का उपयोग करें।

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

मैन्युअल परीक्षण
[सर्वर की क्षमताओं का परीक्षण करने के लिए Inspector टूल चलाने के अलावा, एक और समान तरीका ऐसा क्लाइंट चलाना है जो HTTP का उपयोग कर सके, जैसे curl।](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
आधुनिक HTTP अनुरोध स्वतंत्र होते हैं। कोई इनिशियलाइज़ेशन हैंडशेक या

### प्रोटोकॉल सत्र ID नहीं होता।

बेसिक प्रमाणीकृत TypeScript सर्वर

को
पर शुरू करें, दोनों शेल में स्थानीय रूप से बनाया गया [गुप्त मान सेट करते हुए। नीचे दिए गए Bash उदाहरण में curl का उपयोग किया गया है; PowerShell में,](../11-simple-auth/code/basic/typescript/README.md)
का उपयोग करें `http://127.0.0.1:8000/mcp`और संबंधित पर्यावरण-चर सिंटैक्स अपनाएँ। `MCP_TOKEN` सफल वायर परिणामों में
शामिल होता है। खोज और सूचियों
में कैश मेटाडेटा भी होता है, जैसे `curl.exe` और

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

। Inspector और SDK `resultType: "complete"`की सहूलियत देने वाली विधियाँ इन फ़ील्ड को सामान्यीकृत करके हटा सकती हैं: वायर अनुबंध को सत्यापित करते समय
कच्ची प्रतिक्रियाओं की जाँच करें। असमर्थित संशोधनों पर त्रुटि `ttlMs` मिलती है। क्रेडेंशियल न होने पर HTTP 401 मिलता है; अस्वीकृत Hosts और Origins `cacheScope`पर 403 मिलता है। नमूने में कोई स्वतंत्र GET स्ट्रीम उपलब्ध नहीं है।
प्रोटोकॉल अनुबंधों को क्लाउड क्रेडेंशियल के बिना दोहराकर जाँचने के लिए
स्वचालित JS
`-32022`TS प्रोटोकॉल सूट
का उपयोग करें।

यूनिट परीक्षण [अपने टूल और संसाधनों के लिए यूनिट परीक्षण बनाएँ, ताकि यह सुनिश्चित हो सके कि वे अपेक्षा के अनुसार काम करते हैं। यहाँ परीक्षण कोड का एक उदाहरण दिया गया है।/साझा Python परीक्षण आवश्यकताएँ](../tests/javascript/README.md) इंस्टॉल करें,
इस उदाहरण को इस नाम से सहेजें

### और इसे उसी परिवेश में चलाएँ:

सफल रन में एक परीक्षण की रिपोर्ट मिलती है।
पिछला कोड यह करता है: [pytest फ़्रेमवर्क का उपयोग करता है, जिससे आप फ़ंक्शन के रूप में परीक्षण बना सकते हैं और assert कथनों का उपयोग कर सकते हैं।](../tests/python/README.md),
एक MCP सर्वर बनाता है, जिसमें एक `test_example.py`टूल होता है।

```sh
python -m pytest -q test_example.py
```

एक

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

कथन का उपयोग करके जाँचता है कि कुछ शर्तें पूरी हुई हैं।

- और उदाहरणों के लिए,
- Python SDK के सूची-विधि परीक्षण `add` देखें।
- ऊपर दी गई फ़ाइल का उपयोग करके, आप अपने सर्वर का परीक्षण कर सकते हैं और सुनिश्चित कर सकते हैं कि क्षमताएँ अपेक्षित रूप से बनाई गई हैं। `assert` सभी प्रमुख SDK में परीक्षण के समान अनुभाग होते हैं, इसलिए आप उन्हें अपने चुने हुए रनटाइम के अनुसार ढाल सकते हैं।

तीन टूल, तीन सवाल [एक टूल का सफल परिणाम किसी दूसरे टूल के सवाल का जवाब नहीं देता:](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

साक्ष्य

यह किस सवाल का जवाब देता है

### यह क्या साबित नहीं करता

Inspector 2.18.0 में सफल कॉल

| क्या यह क्लाइंट इस सर्वर तक पहुँचकर एक बार परिणाम पा सकता है? | कौन-सा प्रोटोकॉल संशोधन चला, या सर्वर अमान्य इनपुट को कैसे संभालता है | पैकेज रीस्टोर |
| --- | --- | --- |
| क्या पिन किया गया SDK संस्करण इंस्टॉल हुआ? | यह कि कोड आधुनिक API का उपयोग करता है या बातचीत के ज़रिए सहमति बनाता है | सफल अपस्ट्रीम अनुरूपता परिदृश्य |
| क्या सर्वर विनिर्देश की एक नामित आवश्यकता पूरी करता है? | यह कि आपके टूल सही हैं, या आपके न चलाए गए परिदृश्य सफल होंगे | यह रिपॉज़िटरी CI में पिन किया गया अपस्ट्रीम अनुरूपता गेट चलाती है। `2026-07-28` |
| अनुरूपता गेट गाइड | सटीक | पैकेज संस्करण, कमिट और परिदृश्यों के नाम बताती है, और इसमें जानबूझकर खराब किया गया एक |

सर्वर शामिल है, जिसके कारण जॉब विफल होनी चाहिए। इसे अपने CI के मॉडल के रूप में उपयोग करें:
[सूट को पिन करें, दर्ज करें कि कौन-से परिदृश्य चले, और एक नकारात्मक फ़िक्स्चर बनाए रखें।](../../.github/conformance/README.md) अपनी समझ जाँचें
अमान्य टूल तर्क का परीक्षण क्यों करें? इससे जाँच होती है कि अमान्य इनपुट को
सफल परिणाम समझने के बजाय त्रुटि उत्पन्न होती है।
सारांश

## इंटरैक्टिव खोज के लिए Inspector, वायर विवरण के लिए रॉ HTTP, और

बार-बार दोहराई जा सकने वाली जाँचों के लिए स्वचालित परीक्षणों का उपयोग करें।
नमूने

## Java कैलकुलेटर

.NET कैलकुलेटर
JavaScript कैलकुलेटर

## TypeScript कैलकुलेटर 

- [Python कैलकुलेटर](../samples/java/calculator/README.md)
- [अतिरिक्त संसाधन](../samples/csharp/README.md)
- [Python SDK](../samples/javascript/README.md)
- [आगे क्या](../samples/typescript/README.md)
- [अगला:](../samples/python/README.md)

## परिनियोजन

- [परीक्षण और डीबगिंग](https://github.com/modelcontextprotocol/python-sdk)

## परीक्षण और डीबगिंग

- परीक्षण और डीबगिंग [परीक्षण और डीबगिंग](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->