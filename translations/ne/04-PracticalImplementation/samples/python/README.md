# Python को व्यावहारिक सर्भर र क्लाइन्ट

यो पाठ लक्षित छ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

CPython प्रयोग गर्नुहोस् `3.13.17`, आधिकारिक `mcp` SDK `2.3.0`र pytest `9.2.0`.
यो [व्यावहारिक कार्यान्वयन पाठका विकल्पहरूमध्ये एउटा](../../README.md):
पाठका लागि सेटअप र डाउनलोडबाहेक ६०–१२० मिनेट छुट्याउनुहोस्। तपाईं
Python चलाउनमा सहज हुनुपर्छ र tools तथा resources बुझ्नुपर्छ।
तपाईंले क्लाइन्ट चलाउनुहुनेछ, tool call ट्रेस गर्नुहुनेछ, र prompt तथा
model response बीचको भिन्नता छुट्याउनुहुनेछ।
SDK भनेको MCP application बनाउन प्रयोग गरिने library हो। Resource template ले
resource ठेगानाहरूको एउटा समूह वर्णन गर्छ, जस्तै `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) यी सुविधाहरू उपलब्ध गराउँछ:

| प्रकार | नाम वा URI | उद्देश्य |
| --- | --- | --- |
| Tool | `completion` | बाट एउटा अनुकरण गरिएको प्रतिक्रिया फर्काउनुहोस् `demo-model` |
| Tool | `add` | दुई पूर्णाङ्क जोड्नुहोस् |
| Resource | `models://` | स्थानीय प्रदर्शन model वर्णन गर्नुहोस् |
| Resource template | `greeting://{name}` | व्यक्तिगत अभिवादन फर्काउनुहोस् |
| Prompt | `review_code` | code-review prompt तयार गर्नुहोस् |

कुनै model प्रदायकसँग सम्पर्क गरिँदैन। Temperature र token का प्यारामिटरहरू
उदाहरणका लागि दिइएका इनपुट हुन्, वास्तविक model generation वा प्रयोगको प्रमाण होइनन्।
Tokens भनेका model ले प्रयोग गर्ने पाठका टुक्राहरू हुन्; temperature ले सामान्यतया
model का प्रतिक्रियाहरू कति विविध हुन्छन् भन्ने कुरालाई असर गर्छ। यीमध्ये कुनै सेटिङले पनि यस अनुकरणलाई परिवर्तन गर्दैन।

## स्थापना र चलाउनुहोस्

यो डाइरेक्टरीबाट, लक्षित Python interpreter प्रयोग गरेर:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
$env:PYTHONUNBUFFERED = "1"
python client.py
```

[client.py](../../../../../04-PracticalImplementation/samples/python/client.py) उही Python interpreter प्रयोग गरी आफ्नै सर्भर subprocess सुरु गर्छ र बन्द गर्छ
। छुट्टै terminal मा अर्को सर्भर सुरु नगर्नुहोस्।
यसले पत्ता लागेको version, tool का नाम, योग `12`,
अनुकरण गरिएको completion, model को विवरण, अभिवादन, र review prompt समेटिएको JSON छाप्छ।
उदाहरणका लागि, खोज्नुहोस् `"sum": "12"` र `"greeting": "Hello, MCP Explorer!"`.

यदि activation रोकिएको छ भने, चलाउनुहोस्
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
त्यसपछि `.\.venv\Scripts\python.exe client.py` activation नगरी। परीक्षणका लागि पनि
उही interpreter प्रयोग गर्नुहोस्। कुनै import असफल भएमा, क्लाइन्ट चलाउने interpreter का लागि
स्थापना सफल भएको छ कि छैन जाँच्नुहोस्।

**Windows को सीमा:** Python
`3.13.14` र `mcp` `2.3.0`मा परीक्षण गर्दा discovery को समयसीमा समाप्त भयो। माथिको सेटिङले क्लाइन्टलाई unbuffered बनाउँछ, तर
SDK ले `PYTHONUNBUFFERED` सर्भर subprocess मा अगाडि पठाउँदैन। त्यो प्रक्रिया unbuffered बनाउन,
मा स्पष्ट रूपमा सेटिङ मिलाउनुहोस् `env={"PYTHONUNBUFFERED": "1"}` मा
`StdioServerParameters` वा थप्नुहोस् `-u` सर्भर स्क्रिप्टअघि यसको Python तर्कहरूमा।
यीमध्ये कुनै परिवर्तन पनि pagination का timeout हरूको प्रमाणित समाधान होइन।

अर्को stdio क्लाइन्टलाई सर्भर सुरु गर्न दिन, यो सेटिङ मिलाउनुहोस् `python server.py`.
त्यो आदेश सिधै सुरु गर्दा standard
इनपुट/आउटपुट (stdio)मार्फत MCP सन्देशहरू पर्खिन्छ। सर्भरका लगहरू standard error (stderr)मा जान्छन्,
standard output (stdout)मा होइन; stdout ले protocol सन्देशहरू बोक्छ। यस नमुनामा कुनै remote
listener वा OAuth छैन। OAuth भनेको
सेवाहरूमा पहुँच प्रदान गर्ने framework हो।

## हालको protocol को discovery बुझ्नुहोस्

Discovery ले क्लाइन्टलाई सर्भरले के समर्थन गर्छ भन्ने कुरा थाहा पाउन दिन्छ। क्लाइन्टले
`mode="2026-07-28"` त्यसैले यसले चुपचाप पुरानो
संस्करण प्रयोग गर्न सक्दैन। SDK `2.3.0`मा, संस्करण छान्दा स्थानीय discovery
नतिजा पनि पहिल्यै भरिन्छ। केवल `session.discover()` कल गर्दा सर्भरलाई नसोधी त्यो सुरक्षित नतिजा फर्किन सक्छ।
वास्तविक सर्भर जाँच्न, क्लाइन्टले पठाउँछ
`session.send_discover`प्रतिक्रिया प्रमाणीकरण गर्छ, उपलब्ध गराइएको संस्करण जाँच्छ,
र त्यसपछि त्यो प्रतिक्रिया प्रयोग गर्छ।

त्यसपछिका अनुरोधहरूमा तिनको protocol संस्करण र क्लाइन्टको मेटाडेटा हुन्छ,
जसले क्लाइन्टको पहिचान गराउँछ। यस आधुनिक प्रवाहमा कुनै `initialize` /
`notifications/initialized` आदानप्रदान हुँदैन।

## परीक्षणहरू चलाउनुहोस्

```powershell
python -m pytest -q tests
```

यी पाँच जाँचहरूले वास्तविक SDK सर्भरहरू सुरु गर्छन्, प्रत्येक सुविधा प्रयोग गर्छन्, असमर्थित
model र बिग्रिएका argument अस्वीकार गर्छन्, दस्तावेजीकृत दुवै क्लाइन्ट चलाउँछन्,
र raw stdio नतिजाका मेटाडेटा तथा असमर्थित संस्करणका त्रुटिहरू प्रमाणित गर्छन्।
यस परीक्षण समूहले
[pagination सर्भर र क्लाइन्ट](../../pagination/README.md)लाई पनि समेट्छ, जसमा सबै
पृष्ठहरू, पुराना तथा अमान्य cursor हरू, र नभएका resources समावेश छन्।

## सर्भर निरीक्षण गर्नुहोस्

पालना गर्नुहोस् [Inspector CLI सेटअप](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Inspector ले उही interpreter
र स्थापित SDK चलाओस् भन्नका लागि virtual environment सक्रिय राख्नुहोस्।

## जाँच्नुहोस् र अघि बढ्नुहोस्

खोज्नुहोस् `add` मा [server.py](../../../../../04-PracticalImplementation/samples/python/server.py) र त्यसको call [client.py](../../../../../04-PracticalImplementation/samples/python/client.py).
किन `review_code` आफैँ code review होइन? यसले एउटा prompt फर्काउँछ; यसले
कुनै model चलाउँदैन।

क्लाइन्टले सर्भर पत्ता लगाउँछ र त्यसका tools, resources तथा prompt प्रयोग गर्छ।
पाठको अभ्यासमा फर्कनुहोस्
त्यो [पाठको अभ्यास](../../README.md#exercise) वा प्रयास गर्नुहोस्
[pagination](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->