# Pagsubok at pag-debug

Nilalayon ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Antas:** Katamtaman. **Tinatayang tagal:** 45–90 minuto, hindi kasama ang pagse-set up.
**Kinakailangan muna:** [Inspector](../13-mcp-inspector/README.md) at ang yugto ng seguridad
na inilalarawan sa [landas ng pagkatuto](../README.md#your-learning-path).

**Landas:**
[Nakaraan: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[Susunod: Deployment](../09-deployment/README.md).

Bago mo simulang subukan ang iyong MCP server, mahalagang maunawaan ang mga available na tool at pinakamahuhusay na kasanayan sa pag-debug. Tinitiyak ng epektibong pagsubok na gumagana ang server mo ayon sa inaasahan at tinutulungan ka nitong mabilis na matukoy at malutas ang mga problema. Inilalahad sa sumusunod na seksyon ang mga inirerekomendang paraan para mapatunayan ang iyong implementasyon ng MCP.

## Pangkalahatang-ideya

Tatalakayin sa araling ito kung paano pumili ng angkop na paraan ng pagsubok at ng pinakamabisang tool para rito.

Ang [naka-pin na upstream gate](../../.github/conformance/README.md) ay sumusubok na ngayon sa
parehong papel: 37 kinakailangang senaryo ng server at 32 kinakailangang senaryo ng client ng Python SDK
kasama ang mga negatibong kontrol at pinanatiling ebidensiya sa wire. Iniuulat pa rin ng
pumapasang server job na isinasaalang-alang ang baseline ang mga kilala nitong pagkabigo; hindi ito malinis na
pagsusuri ng pagsunod. Walang failure baseline ang client gate, at ang dokumentadong
eksepsiyon para sa legacy-mock ay hindi ebidensiya sa wire noong Hulyo.

## Mga Layunin sa Pagkatuto

Sa pagtatapos ng araling ito, magagawa mong:

- Ilarawan ang iba't ibang paraan ng pagsubok.
- Gumamit ng iba't ibang tool para mabisang subukan ang iyong code.


## Pagsubok sa mga MCP Server

Nagbibigay ang MCP ng mga tool para tulungan kang subukan at i-debug ang iyong mga server:

- **MCP Inspector**: Isang tool sa command line na maaaring patakbuhin bilang CLI tool o bilang biswal na tool.
- **Manu-manong pagsubok**: Maaari kang gumamit ng tool gaya ng curl para magpadala ng mga web request, pero puwede ang anumang tool na kayang gumamit ng HTTP.
- **Pagsubok ng unit**: Maaari mong gamitin ang gusto mong testing framework para subukan ang mga feature ng server at client.

### Paggamit ng MCP Inspector

Ginawa ang Inspector gamit ang Node.js. Ang `npx` command ay maaaring mag-download ng package
kung wala pa ito sa lokal; maaaring i-cache ng npm ang na-download na package.

Tinutulungan ka ng [MCP Inspector](https://github.com/modelcontextprotocol/inspector) na:

- **Tuklasin ang mga kakayahan ng server**: Awtomatikong tukuyin ang mga available na resource, tool, at prompt
- **Subukan ang pagpapatakbo ng tool**: Sumubok ng iba't ibang parameter at tingnan agad ang mga tugon
- **Tingnan ang metadata ng server**: Suriin ang impormasyon, schema, at configuration ng server

Buuin ang [unang TypeScript server](../01-first-server/solution/typescript/README.md)
at patakbuhin ang sumusunod na command mula sa direktoryo nito:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Sinisimulan ng command ang Inspector at ang napiling lokal na server. Sundan ang
ipinapakitang link papunta sa web interface, piliin ang modernong protocol era, at
kumonekta para siyasatin ang mga tool, resource, at prompt ng server.

Ipinapakita ng sumusunod na larawan ang Inspector 0.10.2 bago kumonekta sa isang lokal na server;
maaaring iba na ang kasalukuyang interface.

![Mas lumang Inspector na nagpapakita ng nakadiskonektang Node stdio server.](../../../../translated_images/tl/connect.141db0b2bd05f096.webp)

Maaari mo ring patakbuhin ang tool na ito sa CLI mode; kung gayon, idagdag ang `--cli` attribute. Narito ang halimbawa ng pagpapatakbo ng tool sa "CLI" mode para ilista ang lahat ng tool sa server:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Kung hindi mahanap ng iyong npm registry ang Inspector 2.18.0, gamitin ang
[mga tagubilin sa pagbuo mula sa source](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
para sa alternatibong CLI-only.

### Manu-manong Pagsubok

Bukod sa pagpapatakbo ng inspector tool para subukan ang mga kakayahan ng server, maaari ka ring gumamit ng client na kayang gumamit ng HTTP, gaya ng curl.

Hindi magkakaugnay ang mga modernong HTTP request. Walang initialization handshake o
protocol session ID. Simulan ang [pangunahing TypeScript server na may authentication](../11-simple-auth/code/basic/typescript/README.md)
sa `http://127.0.0.1:8000/mcp`, at itakda ang `MCP_TOKEN` sa isang lokal na binuong
secret sa dalawang shell. Ginagamit ng sumusunod na halimbawa sa Bash ang curl; sa PowerShell,
gamitin ang `curl.exe` at ang katumbas na syntax para sa mga environment variable.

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

Kabilang sa matagumpay na resulta sa wire ang `resultType: "complete"`. Mayroon ding metadata ng cache ang pagtuklas at mga listahan, gaya ng
at `ttlMs` . Maaaring alisin ng mga convenience method ng Inspector at SDK ang mga field na ito: `cacheScope`suriin ang mga raw response
kapag pinapatunayan ang wire contract. Nagbabalik ng error ang mga hindi sinusuportahang revision
. Kapag walang credential, ibinabalik ang HTTP 401; kapag tinanggihan ang Host at Origin,
`-32022`ibinabalik ang 403. Walang standalone GET stream na inilalantad ang sample.
Gamitin ang

automated JS [TS protocol suite/para](../tests/javascript/README.md) masubukan muli at pare-pareho ang mga contract na ito nang hindi nangangailangan ng cloud credential.
Pagsubok ng Unit

### Gumawa ng mga unit test para sa iyong mga tool at resource upang matiyak na gumagana ang mga ito ayon sa inaasahan. Narito ang ilang halimbawang code para sa pagsubok.

I-install ang
mga kinakailangan para sa shared Python test [i-save ang halimbawang ito bilang](../tests/python/README.md),
, at patakbuhin ito sa kaparehong environment: `test_example.py`Nag-uulat ang matagumpay na pagpapatakbo ng isang test.

```sh
python -m pytest -q test_example.py
```

Ginagawa ng naunang code ang sumusunod:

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

Ginagamit ang pytest framework, na nagbibigay-daan sa paggawa ng mga test bilang function at paggamit ng mga assert statement.

- Gumagawa ng MCP server na may
- tool. `add` Gumagamit ng
- statement para tiyaking natutupad ang ilang partikular na kundisyon. `assert` Para sa iba pang halimbawa, tingnan ang

mga test ng list-method ng Python SDK [Batay sa file sa itaas, maaari mong subukan ang sarili mong server para matiyak na nalilikha ang mga kakayahan ayon sa nararapat.](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

May magkakatulad na seksyon tungkol sa pagsubok ang lahat ng pangunahing SDK, kaya maaari mong iangkop ang mga ito sa runtime na pinili mo.

Tatlong tool, tatlong tanong

### Hindi sinasagot ng berdeng resulta mula sa isang tool ang tanong ng ibang tool:

Ebidensiya

| Tanong na sinasagot nito | Hindi nito pinatutunayan | Matagumpay na pagtawag sa Inspector 2.18.0 |
| --- | --- | --- |
| Nakakakonekta ba ang client na ito sa server at nakakakuha ng resulta kahit isang beses? | Aling protocol revision ang ginamit, o paano hinahawakan ng server ang maling input | Pag-restore ng package |
| Na-install ba ang naka-pin na bersyon ng SDK? | Na ginagamit ng code ang modernong API o nakikipagkasundo sa | Matagumpay na upstream conformance scenario `2026-07-28` |
| Natutugunan ba ng server ang isang pinangalanang kinakailangan ng spec? | Na tama ang mga tool mo, o pumapasa ang mga senaryong hindi mo pinatakbo | Nagpapatakbo ang repositoryong ito ng naka-pin na upstream conformance gate sa CI. Inililista ng |

gabay sa conformance gate
[ang eksaktong](../../.github/conformance/README.md) bersyon ng package, commit, at mga senaryo, at may kasama itong sadyang sirang
server na dapat magpabigo sa job. Gawin itong huwaran para sa sarili mong CI: i-pin ang
suite, itala kung aling mga senaryo ang pinatakbo, at magpanatili ng isang negatibong fixture.
Suriin ang iyong pagkaunawa

## Bakit susubukan ang di-wastong argumento ng tool? Tinitiyak nitong nagbubunga ng

error ang di-wastong input sa halip na mapagkamalang matagumpay na resulta.
Buod

## Gamitin ang Inspector para sa interaktibong paggalugad, raw HTTP para sa mga detalye sa wire, at

mga automated test para sa mga pagsusuring mauulit.
Mga Sample

## Java Calculator 

- [.NET Calculator](../samples/java/calculator/README.md)
- [JavaScript Calculator](../samples/csharp/README.md)
- [TypeScript Calculator](../samples/javascript/README.md)
- [Python Calculator](../samples/typescript/README.md)
- [Mga Karagdagang Mapagkukunan](../samples/python/README.md)

## Python SDK

- [Ano ang Susunod](https://github.com/modelcontextprotocol/python-sdk)

## Susunod:

- Deployment [Pag-deploy](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->