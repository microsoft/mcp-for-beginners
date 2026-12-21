# Testimine ja silumine

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tase:** Kesktase. **Eeldatav kestus:** 45–90 minutit, seadistamisele kuluvat aega arvestamata.
**Eeldus:** [Inspector](../13-mcp-inspector/README.md) ja turbe
etappi, mida kirjeldatakse [õpperajal](../README.md#your-learning-path).

**Õpperada:**
[Eelmine: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[Järgmine: juurutamine](../09-deployment/README.md).

Enne MCP-serveri testimist on oluline mõista silumiseks saadaolevaid tööriistu ja häid tavasid. Tõhus testimine tagab, et server käitub ootuspäraselt, ning aitab probleeme kiiresti tuvastada ja lahendada. Järgmises jaotises kirjeldatakse soovitatavaid viise MCP teostuse kontrollimiseks.

## Ülevaade

Selles õppetunnis käsitletakse sobiva testimisviisi ja kõige tõhusama testimistööriista valimist.

Ülesvoolu [fikseeritud lähtekoodiga vastavuskontroll](../../.github/conformance/README.md) kontrollib nüüd
mõlemat rolli: 37 kohustuslikku serveristsenaariumi ja 32 kohustuslikku Pythoni SDK kliendi
stsenaariumi, kasutades negatiivseid kontrolle ja säilitades traaditaseme tõendid. Läbitud
lähtebaasiga serveritöö annab endiselt teada teadaolevatest tõrgetest; see ei tähenda edukat
vastavuskontrolli. Kliendi kontrollil puudub tõrgete lähtebaas ning selle dokumenteeritud
pärand-mock’i erand ei ole juulikuu traaditaseme tõend.

## Õpieesmärgid

Selle õppetunni lõpuks oskad:

- Kirjeldada erinevaid testimisviise.
- Kasutada koodi tõhusaks testimiseks erinevaid tööriistu.


## MCP-serverite testimine

MCP pakub tööriistu serverite testimiseks ja silumiseks:

- **MCP Inspector**: Käsureatööriist, mida saab kasutada nii CLI-tööriista kui ka visuaalse tööriistana.
- **Käsitsi testimine**: Veebipäringute tegemiseks võid kasutada näiteks tööriista curl, kuid sobib iga tööriist, mis suudab HTTP-päringuid teha.
- **Ühiktestimine**: Serveri ja kliendi funktsioonide testimiseks saad kasutada endale sobivat testimisraamistikku.

### MCP Inspectori kasutamine

Inspector on loodud Node.js-iga. Käsk `npx` võib paketi alla laadida
juhul, kui see pole veel kohalikult saadaval; npm võib allalaaditud paketi vahemällu salvestada.

MCP [Inspector](https://github.com/modelcontextprotocol/inspector) aitab sul:

- **Serveri võimaluste avastamine**: Saadaolevate ressursside, tööriistade ja viipade automaatne tuvastamine
- **Tööriista käivitamise testimine**: Proovi erinevaid parameetreid ja vaata vastuseid reaalajas
- **Serveri metaandmete vaatamine**: Uuri serveri teavet, skeeme ja konfiguratsioone

Koosta [esimene TypeScripti server](../01-first-server/solution/typescript/README.md)
ja käivita selle kataloogis järgmine käsk:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Käsk käivitab Inspectori ja valitud kohaliku serveri. Ava
kuvatud link veebiliidesele, vali tänapäevane protokolliversioon ja
ühendu serveriga, et uurida selle tööriistu, ressursse ja viipasid.

Järgmisel pildil on Inspector 0.10.2 enne kohaliku serveriga ühenduse loomist;
praegune liides võib olla teistsugune.

![Varasem Inspectori versioon, milles on ühendamata Node’i stdio-server.](../../../../translated_images/et/connect.141db0b2bd05f096.webp)

Seda tööriista saab käivitada ka CLI-režiimis; sel juhul lisad `--cli` atribuudi. Järgmises näites käivitatakse tööriist „CLI”-režiimis, et loetleda kõik serveri tööriistad:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Kui sinu npm-i registrist ei leia Inspector 2.18.0 paketti, järgi
[lähtekoodist koostamise juhiseid](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
CLI-põhise alternatiivi kasutamiseks.

### Käsitsi testimine

Lisaks Inspectori käivitamisele serveri võimaluste testimiseks saab kasutada ka muud sarnast viisi: käivitada HTTP-d toetav klient, näiteks curl.

Tänapäevased HTTP-päringud on üksteisest sõltumatud. Puudub lähtestuskäepigistus ja
protokolliseansi ID. Käivita [lihtne autentimisega TypeScripti server](../11-simple-auth/code/basic/typescript/README.md)
pordil `http://127.0.0.1:8000/mcp`, määrates `MCP_TOKEN` mõlemas shellis kohalikult loodud
salaväärtuse. Järgmises Bashi näites kasutatakse curl-i; PowerShellis
kasuta `curl.exe` ja vastavat keskkonnamuutuja süntaksit.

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

Edukad traaditaseme vastused sisaldavad `resultType: "complete"`välja. Avastus- ja loendipäringud
sisaldavad ka vahemälu metaandmeid, näiteks `ttlMs` ja `cacheScope`. Inspectori ja SDK
mugavusmeetodid võivad need väljad eemaldada: traaditaseme lepingu
kontrollimisel uuri töötlemata vastuseid. Toetamata versioonide korral tagastatakse viga
`-32022`. Puuduvad mandaadid annavad HTTP 401; tagasilükatud Host- ja Origin-päised
annavad vastuseks 403. Näidis ei paku eraldiseisvat GET-voogu.

Kasuta [automatiseeritud JS-i/ja TS-i protokollikomplekti](../tests/javascript/README.md) nende lepingute
korduvaks kontrollimiseks ilma pilvemandaate kasutamata.

### Ühiktestimine

Loo oma tööriistade ja ressursside jaoks ühiktestid, et veenduda nende ootuspärases toimimises. Järgnevalt on toodud näide testimiskoodist.
Paigalda [ühised Pythoni testimisnõuded](../tests/python/README.md),
salvesta see näide failina `test_example.py`ja käivita see samas keskkonnas:

```sh
python -m pytest -q test_example.py
```

Edukalt läbitud käivituse tulemus on üks test.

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

Eelnev kood teeb järgmist:

- Kasutab pytesti raamistikku, mis võimaldab luua funktsioonidena teste ja kasutada assert-lauseid.
- Loob MCP-serveri, millel on `add` tööriist.
- Kasutab `assert` lauset, et kontrollida, kas teatud tingimused on täidetud.

Rohkem näiteid leiad [Pythoni SDK loendimeetodite testidest](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

Eeltoodud faili põhjal saad testida enda serverit, et veenduda võimaluste ootuspärases loomises.

Kõigi suuremate SDK-de dokumentatsioonis on sarnased testimisjaotised, mida saad kohandada enda valitud käituskeskkonna jaoks.

### Kolm tööriista, kolm küsimust

Ühe tööriista edukas tulemus ei anna vastust teise tööriista küsimusele:

| Tõend | Küsimus, millele see vastab | Mida see ei tõenda |
| --- | --- | --- |
| Edukas päring Inspector 2.18.0-ga | Kas see klient saab serveriga ühenduse ja saab ühe korra vastuse? | Milline protokolliversioon käivitati või kuidas server vigase sisendi korral toimib |
| Paketi taastamine | Kas fikseeritud SDK versioon installiti? | Et kood kasutab tänapäevast API-t või lepib kokku `2026-07-28` |
| Ülesvoolu vastavuskontrolli edukalt läbitud stsenaarium | Kas server vastab ühele nimetatud spetsifikatsiooninõudele? | Et sinu tööriistad on õiged või et käivitamata stsenaariumid läbivad kontrolli |

See hoidla käivitab CI-s fikseeritud lähtekoodiga ülesvoolu vastavuskontrolli. Juhend
[vastavuskontrolli kohta](../../.github/conformance/README.md) nimetab täpselt
paketi versiooni, sissekande ja stsenaariumid ning sisaldab tahtlikult vigast
serverit, mille tõttu töö peab nurjuma. Võta seda enda CI jaoks eeskujuks: fikseeri
testikomplekt, salvesta käivitatud stsenaariumid ja lisa üks negatiivne testjuht.

## Kontrolli arusaamist

Miks testida vigast tööriista argumenti? Nii kontrollid, et vigane sisend annab
vea, mitte ei paista eduka tulemusena.

## Kokkuvõte

Kasuta interaktiivseks uurimiseks Inspectorit, traaditaseme üksikasjade vaatamiseks toorest HTTP-d ja
korduvateks kontrollideks automatiseeritud teste.

## Näited 

- [Java kalkulaator](../samples/java/calculator/README.md)
- [.NET-i kalkulaator](../samples/csharp/README.md)
- [JavaScripti kalkulaator](../samples/javascript/README.md)
- [TypeScripti kalkulaator](../samples/typescript/README.md)
- [Pythoni kalkulaator](../samples/python/README.md)

## Lisaressursid

- [Pythoni SDK](https://github.com/modelcontextprotocol/python-sdk)

## Mis järgmiseks?

- Järgmine: [Juurutamine](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->