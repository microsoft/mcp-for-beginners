# परीक्षण र डिबगिङ

यो पाठको लक्ष्य हो [MCP विनिर्देशन 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** मध्यम। **योजना अनुमान:** सेटअप बाहेक 45–90 मिनेट।
**पूर्वआवश्यकता:** [Inspector](../13-mcp-inspector/README.md) र सुरक्षासम्बन्धी
चरण, जसको वर्णन छ [सिकाइ मार्गमा](../README.md#your-learning-path).

**यात्रा:**
[अघिल्लो: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[अर्को: डिप्लोयमेन्ट](../09-deployment/README.md).

आफ्नो MCP सर्भरको परीक्षण सुरु गर्नुअघि उपलब्ध उपकरणहरू र डिबगिङका उत्कृष्ट अभ्यासहरू बुझ्नु महत्त्वपूर्ण हुन्छ। प्रभावकारी परीक्षणले सर्भरले अपेक्षाअनुसार काम गर्छ भन्ने सुनिश्चित गर्छ र समस्याहरू छिटो पहिचान गरी समाधान गर्न मद्दत गर्छ। निम्न खण्डमा तपाईंको MCP कार्यान्वयन प्रमाणीकरणका लागि सिफारिस गरिएका तरिकाहरू उल्लेख छन्।

## सिंहावलोकन

यस पाठमा सही परीक्षण विधि र सबैभन्दा प्रभावकारी परीक्षण उपकरण कसरी छनोट गर्ने भन्ने समेटिएको छ।

निश्चित संस्करणमा राखिएको [अपस्ट्रिम गेटले](../../.github/conformance/README.md) अब परीक्षण गर्छ
दुवै भूमिकाको: सर्भरका 37 आवश्यक परिदृश्य र Python SDK क्लाइन्टका 32 आवश्यक
परिदृश्य, नकारात्मक नियन्त्रण र सुरक्षित राखिएका वायर प्रमाणसहित। पास भएको
बेसलाइन-सचेत सर्भर जबले पनि आफ्ना ज्ञात विफलताहरू रिपोर्ट गर्छ; यो पूर्ण रूपमा सफल
अनुरूपता परीक्षण होइन। क्लाइन्ट गेटमा विफलताको बेसलाइन छैन, र यसको दस्तावेजमा उल्लेखित
पुरानो मक अपवाद जुलाईको वायर प्रमाण होइन।

## सिकाइका उद्देश्यहरू

यो पाठको अन्त्यसम्ममा तपाईंले निम्न काम गर्न सक्नुहुनेछ:

- परीक्षणका विभिन्न तरिकाहरू वर्णन गर्न।
- आफ्नो कोड प्रभावकारी रूपमा परीक्षण गर्न विभिन्न उपकरण प्रयोग गर्न।


## MCP सर्भरहरूको परीक्षण

MCP ले तपाईंका सर्भरहरूको परीक्षण र डिबगिङ गर्न मद्दत गर्ने उपकरणहरू प्रदान गर्छ:

- **MCP Inspector**: CLI उपकरण र दृश्य उपकरण दुवै रूपमा चलाउन सकिने कमान्ड लाइन उपकरण।
- **म्यानुअल परीक्षण**: वेब अनुरोधहरू चलाउन curl जस्ता उपकरण प्रयोग गर्न सक्नुहुन्छ, तर HTTP चलाउन सक्ने जुनसुकै उपकरण पनि उपयुक्त हुन्छ।
- **एकाइ परीक्षण**: सर्भर र क्लाइन्ट दुवैका सुविधाहरू परीक्षण गर्न आफूले रुचाएको परीक्षण फ्रेमवर्क प्रयोग गर्न सकिन्छ।

### MCP Inspector प्रयोग गर्ने

Inspector Node.js मा बनाइएको छ। `npx` कमान्डले प्याकेज डाउनलोड गर्न सक्छ
जब त्यो स्थानीय रूपमा पहिले नै उपलब्ध हुँदैन; npm ले डाउनलोड गरिएको प्याकेज क्यासमा राख्न सक्छ।

यो [MCP Inspector](https://github.com/modelcontextprotocol/inspector) ले तपाईंलाई निम्न काममा मद्दत गर्छ:

- **सर्भरका क्षमताहरू पत्ता लगाउने**: उपलब्ध स्रोत, उपकरण र प्रम्प्टहरू स्वतः पत्ता लगाउने
- **उपकरणको कार्यान्वयन परीक्षण गर्ने**: विभिन्न प्यारामिटर प्रयोग गरी वास्तविक समयमा प्रतिक्रियाहरू हेर्ने
- **सर्भरको मेटाडाटा हेर्ने**: सर्भरको जानकारी, स्किमा र कन्फिगरेसनहरू जाँच्ने

बिल्ड गर्नुहोस् [TypeScript को पहिलो सर्भर](../01-first-server/solution/typescript/README.md)
र त्यसको डाइरेक्टरीबाट निम्न कमान्ड चलाउनुहोस्:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

यो कमान्डले Inspector र चयन गरिएको स्थानीय सर्भर सुरु गर्छ।
देखाइएको लिङ्कबाट वेब इन्टरफेसमा जानुहोस्, आधुनिक प्रोटोकल युग चयन गर्नुहोस्, र
सर्भरका उपकरण, स्रोत र प्रम्प्टहरू जाँच्न जडान गर्नुहोस्।

निम्न तस्बिरमा स्थानीय सर्भर जडान गर्नुअघिको Inspector 0.10.2 देखाइएको छ;
हालको इन्टरफेस फरक हुन सक्छ।

![जडान नभएको Node stdio सर्भर देखाउने पुरानो Inspector।](../../../../translated_images/ne/connect.141db0b2bd05f096.webp)

तपाईं यो उपकरण CLI मोडमा पनि चलाउन सक्नुहुन्छ, जसका लागि तपाईंले थप्नुपर्छ `--cli` विशेषता। सर्भरका सबै उपकरण सूचीबद्ध गर्ने गरी उपकरणलाई "CLI" मोडमा चलाएको एउटा उदाहरण यहाँ छ:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

यदि तपाईंको npm रजिस्ट्रीले Inspector 2.18.0 फेला पार्न सकेन भने,
[स्रोतबाट बिल्ड गर्ने निर्देशनहरू](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
लाई CLI मात्र प्रयोग गर्ने विकल्पका लागि हेर्नुहोस्।

### म्यानुअल परीक्षण

सर्भरका क्षमताहरू परीक्षण गर्न inspector उपकरण चलाउनुका अतिरिक्त, curl जस्तो HTTP प्रयोग गर्न सक्ने क्लाइन्ट चलाउनु अर्को त्यस्तै तरिका हो।

आधुनिक HTTP अनुरोधहरू स्वतन्त्र हुन्छन्। प्रारम्भिक ह्यान्डशेक वा
प्रोटोकल सत्र ID हुँदैन। सुरु गर्नुहोस् [आधारभूत प्रमाणीकृत TypeScript सर्भर](../11-simple-auth/code/basic/typescript/README.md)
यस ठेगानामा `http://127.0.0.1:8000/mcp`र सेट गर्नुहोस् `MCP_TOKEN` स्थानीय रूपमा उत्पन्न गरिएको
गोप्य मानमा दुवै शेलमा। निम्न Bash उदाहरणले curl प्रयोग गर्छ; PowerShell मा,
प्रयोग गर्नुहोस् `curl.exe` र सोहीअनुसारको वातावरण चलको सिन्ट्याक्स प्रयोग गर्नुहोस्।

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

सफल वायर परिणामहरूमा हुन्छ `resultType: "complete"`। डिस्कभरी र सूचीहरूमा
यस्ता क्यास मेटाडाटा पनि हुन्छन्: `ttlMs` र `cacheScope`। Inspector र SDK का
सुविधाजनक मेथडहरूले यी फिल्डहरूलाई नर्मलाइज गरेर हटाउन सक्छन्: कच्चा प्रतिक्रियाहरू जाँच्नुहोस्
वायर सम्झौता प्रमाणीकरण गर्दा। असमर्थित संशोधनहरूले त्रुटि फर्काउँछन्
`-32022`। प्रमाणहरू नभएमा HTTP 401 फर्किन्छ; अस्वीकृत Host र Origin हरूले
403 फर्काउँछन्। नमूनाले छुट्टै GET स्ट्रिम उपलब्ध गराउँदैन।

प्रयोग गर्नुहोस् [स्वचालित JS/TS प्रोटोकल सुइट](../tests/javascript/README.md) ताकि
क्लाउड प्रमाणहरू बिना यी सम्झौताहरू पुनरावृत्ति गर्न मिल्ने गरी जाँच्न सकियोस्।

### एकाइ परीक्षण

आफ्ना उपकरण र स्रोतहरूले अपेक्षाअनुसार काम गर्छन् भन्ने सुनिश्चित गर्न तिनका लागि एकाइ परीक्षणहरू बनाउनुहोस्। यहाँ परीक्षण कोडको एउटा उदाहरण छ।
इन्स्टल गर्नुहोस् [साझा Python परीक्षण आवश्यकताहरू](../tests/python/README.md),
यो उदाहरणलाई यस नाममा सेभ गर्नुहोस् `test_example.py`र उही वातावरणमा चलाउनुहोस्:

```sh
python -m pytest -q test_example.py
```

सफल रनले एउटा परीक्षण रिपोर्ट गर्छ।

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

माथिको कोडले निम्न काम गर्छ:

- pytest फ्रेमवर्क प्रयोग गर्छ, जसले तपाईंलाई फङ्सनका रूपमा परीक्षण बनाउन र assert स्टेटमेन्टहरू प्रयोग गर्न दिन्छ।
- एउटा MCP सर्भर बनाउँछ, जसमा `add` उपकरण हुन्छ।
- प्रयोग गर्छ `assert` स्टेटमेन्ट, निश्चित सर्तहरू पूरा भएका छन् कि छैनन् भनेर जाँच्न।

थप उदाहरणका लागि हेर्नुहोस् [Python SDK का सूची-मेथड परीक्षणहरू](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

माथिको फाइल प्रयोग गरेर क्षमताहरू अपेक्षाअनुसार सिर्जना भएका छन् भन्ने सुनिश्चित गर्न तपाईं आफ्नो सर्भर परीक्षण गर्न सक्नुहुन्छ।

सबै प्रमुख SDK हरूमा यस्तै परीक्षण खण्डहरू छन्, त्यसैले तपाईंले रोजेको रनटाइमअनुसार समायोजन गर्न सक्नुहुन्छ।

### तीन उपकरण, तीन प्रश्न

एउटा उपकरणको हरियो नतिजाले अर्को उपकरणको प्रश्नको उत्तर दिँदैन:

| प्रमाण | यसले उत्तर दिने प्रश्न | यसले प्रमाणित नगर्ने कुरा |
| --- | --- | --- |
| Inspector 2.18.0 मा सफल कल | के यो क्लाइन्टले यो सर्भरसम्म पुगेर एक पटक नतिजा प्राप्त गर्न सक्छ? | कुन प्रोटोकल संशोधन चल्यो, वा सर्भरले गलत इनपुट कसरी सम्हाल्छ |
| प्याकेज पुनर्स्थापना | के निश्चित गरिएको SDK संस्करण इन्स्टल भयो? | कोडले आधुनिक API प्रयोग गर्छ वा नेगोसिएट गर्छ भन्ने `2026-07-28` |
| सफल अपस्ट्रिम अनुरूपता परिदृश्य | के सर्भरले विनिर्देशनको एउटा नामित आवश्यकता पूरा गर्छ? | तपाईंका उपकरणहरू सही छन् वा तपाईंले नचलाएका परिदृश्यहरू सफल हुन्छन् भन्ने |

यो रिपोजिटरीले CI मा निश्चित संस्करणको अपस्ट्रिम अनुरूपता गेट चलाउँछ।
[अनुरूपता गेट गाइड](../../.github/conformance/README.md) ले ठ्याक्कै
प्याकेज संस्करण, कमिट र परिदृश्यहरू उल्लेख गर्छ, र जानाजानी बिगारिएको
सर्भर समावेश गर्छ जसले जबलाई विफल बनाउनैपर्छ। यसलाई आफ्नो CI को नमुनाका रूपमा प्रयोग गर्नुहोस्:
सुइटको संस्करण निश्चित गर्नुहोस्, कुन परिदृश्यहरू चले भनेर रेकर्ड गर्नुहोस्, र एउटा नकारात्मक फिक्स्चर राख्नुहोस्।

## आफ्नो बुझाइ जाँच्नुहोस्

अमान्य उपकरण आर्गुमेन्ट किन परीक्षण गर्ने? यसले अमान्य इनपुटलाई
सफल नतिजा ठान्नुको सट्टा त्रुटि उत्पन्न हुन्छ कि हुँदैन भनेर जाँच्छ।

## सारांश

अन्तरक्रियात्मक अन्वेषणका लागि Inspector, वायर विवरणका लागि कच्चा HTTP र
पुनरावृत्ति गर्न मिल्ने जाँचहरूका लागि स्वचालित परीक्षणहरू प्रयोग गर्नुहोस्।

## नमूनाहरू 

- [Java क्याल्कुलेटर](../samples/java/calculator/README.md)
- [.NET क्याल्कुलेटर](../samples/csharp/README.md)
- [JavaScript क्याल्कुलेटर](../samples/javascript/README.md)
- [TypeScript क्याल्कुलेटर](../samples/typescript/README.md)
- [Python क्याल्कुलेटर](../samples/python/README.md)

## थप स्रोतहरू

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## अब के गर्ने

- अर्को: [डिप्लोयमेन्ट](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->