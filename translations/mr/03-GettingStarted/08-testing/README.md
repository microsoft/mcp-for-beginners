# चाचणी आणि डीबगिंग

हा धडा यासाठी आहे [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** मध्यम. **नियोजनाचा अंदाज:** सेटअपचा वेळ वगळून ४५–९० मिनिटे.
**पूर्वअट:** [Inspector](../13-mcp-inspector/README.md) आणि सुरक्षा
मध्ये वर्णन केलेला टप्पा [शिकण्याच्या मार्गातील](../README.md#your-learning-path).

**प्रवास:**
[मागील: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[पुढील: उपयोजन](../09-deployment/README.md).

तुमच्या MCP सर्व्हरची चाचणी सुरू करण्यापूर्वी, डीबगिंगसाठी उपलब्ध साधने आणि सर्वोत्तम पद्धती समजून घेणे महत्त्वाचे आहे. प्रभावी चाचणीमुळे तुमचा सर्व्हर अपेक्षेप्रमाणे कार्य करतो याची खात्री होते आणि समस्या त्वरीत ओळखून सोडवता येतात. पुढील विभागात तुमच्या MCP अंमलबजावणीचे प्रमाणीकरण करण्यासाठी शिफारस केलेले मार्ग दिले आहेत.

## आढावा

या धड्यात योग्य चाचणी पद्धत आणि सर्वाधिक प्रभावी चाचणी साधन कसे निवडायचे हे समाविष्ट आहे.

पिन केलेला [अपस्ट्रीम गेट](../../.github/conformance/README.md) आता चाचणी घेतो
दोन्ही भूमिका: सर्व्हरसाठी आवश्यक असलेल्या ३७ परिस्थिती आणि Python SDK क्लायंटसाठी आवश्यक असलेल्या ३२
परिस्थिती, नकारात्मक नियंत्रणांसह आणि जतन केलेल्या वायर पुराव्यासह. यशस्वी
बेसलाइन-जाणकार सर्व्हर जॉबमध्येही ज्ञात अपयशे नोंदवली जातात; तो स्वच्छ
अनुरूपता उत्तीर्ण झाल्याचा निकाल नाही. क्लायंट गेटमध्ये अपयशांची कोणतीही बेसलाइन नाही आणि त्याचा दस्तऐवजीकृत
लेगसी-मॉक अपवाद हा जुलै महिन्यातील वायर पुरावा नाही.

## अध्ययनाची उद्दिष्टे

हा धडा पूर्ण केल्यानंतर, तुम्ही हे करू शकाल:

- चाचणीच्या विविध पद्धतींचे वर्णन करणे.
- तुमच्या कोडची प्रभावीपणे चाचणी घेण्यासाठी विविध साधने वापरणे.


## MCP सर्व्हरची चाचणी

तुमच्या सर्व्हरची चाचणी आणि डीबगिंग करण्यासाठी MCP साधने उपलब्ध करून देते:

- **MCP Inspector**: कमांड-लाइन साधन, जे CLI साधन आणि दृश्य साधन अशा दोन्ही प्रकारे चालवता येते.
- **हाताने चाचणी**: वेब विनंत्या पाठवण्यासाठी curl सारखे साधन वापरू शकता; पण HTTP चालवू शकणारे कोणतेही साधन चालेल.
- **युनिट चाचणी**: सर्व्हर आणि क्लायंट या दोघांच्या वैशिष्ट्यांची चाचणी घेण्यासाठी तुम्ही तुमचे पसंतीचे चाचणी फ्रेमवर्क वापरू शकता.

### MCP Inspector वापरणे

Inspector Node.js वापरून तयार केले आहे. `npx` हे कमांड स्थानिकरित्या उपलब्ध नसल्यास पॅकेज डाउनलोड करू शकते; npm डाउनलोड केलेले पॅकेज कॅशे करू शकते.
हे

MCP Inspector [तुम्हाला यासाठी मदत करते:](https://github.com/modelcontextprotocol/inspector) यामुळे मदत होते:

- **सर्व्हरची क्षमता शोधा**: उपलब्ध संसाधने, साधने आणि प्रॉम्प्ट स्वयंचलितपणे शोधा
- **साधनाची अंमलबजावणी तपासा**: वेगवेगळे पॅरामीटर्स वापरून पहा आणि प्रतिसाद तत्काळ पाहा
- **सर्व्हरचा मेटाडेटा पाहा**: सर्व्हरची माहिती, स्कीमा आणि कॉन्फिगरेशन तपासा

तयार करा: [पहिला TypeScript सर्व्हर](../01-first-server/solution/typescript/README.md)
आणि त्याच्या डिरेक्टरीमधून पुढील कमांड चालवा:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

ही कमांड Inspector आणि निवडलेला स्थानिक सर्व्हर सुरू करते. दाखवलेली
वेब इंटरफेसची लिंक उघडा, आधुनिक प्रोटोकॉल युग निवडा आणि
सर्व्हरची साधने, संसाधने आणि प्रॉम्प्ट तपासण्यासाठी कनेक्ट करा.

खालील प्रतिमेत स्थानिक सर्व्हरशी कनेक्ट करण्यापूर्वीचा Inspector 0.10.2 दाखवला आहे;
सध्याचा इंटरफेस वेगळा असू शकतो.

![पूर्वीचा Inspector; Node stdio सर्व्हरशी कनेक्शन केलेले नाही.](../../../../translated_images/mr/connect.141db0b2bd05f096.webp)

हे साधन CLI मोडमध्येही चालवू शकता; त्या वेळी तुम्ही `--cli` अॅट्रिब्यूट जोडता. सर्व्हरवरील सर्व साधनांची यादी दाखवण्यासाठी हे साधन “CLI” मोडमध्ये चालवण्याचे उदाहरण येथे आहे:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

तुमच्या npm रजिस्ट्रीमध्ये Inspector 2.18.0 सापडत नसल्यास, CLI-साठी पर्यायी
[सोर्स-बिल्ड सूचना](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
वापरा.

### हाताने चाचणी

सर्व्हरची क्षमता तपासण्यासाठी Inspector साधन चालवण्याव्यतिरिक्त, curl सारख्या HTTP वापरू शकणाऱ्या क्लायंटचा वापर करणे हा आणखी एक समान मार्ग आहे.

आधुनिक HTTP विनंत्या स्वतंत्र असतात. प्रारंभिक हँडशेक किंवा
प्रोटोकॉल सत्र ID नसतो. सुरू करा: [मूलभूत प्रमाणीकरण असलेला TypeScript सर्व्हर](../11-simple-auth/code/basic/typescript/README.md)
येथे `http://127.0.0.1:8000/mcp`सेट करून, `MCP_TOKEN` दोन्ही शेलमध्ये स्थानिकरित्या तयार केलेले
गुपित वापरा. खालील Bash उदाहरणात curl वापरले आहे; PowerShell मध्ये,
वापरा `curl.exe` आणि त्यानुसार पर्यावरण-चलांची मांडणी करा.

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

यशस्वी वायर परिणामांमध्ये `resultType: "complete"`असते. शोध आणि याद्यांमध्ये
यांसारखा कॅशे मेटाडेटाही असतो: `ttlMs` आणि `cacheScope`. Inspector आणि SDK
मधील सोयीच्या पद्धती ही फील्ड सामान्य स्वरूपात आणून काढून टाकू शकतात:
वायर कराराचे प्रमाणीकरण करताना कच्चे प्रतिसाद तपासा. असमर्थित पुनरावृत्त्यांसाठी त्रुटी
`-32022`परत येते. क्रेडेन्शियल्स नसल्यास HTTP 401 मिळतो; नाकारलेल्या Hosts आणि Origins
साठी 403 मिळतो. या नमुन्यात स्वतंत्र GET stream उपलब्ध नाही.

वापरा: [स्वयंचलित JS/TS प्रोटोकॉल संच](../tests/javascript/README.md) हे
क्लाउड क्रेडेन्शियल्सशिवाय हे करार पुनरुत्पादित पद्धतीने तपासण्यासाठी.

### युनिट चाचणी

तुमची साधने आणि संसाधने अपेक्षेप्रमाणे कार्य करतात याची खात्री करण्यासाठी त्यांच्यासाठी युनिट चाचण्या तयार करा. चाचणी कोडचे उदाहरण येथे आहे.
स्थापित करा: [सामायिक Python चाचणी आवश्यकता](../tests/python/README.md),
हे उदाहरण म्हणून जतन करा: `test_example.py`आणि त्याच वातावरणात चालवा:

```sh
python -m pytest -q test_example.py
```

यशस्वी रनमध्ये एक चाचणी नोंदवली जाते.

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

वरील कोड पुढील गोष्टी करतो:

- pytest फ्रेमवर्कचा वापर करतो, ज्यामुळे फंक्शन्स म्हणून चाचण्या तयार करता येतात आणि assert स्टेटमेंट्स वापरता येतात.
- एक MCP सर्व्हर तयार करतो, ज्यामध्ये `add` साधन असते.
- वापरतो `assert` काही अटी पूर्ण झाल्या आहेत का हे तपासण्यासाठी स्टेटमेंट.

अधिक उदाहरणांसाठी, पहा: [Python SDK यादी-पद्धतीच्या चाचण्या](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

वरील फाइल वापरून, क्षमता अपेक्षेप्रमाणे तयार झाल्या आहेत याची खात्री करण्यासाठी तुम्ही स्वतःच्या सर्व्हरची चाचणी घेऊ शकता.

सर्व प्रमुख SDK मध्ये अशाच प्रकारचे चाचणी विभाग आहेत, त्यामुळे तुम्ही तुमच्या निवडलेल्या रनटाइमनुसार त्यात बदल करू शकता.

### तीन साधने, तीन प्रश्न

एका साधनाचा हिरवा निकाल दुसऱ्या साधनाच्या प्रश्नाचे उत्तर देत नाही:

| पुरावा | यातून कोणत्या प्रश्नाचे उत्तर मिळते | यातून काय सिद्ध होत नाही |
| --- | --- | --- |
| Inspector 2.18.0 मधील यशस्वी कॉल | हा क्लायंट या सर्व्हरपर्यंत पोहोचून एकदा निकाल मिळवू शकतो का? | कोणती प्रोटोकॉल पुनरावृत्ती वापरली गेली, किंवा चुकीच्या इनपुटवर सर्व्हर कसा प्रतिसाद देतो |
| पॅकेज रिस्टोअर | पिन केलेली SDK आवृत्ती स्थापित झाली का? | कोड आधुनिक API वापरतो किंवा त्यावर सहमती करतो, हे `2026-07-28` |
| अपस्ट्रीम अनुरूपता परिस्थिती उत्तीर्ण होणे | सर्व्हर स्पेसिफिकेशनची एका विशिष्ट आवश्यकतेची पूर्तता करतो का? | तुमची साधने योग्य आहेत, किंवा तुम्ही न चालवलेल्या परिस्थिती उत्तीर्ण होतात, हे |

हे रेपॉझिटरी CI मध्ये पिन केलेला अपस्ट्रीम अनुरूपता गेट चालवते.
[अनुरूपता गेट मार्गदर्शक](../../.github/conformance/README.md) अचूक
पॅकेज आवृत्ती, कमिट आणि परिस्थिती नमूद करते, तसेच मुद्दाम बिघडवलेला
सर्व्हर समाविष्ट करते, ज्यामुळे जॉब अयशस्वी होणे आवश्यक आहे. तुमच्या स्वतःच्या CI साठी हे नमुना म्हणून वापरा: संच पिन करा,
कोणत्या परिस्थिती चालल्या याची नोंद ठेवा आणि एक नकारात्मक फिक्स्चर कायम ठेवा.

## तुमची समज तपासा

अवैध साधन आर्ग्युमेंटची चाचणी का घ्यावी? यामुळे अवैध इनपुटला यशस्वी निकाल समजण्याऐवजी
त्रुटी मिळते याची तपासणी होते.

## सारांश

परस्परसंवादी पाहणीसाठी Inspector, वायरवरील तपशीलांसाठी कच्चा HTTP आणि
पुन्हा करता येणाऱ्या तपासण्यांसाठी स्वयंचलित चाचण्या वापरा.

## नमुने 

- [Java कॅल्क्युलेटर](../samples/java/calculator/README.md)
- [.NET कॅल्क्युलेटर](../samples/csharp/README.md)
- [JavaScript कॅल्क्युलेटर](../samples/javascript/README.md)
- [TypeScript कॅल्क्युलेटर](../samples/typescript/README.md)
- [Python कॅल्क्युलेटर](../samples/python/README.md)

## अतिरिक्त संसाधने

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## पुढे काय

- पुढील: [उपयोजन](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->