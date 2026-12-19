# Kupima na kutatua hitilafu

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Kiwango:** Cha kati. **Makadirio ya muda wa kupanga:** Dakika 45–90, bila kujumuisha usanidi.
**Sharti la awali:** [Inspector](../13-mcp-inspector/README.md) na hatua ya usalama
iliyoelezwa katika [njia ya kujifunza](../README.md#your-learning-path).

**Mfuatano wa masomo:**
[Iliyotangulia: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[Inayofuata: Usambazaji](../09-deployment/README.md).

Kabla ya kuanza kupima seva yako ya MCP, ni muhimu kuelewa zana zinazopatikana na mbinu bora za kutatua hitilafu. Upimaji unaofaa huhakikisha seva yako inafanya kazi inavyotarajiwa na hukusaidia kutambua na kutatua matatizo kwa haraka. Sehemu ifuatayo inaeleza mbinu zinazopendekezwa za kuthibitisha utekelezaji wako wa MCP.

## Muhtasari

Somo hili linaeleza jinsi ya kuchagua mbinu sahihi ya upimaji na zana bora zaidi ya kupima.

Lango la [upstream lililobandikwa](../../.github/conformance/README.md) sasa hupima
majukumu yote mawili: hali 37 zinazohitajika za seva na hali 32 zinazohitajika za mteja wa Python SDK,
pamoja na vidhibiti hasi na ushahidi wa mawasiliano uliorekodiwa. Kazi ya seva inayopitisha
jaribio na inayozingatia msingi bado huripoti hitilafu zake zinazojulikana; si
upitishaji safi wa ulinganifu. Lango la mteja halina msingi wa hitilafu, na hali yake ya kipekee ya
mock ya urithi iliyoandikwa si ushahidi wa mawasiliano wa Julai.

## Malengo ya Kujifunza

Mwisho wa somo hili, utaweza:

- Kueleza mbinu mbalimbali za upimaji.
- Kutumia zana mbalimbali kupima msimbo wako kwa ufanisi.


## Kupima Seva za MCP

MCP hutoa zana za kukusaidia kupima na kutatua hitilafu za seva zako:

- **MCP Inspector**: Zana ya mstari wa amri inayoweza kutumika kama zana ya CLI na pia kama zana ya kuona.
- **Upimaji wa mikono**: Unaweza kutumia zana kama curl kutuma maombi ya wavuti, lakini zana yoyote inayoweza kutumia HTTP itafaa.
- **Upimaji wa vitengo**: Unaweza kutumia mfumo wowote wa upimaji unaopendelea kupima vipengele vya seva na mteja.

### Kutumia MCP Inspector

Inspector imejengwa kwa kutumia Node.js. Amri ya `npx` inaweza kupakua kifurushi
ikiwa hakipatikani tayari kwenye kompyuta yako; npm inaweza kuhifadhi kifurushi kilichopakuliwa kwenye akiba.

MCP Inspector [MCP Inspector](https://github.com/modelcontextprotocol/inspector) hukusaidia:

- **Kugundua Uwezo wa Seva**: Kutambua kiotomatiki rasilimali, zana na vidokezo vinavyopatikana
- **Kujaribu Utekelezaji wa Zana**: Kujaribu vigezo tofauti na kuona majibu kwa wakati halisi
- **Kuangalia Metadata ya Seva**: Kuchunguza maelezo, miundo ya data na usanidi wa seva

Unda [seva ya kwanza ya TypeScript](../01-first-server/solution/typescript/README.md)
na utekeleze amri ifuatayo kutoka kwenye saraka yake:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Amri hii huanzisha Inspector na seva ya ndani iliyochaguliwa. Fuata
kiungo kinachoonyeshwa ili kufungua kiolesura cha wavuti, chagua enzi ya itifaki ya kisasa, kisha
unganisha ili kukagua zana, rasilimali na vidokezo vya seva.

Picha ifuatayo inaonyesha Inspector 0.10.2 kabla ya kuunganisha seva ya ndani;
kiolesura cha sasa kinaweza kutofautiana.

![Toleo la awali la Inspector likionyesha seva ya Node stdio ambayo haijaunganishwa.](../../../../translated_images/sw/connect.141db0b2bd05f096.webp)

Unaweza pia kutumia zana hii katika hali ya CLI; katika hali hiyo, ongeza `--cli` atributi. Huu hapa ni mfano wa kutumia zana katika hali ya "CLI" ili kuorodhesha zana zote kwenye seva:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Ikiwa sajili yako ya npm haiwezi kupata Inspector 2.18.0, tumia
[maelekezo ya kujenga kutoka kwenye msimbo chanzo](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
kwa njia mbadala ya CLI pekee.

### Upimaji wa Mikono

Mbali na kutumia zana ya Inspector kupima uwezo wa seva, mbinu nyingine inayofanana ni kutumia mteja anayeweza kutumia HTTP, kama vile curl.

Maombi ya kisasa ya HTTP hujitegemea. Hakuna mazungumzo ya kuanzisha muunganisho wala
kitambulisho cha kipindi cha itifaki. Anzisha seva ya TypeScript yenye uthibitishaji wa [msingi](../11-simple-auth/code/basic/typescript/README.md)
kwa `http://127.0.0.1:8000/mcp`, ukiweka `MCP_TOKEN` siri iliyozalishwa ndani ya kompyuta
katika ganda zote mbili. Mfano ufuatao wa Bash unatumia curl; katika PowerShell,
tumia `curl.exe` na sintaksia inayolingana ya kigezo cha mazingira.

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

Majibu ya mawasiliano yaliyofaulu huwa na `resultType: "complete"`. Ugunduzi na orodha
pia huwa na metadata ya akiba kama vile `ttlMs` na `cacheScope`. Mbinu za urahisishaji za Inspector na SDK
zinaweza kuondoa sehemu hizi: kagua majibu ghafi unapothibitisha mkataba wa mawasiliano. Matoleo ya itifaki yasiyotumika hurejesha hitilafu
. Kukosekana kwa vitambulisho vya kuingia hurudisha HTTP 401; Hosts na Origins zilizokataliwa
`-32022`hurejesha 403. Mfano huu hautoi mtiririko wa GET wa kujitegemea.
Tumia

Tumia [JS/TS](../tests/javascript/README.md) ili
kuangalia mikataba hii kwa njia inayoweza kurudiwa bila kutumia vitambulisho vya kuingia vya wingu.

### Upimaji wa Vitengo

Unda majaribio ya vitengo kwa zana na rasilimali zako ili kuhakikisha zinafanya kazi inavyotarajiwa. Huu hapa ni mfano wa msimbo wa upimaji.
Sakinisha mahitaji ya [upimaji wa Python yaliyoshirikiwa](../tests/python/README.md),
hifadhi mfano huu kama `test_example.py`, kisha uendeshe katika mazingira hayo hayo:

```sh
python -m pytest -q test_example.py
```

Jaribio likifaulu, matokeo yatakuwa jaribio moja.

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

Msimbo uliotangulia hufanya yafuatayo:

- Hutumia mfumo wa pytest unaokuwezesha kuunda majaribio kama vitendaji na kutumia kauli za assert.
- Huunda seva ya MCP yenye zana ya `add` .
- Hutumia kauli ya `assert` kuhakiki kwamba masharti fulani yametimizwa.

Kwa mifano zaidi, tazama [majaribio ya mbinu za orodha za Python SDK](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

Kwa kutumia faili iliyo hapo juu, unaweza kupima seva yako ili kuhakikisha uwezo wake unaundwa inavyopaswa.

SDK zote kuu zina sehemu zinazofanana za upimaji, kwa hivyo unaweza kurekebisha maelekezo kulingana na mazingira ya utekelezaji uliyochagua.

### Zana tatu, maswali matatu

Matokeo mazuri kutoka kwa zana moja hayajibu swali la zana nyingine:

| Ushahidi | Swali linalojibiwa | Usichoweza kuthibitisha |
| --- | --- | --- |
| Simu iliyofaulu katika Inspector 2.18.0 | Je, mteja huyu anaweza kufikia seva hii na kupata matokeo mara moja? | Ni toleo gani la itifaki lililotumika, au jinsi seva inavyoshughulikia ingizo lisilo sahihi |
| Kurejesha vifurushi | Je, toleo la SDK lililobandikwa limesakinishwa? | Kwamba msimbo unatumia API ya kisasa au unajadili `2026-07-28` |
| Hali ya ulinganifu ya upstream iliyofaulu | Je, seva inatimiza sharti moja lililotajwa la spec? | Kwamba zana zako ni sahihi, au kwamba hali ambazo hukujaribu zitafaulu |

Hifadhi hii ya msimbo hutekeleza lango la ulinganifu la upstream lililobandikwa katika CI. Mwongozo wa
[lango la ulinganifu](../../.github/conformance/README.md) unataja toleo halisi la
kifurushi, commit na hali, na unajumuisha seva iliyoharibiwa kimakusudi
ambayo lazima isababishe kazi kushindwa. Itumie kama kielelezo cha CI yako: bandika
suite, rekodi hali zilizotekelezwa, na uhifadhi kifaa kimoja cha majaribio hasi.

## Hakiki uelewa wako

Kwa nini ujaribu hoja batili ya zana? Hii hukagua kwamba ingizo batili husababisha
hitilafu badala ya kuchukuliwa kimakosa kuwa matokeo yaliyofaulu.

## Muhtasari

Tumia Inspector kwa uchunguzi shirikishi, HTTP ghafi kwa maelezo ya mawasiliano, na
majaribio ya kiotomatiki kwa ukaguzi unaoweza kurudiwa.

## Mifano 

- [Kikokotoo cha Java](../samples/java/calculator/README.md)
- [Kikokotoo cha .NET](../samples/csharp/README.md)
- [Kikokotoo cha JavaScript](../samples/javascript/README.md)
- [Kikokotoo cha TypeScript](../samples/typescript/README.md)
- [Kikokotoo cha Python](../samples/python/README.md)

## Nyenzo za Ziada

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## Nini Kinachofuata

- Inayofuata: [Usambazaji](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->