# పరీక్ష మరియు డీబగ్గింగ్

ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**స్థాయి:** మధ్యస్థం. **ప్రణాళిక అంచనా:** సెటప్ సమయాన్ని మినహాయించి 45–90 నిమిషాలు.
**ముందస్తు అవసరం:** [Inspector](../13-mcp-inspector/README.md) మరియు భద్రతా
లో వివరించిన దశ [అభ్యాస మార్గం](../README.md#your-learning-path).

**అభ్యాస ప్రయాణం:**
[మునుపటి: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[తదుపరి: విస్తరణ](../09-deployment/README.md).

మీ MCP సర్వర్‌ను పరీక్షించడం ప్రారంభించే ముందు, డీబగ్గింగ్ కోసం అందుబాటులో ఉన్న సాధనాలు మరియు ఉత్తమ పద్ధతులను అర్థం చేసుకోవడం ముఖ్యం. సమర్థవంతమైన పరీక్ష మీ సర్వర్ ఆశించిన విధంగా పనిచేస్తుందని నిర్ధారిస్తుంది, అలాగే సమస్యలను త్వరగా గుర్తించి పరిష్కరించడంలో సహాయపడుతుంది. మీ MCP అమలును ధృవీకరించడానికి సిఫార్సు చేసిన విధానాలను ఈ క్రింది విభాగం వివరిస్తుంది.

## అవలోకనం

సరైన పరీక్షా విధానాన్ని, అలాగే అత్యంత ప్రభావవంతమైన పరీక్షా సాధనాన్ని ఎలా ఎంచుకోవాలో ఈ పాఠం వివరిస్తుంది.

పిన్ చేసిన [అప్‌స్ట్రీమ్ గేట్](../../.github/conformance/README.md) ఇప్పుడు
రెండు పాత్రలకూ పరీక్షలు నిర్వహిస్తుంది: సర్వర్‌కు అవసరమైన 37 సందర్భాలు, Python SDK క్లయింట్‌కు అవసరమైన 32
సందర్భాలు; వీటిలో నెగటివ్ కంట్రోల్స్, భద్రపరచిన వైర్ ఆధారాలు ఉంటాయి. విజయవంతమైన
బేస్‌లైన్‌ను పరిగణనలోకి తీసుకునే సర్వర్ జాబ్, తెలిసిన వైఫల్యాలను ఇప్పటికీ నివేదిస్తుంది; అది శుభ్రమైన
అనుగుణతా పరీక్షలో ఉత్తీర్ణత కాదు. క్లయింట్ గేట్‌కు వైఫల్యాల బేస్‌లైన్ లేదు, అలాగే దానిలో వివరించిన
లెగసీ-మాక్ మినహాయింపు జూలై నాటి వైర్ ఆధారం కాదు.

## అభ్యసన లక్ష్యాలు

ఈ పాఠం ముగిసే సమయానికి, మీరు చేయగలిగేవి:

- పరీక్షించడానికి ఉపయోగించే వివిధ విధానాలను వివరించడం.
- మీ కోడ్‌ను సమర్థవంతంగా పరీక్షించడానికి విభిన్న సాధనాలను ఉపయోగించడం.


## MCP సర్వర్లను పరీక్షించడం

మీ సర్వర్లను పరీక్షించడానికి, డీబగ్ చేయడానికి MCP సాధనాలను అందిస్తుంది:

- **MCP Inspector**: CLI సాధనంగా, దృశ్య సాధనంగా రెండింటిలా అమలు చేయగల కమాండ్-లైన్ సాధనం.
- **మాన్యువల్ పరీక్ష**: వెబ్ అభ్యర్థనలు పంపడానికి curl వంటి సాధనాన్ని ఉపయోగించవచ్చు; అయితే HTTP అభ్యర్థనలు పంపగల ఏ సాధనమైనా సరిపోతుంది.
- **యూనిట్ పరీక్ష**: సర్వర్, క్లయింట్ రెండింటి లక్షణాలను పరీక్షించడానికి మీకు నచ్చిన పరీక్షా ఫ్రేమ్‌వర్క్‌ను ఉపయోగించవచ్చు.

### MCP Inspector ఉపయోగించడం

Inspector, Node.jsతో నిర్మించబడింది. ఈ `npx` కమాండ్, ప్యాకేజీ ఇప్పటికే స్థానికంగా అందుబాటులో లేకపోతే దాన్ని డౌన్‌లోడ్ చేయగలదు; డౌన్‌లోడ్ చేసిన ప్యాకేజీని npm కాష్‌లో ఉంచవచ్చు.
నేను

ఈ [MCP Inspector](https://github.com/modelcontextprotocol/inspector) మీకు సహాయపడుతుంది:

- **సర్వర్ సామర్థ్యాలను కనుగొనండి**: అందుబాటులో ఉన్న వనరులు, సాధనాలు, ప్రాంప్ట్‌లను ఆటోమేటిక్‌గా గుర్తించండి
- **సాధనాల అమలును పరీక్షించండి**: విభిన్న పారామీటర్‌లను ప్రయత్నించి, ప్రతిస్పందనలను తక్షణమే చూడండి
- **సర్వర్ మెటాడేటాను వీక్షించండి**: సర్వర్ సమాచారం, స్కీమాలు, కాన్ఫిగరేషన్‌లను పరిశీలించండి

దీనిని నిర్మించండి: [TypeScriptతో రూపొందించిన మొదటి సర్వర్](../01-first-server/solution/typescript/README.md)
దాని డైరెక్టరీ నుంచి ఈ క్రింది కమాండ్‌ను అమలు చేయండి:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

ఈ కమాండ్, Inspectorను మరియు ఎంచుకున్న స్థానిక సర్వర్‌ను ప్రారంభిస్తుంది. చూపించిన
లింక్‌ను అనుసరించి వెబ్ ఇంటర్‌ఫేస్‌కు వెళ్లండి, ఆధునిక ప్రోటోకాల్ ఎరాను ఎంచుకుని,
సర్వర్ సాధనాలు, వనరులు, ప్రాంప్ట్‌లను పరిశీలించడానికి కనెక్ట్ అవ్వండి.

స్థానిక సర్వర్‌కు కనెక్ట్ చేయడానికి ముందు Inspector 0.10.2 ఎలా కనిపిస్తుందో ఈ క్రింది చిత్రం చూపిస్తుంది;
ప్రస్తుత ఇంటర్‌ఫేస్ భిన్నంగా ఉండవచ్చు.

![కనెక్ట్ కాని Node stdio సర్వర్‌తో ఉన్న పాత Inspector దృశ్యం.](../../../../translated_images/te/connect.141db0b2bd05f096.webp)

ఈ సాధనాన్ని CLI మోడ్‌లో కూడా అమలు చేయవచ్చు; అప్పుడు మీరు ఈ `--cli` అట్రిబ్యూట్‌ను జోడించాలి. సర్వర్‌లోని అన్ని సాధనాలను జాబితా చేసేలా ఈ సాధనాన్ని "CLI" మోడ్‌లో అమలు చేసిన ఉదాహరణ ఇక్కడ ఉంది:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

మీ npm రిజిస్ట్రీకి Inspector 2.18.0 దొరకకపోతే,
[సోర్స్-బిల్డ్ సూచనలను](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
CLI-మాత్రమే ప్రత్యామ్నాయంగా ఉపయోగించండి.

### మాన్యువల్ పరీక్ష

సర్వర్ సామర్థ్యాలను పరీక్షించడానికి Inspector సాధనాన్ని అమలు చేయడంతో పాటు, HTTPను ఉపయోగించగల క్లయింట్‌ను—ఉదాహరణకు curlను—అమలు చేయడం కూడా ఇదే తరహా విధానం.

ఆధునిక HTTP అభ్యర్థనలు ఒకదానికొకటి స్వతంత్రంగా ఉంటాయి. ప్రారంభ హ్యాండ్‌షేక్ లేదా
ప్రోటోకాల్ సెషన్ ID ఉండదు. ఈ [ప్రాథమిక ప్రామాణీకరణ కలిగిన TypeScript సర్వర్‌ను](../11-simple-auth/code/basic/typescript/README.md)
ఇక్కడ `http://127.0.0.1:8000/mcp`ప్రారంభించండి; రెండు షెల్‌లలోనూ స్థానికంగా రూపొందించిన `MCP_TOKEN` రహస్య విలువకు
దాన్ని సెట్ చేయండి. ఈ Bash ఉదాహరణ curlను ఉపయోగిస్తుంది; PowerShellలో,
ఉపయోగించండి `curl.exe` మరియు దానికి తగిన ఎన్విరాన్‌మెంట్ వేరియబుల్ సింటాక్స్‌ను వాడండి.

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

విజయవంతమైన వైర్ ఫలితాల్లో `resultType: "complete"`ఉంటుంది. డిస్కవరీ, జాబితాల్లో
వంటి కాష్ మెటాడేటా కూడా ఉంటాయి; `ttlMs` మరియు `cacheScope`ఉంటాయి. Inspector, SDK
సౌలభ్య పద్ధతులు ఈ ఫీల్డ్‌లను సాధారణీకరించి తొలగించవచ్చు: వైర్ కాంట్రాక్ట్‌ను
ధృవీకరించేటప్పుడు ముడి ప్రతిస్పందనలను పరిశీలించండి. మద్దతు లేని రివిజన్‌లకు ఎర్రర్
`-32022`వస్తుంది. ఆధారాలు లేనప్పుడు HTTP 401 వస్తుంది; తిరస్కరించిన Hosts, Originsకు
403 వస్తుంది. ఈ నమూనాలో ప్రత్యేకమైన GET స్ట్రీమ్‌ను అందించలేదు.

ఈ [ఆటోమేటెడ్ JS/TS ప్రోటోకాల్ సూట్‌ను](../tests/javascript/README.md) ఉపయోగించి, క్లౌడ్ ఆధారాలు లేకుండానే ఈ కాంట్రాక్ట్‌లను
పునరుత్పాదకంగా తనిఖీ చేయండి.

### యూనిట్ పరీక్ష

మీ సాధనాలు, వనరులు ఆశించిన విధంగా పనిచేస్తున్నాయో నిర్ధారించడానికి వాటికి యూనిట్ పరీక్షలను రూపొందించండి. పరీక్షా కోడ్‌కు ఒక ఉదాహరణ ఇక్కడ ఉంది.
పంచుకునే Python పరీక్షా అవసరాలను [ఇన్‌స్టాల్ చేసి,](../tests/python/README.md),
ఈ ఉదాహరణను `test_example.py`గా సేవ్ చేసి, అదే ఎన్విరాన్‌మెంట్‌లో అమలు చేయండి:

```sh
python -m pytest -q test_example.py
```

విజయవంతమైన రన్‌లో ఒక పరీక్ష నివేదించబడుతుంది.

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

ముందరి కోడ్ ఈ పనులు చేస్తుంది:

- ఫంక్షన్‌లుగా పరీక్షలను రూపొందించడానికి, assert స్టేట్‌మెంట్‌లను ఉపయోగించడానికి అనుమతించే pytest ఫ్రేమ్‌వర్క్‌ను ఉపయోగిస్తుంది.
- ఒక MCP సర్వర్‌ను `add` సాధనంతో రూపొందిస్తుంది.
- కొన్ని షరతులు నెరవేరాయో లేదో తనిఖీ చేయడానికి `assert` స్టేట్‌మెంట్‌ను ఉపయోగిస్తుంది.

మరిన్ని ఉదాహరణల కోసం, [Python SDKలోని list-పద్ధతి పరీక్షలను](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

చూడండి. పై ఫైల్‌ను ఉపయోగించి, సామర్థ్యాలు ఆశించిన విధంగా రూపొందుతున్నాయో నిర్ధారించడానికి మీ స్వంత సర్వర్‌ను పరీక్షించవచ్చు.

అన్ని ప్రధాన SDKలలో ఇలాంటి పరీక్షా విభాగాలు ఉంటాయి; కాబట్టి మీరు ఎంచుకున్న రన్‌టైమ్‌కు అనుగుణంగా వాటిని మార్చుకోవచ్చు.

### మూడు సాధనాలు, మూడు ప్రశ్నలు

ఒక సాధనంలో విజయవంతమైన ఫలితం వస్తే, అది మరో సాధనం అడిగే ప్రశ్నకు సమాధానం కాదు:

| ఆధారం | అది సమాధానమిచ్చే ప్రశ్న | అది నిరూపించనిది |
| --- | --- | --- |
| Inspector 2.18.0లో విజయవంతమైన కాల్ | ఈ క్లయింట్ ఈ సర్వర్‌ను చేరుకుని ఒకసారి ఫలితాన్ని పొందగలదా? | ఏ ప్రోటోకాల్ రివిజన్ అమలైంది, లేదా సర్వర్ చెల్లని ఇన్‌పుట్‌ను ఎలా నిర్వహిస్తుంది అనేది |
| ప్యాకేజీ పునరుద్ధరణ | పిన్ చేసిన SDK వెర్షన్ ఇన్‌స్టాల్ అయిందా? | కోడ్ ఆధునిక APIని ఉపయోగిస్తోందని లేదా చర్చించి నిర్ణయిస్తోందని `2026-07-28` |
| అప్‌స్ట్రీమ్ అనుగుణతా సందర్భంలో ఉత్తీర్ణత | పేర్కొన్న స్పెక్ అవసరాన్ని సర్వర్ తీరుస్తుందా? | మీ సాధనాలు సరిగ్గా ఉన్నాయని లేదా మీరు అమలు చేయని సందర్భాలు ఉత్తీర్ణమవుతాయని |

ఈ రిపాజిటరీ CIలో పిన్ చేసిన అప్‌స్ట్రీమ్ అనుగుణతా గేట్‌ను అమలు చేస్తుంది. ఈ
[అనుగుణతా గేట్ మార్గదర్శి](../../.github/conformance/README.md) ఖచ్చితమైన
ప్యాకేజీ వెర్షన్, కమిట్, సందర్భాలను పేర్కొంటుంది; అలాగే జాబ్ విఫలమయ్యేలా ఉద్దేశపూర్వకంగా తప్పుగా రూపొందించిన
సర్వర్‌ను కూడా కలిగి ఉంటుంది. మీ స్వంత CIకి దీన్ని నమూనాగా ఉపయోగించండి: సూట్‌ను పిన్ చేయండి, ఏ సందర్భాలు అమలయ్యాయో నమోదు చేయండి, ఒక నెగటివ్ ఫిక్చర్‌ను ఉంచండి.
మీ అవగాహనను తనిఖీ చేసుకోండి

## చెల్లని సాధన ఆర్గ్యుమెంట్‌ను ఎందుకు పరీక్షించాలి? చెల్లని ఇన్‌పుట్‌ను

విజయవంతమైన ఫలితంగా పొరబడకుండా, ఎర్రర్‌ను ఉత్పత్తి చేస్తుందో లేదో ఇది తనిఖీ చేస్తుంది.
సారాంశం

## ఇంటరాక్టివ్ పరిశీలన కోసం Inspectorను, వైర్ వివరాల కోసం ముడి HTTPను,

పునరావృత తనిఖీల కోసం ఆటోమేటెడ్ పరీక్షలను ఉపయోగించండి.
ఉదాహరణలు

## Java కాలిక్యులేటర్ 

- [.NET కాలిక్యులేటర్](../samples/java/calculator/README.md)
- [JavaScript కాలిక్యులేటర్](../samples/csharp/README.md)
- [TypeScript కాలిక్యులేటర్](../samples/javascript/README.md)
- [Python కాలిక్యులేటర్](../samples/typescript/README.md)
- [అదనపు వనరులు](../samples/python/README.md)

## Python SDK

- [తదుపరి ఏమిటి](https://github.com/modelcontextprotocol/python-sdk)

## తదుపరి:

- విస్తరణ [విస్తరణ](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->