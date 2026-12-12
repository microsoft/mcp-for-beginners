# పరీక్షణ మరియు డీబగ్గింగ్

ఈ పాఠం లక్ష్యంగా చేసుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**స్థాయి:** మధ్యస్థ. **ప్రణాళిక అంచనా:** సెటప్ మినహా 45–90 నిమిషాలు.
**ముందస్తు అవసరం:** [Inspector](../13-mcp-inspector/README.md) మరియు భద్రత
లో వివరించిన దశ [అభ్యాస మార్గం](../README.md#your-learning-path).

**ప్రయాణం:**
[మునుపటి: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[తదుపరి: Deployment](../09-deployment/README.md).

మీ MCP సర్వర్‌ను పరీక్షించడం ప్రారంభించే ముందు, డీబగ్గింగ్ కోసం అందుబాటులో ఉన్న సాధనాలు మరియు ఉత్తమ పద్ధతులను అర్థం చేసుకోవడం ముఖ్యం. సమర్థవంతమైన పరీక్షణ, మీ సర్వర్ ఆశించిన విధంగా పనిచేస్తుందని నిర్ధారించడంతో పాటు సమస్యలను త్వరగా గుర్తించి పరిష్కరించడంలో సహాయపడుతుంది. మీ MCP అమలును ధృవీకరించడానికి సిఫార్సు చేయబడిన విధానాలను కింది విభాగం వివరిస్తుంది.

## సారాంశం

సరైన పరీక్షణ విధానాన్ని, అత్యంత సమర్థవంతమైన పరీక్షణ సాధనాన్ని ఎలా ఎంచుకోవాలో ఈ పాఠం వివరిస్తుంది.

ది [పిన్ చేసిన అప్‌స్ట్రీమ్ గేట్](../../.github/conformance/README.md) ఇప్పుడు పరీక్షించేది
రెండు పాత్రలను: 37 తప్పనిసరి సర్వర్ సన్నివేశాలు మరియు 32 తప్పనిసరి Python SDK క్లయింట్
సన్నివేశాలు; వీటిలో ప్రతికూల నియంత్రణలు, భద్రపరచిన వైర్ ఆధారాలు ఉంటాయి. పాస్ అయిన
బేస్‌లైన్‌ను పరిగణించే సర్వర్ జాబ్ కూడా తనకు తెలిసిన వైఫల్యాలను నివేదిస్తుంది; ఇది శుభ్రమైన
అనుగుణత పరీక్షలో ఉత్తీర్ణత కాదు. క్లయింట్ గేట్‌కు వైఫల్య బేస్‌లైన్ లేదు; దాని డాక్యుమెంట్ చేసిన
లెగసీ-మాక్ మినహాయింపు జూలై వైర్ ఆధారం కాదు.

## అభ్యాస లక్ష్యాలు

ఈ పాఠం ముగిసే సమయానికి, మీరు చేయగలిగేది:

- పరీక్షణ కోసం వివిధ విధానాలను వివరించడం.
- మీ కోడ్‌ను సమర్థవంతంగా పరీక్షించడానికి వివిధ సాధనాలను ఉపయోగించడం.


## MCP సర్వర్‌లను పరీక్షించడం

మీ సర్వర్‌లను పరీక్షించి డీబగ్ చేయడంలో సహాయపడే సాధనాలను MCP అందిస్తుంది:

- **MCP Inspector**: CLI సాధనంగా, దృశ్య సాధనంగా కూడా అమలు చేయగల కమాండ్-లైన్ సాధనం.
- **మాన్యువల్ పరీక్షణ**: వెబ్ అభ్యర్థనలు పంపడానికి curl వంటి సాధనాన్ని ఉపయోగించవచ్చు; అయితే HTTP అమలు చేయగల ఏ సాధనమైనా సరిపోతుంది.
- **యూనిట్ పరీక్షణ**: సర్వర్, క్లయింట్ రెండింటి లక్షణాలను పరీక్షించడానికి మీకు నచ్చిన పరీక్షణ ఫ్రేమ్‌వర్క్‌ను ఉపయోగించవచ్చు.

### MCP Inspector‌ను ఉపయోగించడం

Inspector Node.js‌తో రూపొందించబడింది. ఈ `npx` కమాండ్, ప్యాకేజీ స్థానికంగా అందుబాటులో లేకపోతే దాన్ని డౌన్‌లోడ్ చేయగలదు
; డౌన్‌లోడ్ చేసిన ప్యాకేజీని npm కాష్ చేయవచ్చు.

ఈ [MCP Inspector](https://github.com/modelcontextprotocol/inspector) మీకు సహాయపడేది:

- **సర్వర్ సామర్థ్యాలను కనుగొనడం**: అందుబాటులో ఉన్న వనరులు, సాధనాలు, ప్రాంప్ట్‌లను స్వయంచాలకంగా గుర్తించడం
- **సాధన అమలును పరీక్షించడం**: వివిధ పారామీటర్‌లను ప్రయత్నించి ప్రతిస్పందనలను తక్షణమే చూడడం
- **సర్వర్ మెటాడేటాను చూడడం**: సర్వర్ సమాచారం, స్కీమాలు, కాన్ఫిగరేషన్‌లను పరిశీలించడం

రూపొందించండి [TypeScript మొదటి సర్వర్‌ను](../01-first-server/solution/typescript/README.md)
దాని డైరెక్టరీ నుంచి కింది కమాండ్‌ను అమలు చేయండి:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

ఈ కమాండ్ Inspector‌ను, ఎంచుకున్న స్థానిక సర్వర్‌ను ప్రారంభిస్తుంది. చూపిన
లింక్‌ను అనుసరించి వెబ్ ఇంటర్‌ఫేస్‌కు వెళ్లి, ఆధునిక ప్రోటోకాల్ యుగాన్ని ఎంచుకుని,
సర్వర్ సాధనాలు, వనరులు, ప్రాంప్ట్‌లను పరిశీలించడానికి కనెక్ట్ చేయండి.

స్థానిక సర్వర్‌కు కనెక్ట్ చేయడానికి ముందు ఉన్న Inspector 0.10.2 చిత్రాన్ని
కింది చిత్రం చూపిస్తుంది; ప్రస్తుత ఇంటర్‌ఫేస్ భిన్నంగా ఉండవచ్చు.

![కనెక్ట్ కాని Node stdio సర్వర్‌ను చూపిస్తున్న పాత Inspector.](../../../../translated_images/te/connect.141db0b2bd05f096.webp)

ఈ సాధనాన్ని CLI మోడ్‌లో కూడా అమలు చేయవచ్చు; అప్పుడు మీరు జోడించాల్సింది `--cli` అట్రిబ్యూట్. సర్వర్‌లోని అన్ని సాధనాలను చూపించేలా సాధనాన్ని “CLI” మోడ్‌లో అమలు చేసే ఉదాహరణ ఇది:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

మీ npm రిజిస్ట్రీలో Inspector 2.18.0 కనిపించకపోతే, CLI-మాత్రమే ప్రత్యామ్నాయం కోసం
[సోర్స్-బిల్డ్ సూచనలను](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
ఉపయోగించండి.

### మాన్యువల్ పరీక్షణ

సర్వర్ సామర్థ్యాలను పరీక్షించడానికి Inspector సాధనాన్ని అమలు చేయడమే కాకుండా, HTTP ఉపయోగించగల క్లయింట్‌ను—ఉదాహరణకు curl‌ను—అమలు చేయడం కూడా ఇలాంటి మరో విధానం.

ఆధునిక HTTP అభ్యర్థనలు స్వతంత్రంగా ఉంటాయి. ప్రారంభ హ్యాండ్‌షేక్ లేదా
ప్రోటోకాల్ సెషన్ ID ఉండదు. ప్రారంభించండి [ప్రాథమిక ప్రమాణీకరణ కలిగిన TypeScript సర్వర్‌ను](../11-simple-auth/code/basic/typescript/README.md)
వద్ద `http://127.0.0.1:8000/mcp`ని సెట్ చేస్తూ, `MCP_TOKEN` స్థానికంగా రూపొందించిన
రెండు షెల్‌లలోనూ సీక్రెట్‌గా ఉంచండి. కింది Bash ఉదాహరణ curl‌ను ఉపయోగిస్తుంది; PowerShell‌లో,
ఉపయోగించండి `curl.exe` మరియు దానికి సరిపోయే ఎన్విరాన్‌మెంట్ వేరియబుల్ సింటాక్స్‌ను.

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

వైర్‌లో విజయవంతమైన ఫలితాల్లో `resultType: "complete"`ఉంటుంది. కనుగొనడం, జాబితాలు
వంటి కాష్ మెటాడేటాను కూడా కలిగి ఉంటాయి `ttlMs` మరియు `cacheScope`లను. Inspector, SDK
సౌలభ్య పద్ధతులు ఈ ఫీల్డ్‌లను సాధారణీకరించి తొలగించవచ్చు: వైర్ కాంట్రాక్ట్‌ను
ధృవీకరించేటప్పుడు ముడి ప్రతిస్పందనలను పరిశీలించండి. మద్దతు లేని రివిజన్‌లు ఎర్రర్‌ను
`-32022`తిరిగి ఇస్తాయి. ఆధారాలు లేనప్పుడు HTTP 401 వస్తుంది; తిరస్కరించిన Hosts, Origins
403ను తిరిగి ఇస్తాయి. నమూనాలో ప్రత్యేకమైన GET స్ట్రీమ్ లేదు.

ఉపయోగించండి [ఆటోమేటెడ్ JS/TS ప్రోటోకాల్ సూట్‌ను](../tests/javascript/README.md) ఈ కాంట్రాక్ట్‌లను క్లౌడ్ ఆధారాలు లేకుండా పునరుత్పాదించగలిగేలా
తనిఖీ చేయడానికి.

### యూనిట్ పరీక్షణ

మీ సాధనాలు, వనరులు ఆశించిన విధంగా పనిచేస్తున్నాయో నిర్ధారించడానికి వాటి కోసం యూనిట్ పరీక్షలు రూపొందించండి. పరీక్షణ కోడ్‌కు ఒక ఉదాహరణ ఇక్కడ ఉంది.
ఇన్‌స్టాల్ చేయండి [భాగస్వామ్య Python పరీక్షణ అవసరాలను](../tests/python/README.md),
ఈ ఉదాహరణను ఇలా సేవ్ చేయండి `test_example.py`మరియు అదే ఎన్విరాన్‌మెంట్‌లో దీన్ని అమలు చేయండి:

```sh
python -m pytest -q test_example.py
```

పాస్ అయిన అమలు ఒక పరీక్షను నివేదిస్తుంది.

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

పైన ఉన్న కోడ్ కింది పనులు చేస్తుంది:

- ఫంక్షన్‌లుగా పరీక్షలు రూపొందించి, assert స్టేట్‌మెంట్‌లను ఉపయోగించడానికి వీలు కల్పించే pytest ఫ్రేమ్‌వర్క్‌ను ఉపయోగిస్తుంది.
- ఒక `add` సాధనం కలిగిన MCP సర్వర్‌ను రూపొందిస్తుంది.
- నెరవేరుతున్నాయని నిర్ధారించడానికి `assert` స్టేట్‌మెంట్‌ను ఉపయోగిస్తుంది.

మరిన్ని ఉదాహరణల కోసం చూడండి [Python SDK జాబితా-పద్ధతి పరీక్షలను](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

పైన ఇచ్చిన ఫైల్‌ను ఉపయోగించి, సామర్థ్యాలు ఆశించినట్లుగా రూపొందుతున్నాయో నిర్ధారించడానికి మీ స్వంత సర్వర్‌ను పరీక్షించవచ్చు.

అన్ని ప్రధాన SDKల్లో ఇలాంటి పరీక్షణ విభాగాలు ఉంటాయి; కాబట్టి మీరు ఎంచుకున్న రన్‌టైమ్‌కు అనుగుణంగా మార్చుకోవచ్చు.

### మూడు సాధనాలు, మూడు ప్రశ్నలు

ఒక సాధనం నుంచి వచ్చే విజయవంతమైన ఫలితం, మరో సాధనం అడిగే ప్రశ్నకు సమాధానం కాదు:

| ఆధారం | సమాధానం ఇచ్చే ప్రశ్న | ఇది నిరూపించనిది |
| --- | --- | --- |
| Inspector 2.18.0లో విజయవంతమైన కాల్ | ఈ క్లయింట్ ఈ సర్వర్‌ను చేరుకుని ఒక్కసారి ఫలితం పొందగలదా? | ఏ ప్రోటోకాల్ రివిజన్ అమలైంది, లేదా సర్వర్ తప్పుడు ఇన్‌పుట్‌ను ఎలా నిర్వహిస్తుంది |
| ప్యాకేజీ పునరుద్ధరణ | పిన్ చేసిన SDK వెర్షన్ ఇన్‌స్టాల్ అయిందా? | కోడ్ ఆధునిక APIని ఉపయోగిస్తుందా లేదా చర్చించి నిర్ణయిస్తుందా అనేది `2026-07-28` |
| పాస్ అయిన అప్‌స్ట్రీమ్ అనుగుణత సన్నివేశం | పేరు పేర్కొన్న ఒక స్పెక్ అవసరాన్ని సర్వర్ తీరుస్తుందా? | మీ సాధనాలు సరైనవని లేదా మీరు అమలు చేయని సన్నివేశాలు పాస్ అవుతాయని |

ఈ రిపాజిటరీ CIలో పిన్ చేసిన అప్‌స్ట్రీమ్ అనుగుణత గేట్‌ను అమలు చేస్తుంది. ఈ
[అనుగుణత గేట్ మార్గదర్శిని](../../.github/conformance/README.md) ఖచ్చితమైన
ప్యాకేజీ వెర్షన్, కమిట్, సన్నివేశాలను పేర్కొంటుంది; జాబ్ విఫలమయ్యేలా ఉద్దేశపూర్వకంగా తప్పుగా రూపొందించిన
సర్వర్‌ను కూడా కలిగి ఉంటుంది. మీ స్వంత CIకి దీన్ని నమూనాగా ఉపయోగించండి: సూట్‌ను పిన్ చేసి,
ఏ సన్నివేశాలు అమలయ్యాయో నమోదు చేసి, ఒక ప్రతికూల ఫిక్చర్‌ను ఉంచండి.

## మీ అవగాహనను తనిఖీ చేసుకోండి

చెల్లని సాధన ఆర్గ్యుమెంట్‌ను ఎందుకు పరీక్షించాలి? చెల్లని ఇన్‌పుట్‌ను విజయవంతమైన ఫలితంగా
తప్పుగా పరిగణించకుండా, అది ఎర్రర్‌ను ఉత్పత్తి చేస్తుందో లేదో ఇది తనిఖీ చేస్తుంది.

## సారాంశం

ఇంటరాక్టివ్‌గా పరిశీలించడానికి Inspector‌ను, వైర్ వివరాల కోసం ముడి HTTPను,
పునరావృత తనిఖీల కోసం ఆటోమేటెడ్ పరీక్షలను ఉపయోగించండి.

## నమూనాలు 

- [Java Calculator](../samples/java/calculator/README.md)
- [.NET Calculator](../samples/csharp/README.md)
- [JavaScript Calculator](../samples/javascript/README.md)
- [TypeScript Calculator](../samples/typescript/README.md)
- [Python Calculator](../samples/python/README.md)

## అదనపు వనరులు

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## తర్వాత ఏమిటి

- తదుపరి: [Deployment](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->