# Testavimas ir derinimas

Ši pamoka skirta [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Lygis:** Vidutinis. **Planuojama trukmė:** 45–90 minučių, neįskaitant parengimo.
**Būtina sąlyga:** [Inspector](../13-mcp-inspector/README.md) ir saugumo
etapo, aprašyto [mokymosi kelyje](../README.md#your-learning-path).

**Mokymosi kelias:**
[Ankstesnė: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[Kita: Diegimas](../09-deployment/README.md).

Prieš pradėdami testuoti MCP serverį, svarbu suprasti, kokie įrankiai ir geriausios derinimo praktikos yra prieinami. Veiksmingas testavimas užtikrina, kad serveris veiktų taip, kaip tikimasi, ir padeda greitai nustatyti bei išspręsti problemas. Toliau pateiktame skyriuje aprašomi rekomenduojami MCP realizacijos tikrinimo būdai.

## Apžvalga

Šioje pamokoje aptariama, kaip pasirinkti tinkamą testavimo metodą ir veiksmingiausią testavimo įrankį.

Šis [prisegtas pirminio kodo patikros etapas](../../.github/conformance/README.md) dabar tikrina
abu vaidmenis: 37 privalomus serverio scenarijus ir 32 privalomus Python SDK kliento
scenarijus, įskaitant neigiamus kontrolinius testus ir išsaugotus perdavimo duomenis. Sėkmingas
serverio darbas, atsižvelgiantis į pradinį nesėkmių sąrašą, vis tiek nurodo žinomas nesėkmes; tai nėra švarus
atitikties patikros rezultatas. Kliento patikra neturi pradinio nesėkmių sąrašo, o dokumentuota
išimtis dėl seno bandomojo objekto nėra liepos mėnesio perdavimo duomenų įrodymas.

## Mokymosi tikslai

Baigę šią pamoką galėsite:

- Apibūdinti įvairius testavimo metodus.
- Veiksmingai testuoti kodą naudojant įvairius įrankius.


## MCP serverių testavimas

MCP pateikia įrankių, skirtų serveriams testuoti ir derinti:

- **MCP Inspector**: Komandinės eilutės įrankis, kurį galima naudoti ir kaip CLI įrankį, ir kaip grafinį įrankį.
- **Rankinis testavimas**: Žiniatinklio užklausoms siųsti galite naudoti, pavyzdžiui, curl, tačiau tiks bet kuris HTTP užklausas galintis siųsti įrankis.
- **Vienetų testavimas**: Serverio ir kliento funkcijoms testuoti galite naudoti pasirinktą testavimo sistemą.

### MCP Inspector naudojimas

Inspector sukurtas naudojant Node.js. Komanda `npx` gali atsisiųsti paketą
jei jo dar nėra vietoje; npm gali išsaugoti atsisiųstą paketą podėlyje.

Įrankis [MCP Inspector](https://github.com/modelcontextprotocol/inspector) padeda:

- **Atrasti serverio galimybes**: Automatiškai aptikti prieinamus išteklius, įrankius ir raginimus
- **Išbandyti įrankio vykdymą**: Išbandyti skirtingus parametrus ir matyti atsakymus realiuoju laiku
- **Peržiūrėti serverio metaduomenis**: Išnagrinėti serverio informaciją, schemas ir konfigūracijas

Sukurkite [pirmąjį TypeScript serverį](../01-first-server/solution/typescript/README.md)
ir jo kataloge vykdykite šią komandą:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Komanda paleidžia Inspector ir pasirinktą vietinį serverį. Pasinaudokite
pateikta nuoroda, kad atidarytumėte žiniatinklio sąsają, pasirinkite šiuolaikinę protokolo versiją ir
prisijunkite, kad galėtumėte peržiūrėti serverio įrankius, išteklius ir raginimus.

Toliau pateiktame paveikslėlyje matyti Inspector 0.10.2 prieš prisijungiant prie vietinio serverio;
dabartinė sąsaja gali atrodyti kitaip.

![Ankstesnis Inspector langas, kuriame rodomas neprijungtas Node stdio serveris.](../../../../translated_images/lt/connect.141db0b2bd05f096.webp)

Šį įrankį taip pat galite vykdyti CLI režimu; tokiu atveju pridėkite `--cli` atributą. Štai pavyzdys, kaip įrankį vykdyti „CLI“ režimu, kad būtų išvardyti visi serverio įrankiai:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Jei jūsų npm registras neranda Inspector 2.18.0, vadovaukitės
[instrukcijomis, kaip sukurti iš šaltinio](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
ir naudoti tik CLI skirtą alternatyvą.

### Rankinis testavimas

Be Inspector įrankio naudojimo serverio galimybėms testuoti, galima pasitelkti panašų metodą – paleisti HTTP naudojantį klientą, pavyzdžiui, curl.

Šiuolaikinės HTTP užklausos yra nepriklausomos. Nėra inicializavimo pasikeitimo ar
protokolo seanso ID. Paleiskite [pagrindinį autentifikuojamą TypeScript serverį](../11-simple-auth/code/basic/typescript/README.md)
nustatydami `http://127.0.0.1:8000/mcp`ir `MCP_TOKEN` vietoje sugeneruotą
paslaptį abiejuose apvalkaluose. Toliau pateiktame Bash pavyzdyje naudojamas curl; PowerShell aplinkoje
naudokite `curl.exe` ir atitinkamą aplinkos kintamojo sintaksę.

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

Sėkminguose perdavimo rezultatuose yra `resultType: "complete"`. Aptikimo ir sąrašų atsakymuose
taip pat pateikiami podėlio metaduomenys, tokie kaip `ttlMs` ir `cacheScope`. Inspector ir SDK
patogiosios funkcijos gali pašalinti šiuos laukus: tikrindami perdavimo sutartį,
patikrinkite neapdorotus atsakymus. Nepalaikomos versijos grąžina klaidą
`-32022`. Trūkstant prisijungimo duomenų, grąžinamas HTTP 401; atmetus Host ir Origin
antraštes, grąžinamas 403. Pavyzdyje nėra atskiro GET srauto.

Naudokite [automatizuotą JS/TS protokolo testų rinkinį](../tests/javascript/README.md) šioms sutartims
pakartojamai tikrinti be debesijos prisijungimo duomenų.

### Vienetų testavimas

Sukurkite įrankių ir išteklių vienetų testus, kad įsitikintumėte, jog jie veikia taip, kaip tikimasi. Štai testavimo kodo pavyzdys.
Įdiekite [bendruosius Python testavimo reikalavimus](../tests/python/README.md),
išsaugokite šį pavyzdį kaip `test_example.py`ir paleiskite jį toje pačioje aplinkoje:

```sh
python -m pytest -q test_example.py
```

Sėkmingai paleidus pateikiamas vieno testo rezultatas.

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

Ankstesnis kodas atlieka šiuos veiksmus:

- Naudoja pytest sistemą, leidžiančią kurti testus kaip funkcijas ir naudoti assert sakinius.
- Sukuria MCP serverį su `add` įrankiu.
- Naudoja `assert` sakinį, kad patikrintų, ar tenkinamos tam tikros sąlygos.

Daugiau pavyzdžių rasite [Python SDK sąrašo metodų testuose](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

Turėdami pirmiau pateiktą failą, galite testuoti savo serverį ir įsitikinti, kad galimybės sukuriamos taip, kaip numatyta.

Visų pagrindinių SDK testavimo skyriai panašūs, todėl juos galite pritaikyti pasirinktai vykdymo aplinkai.

### Trys įrankiai, trys klausimai

Vieno įrankio pateiktas žalias rezultatas neatsako į kito įrankio klausimą:

| Įrodymai | Į kokį klausimą atsako | Ko neįrodo |
| --- | --- | --- |
| Sėkmingas iškvietimas naudojant Inspector 2.18.0 | Ar šis klientas gali prisijungti prie šio serverio ir vieną kartą gauti rezultatą? | Kokia protokolo versija buvo naudojama arba kaip serveris apdoroja neteisingus įvesties duomenis |
| Paketo atkūrimas | Ar nurodyta SDK versija įdiegta? | Kad kode naudojama šiuolaikinė API arba derinama `2026-07-28` |
| Sėkmingas pirminio kodo atitikties scenarijus | Ar serveris atitinka vieną konkretų specifikacijos reikalavimą? | Kad jūsų įrankiai veikia tinkamai arba kad sėkmingai praeis nevykdyti scenarijai |

Šioje saugykloje CI aplinkoje vykdomas prisegtas pirminio kodo atitikties patikros etapas. Vadove
[apie atitikties patikros etapą](../../.github/conformance/README.md) nurodoma tiksli
paketo versija, pakeitimo identifikatorius ir scenarijai; taip pat pateikiamas tyčia sugadintas
serveris, dėl kurio užduotis turi nepavykti. Pasinaudokite juo kaip savo CI pavyzdžiu: pririškite
testų rinkinį prie konkrečios versijos, užregistruokite vykdytus scenarijus ir palikite vieną neigiamą bandymo atvejį.

## Pasitikrinkite, ką išmokote

Kodėl reikia testuoti neteisingą įrankio argumentą? Taip patikrinama, ar dėl netinkamų įvesties duomenų pateikiama
klaida, o ne jie palaikomi sėkmingu rezultatu.

## Santrauka

Interaktyviam tyrinėjimui naudokite Inspector, perdavimo detalėms – neapdorotą HTTP, o
pakartojamoms patikroms – automatizuotus testus.

## Pavyzdžiai 

- [Java skaičiuotuvas](../samples/java/calculator/README.md)
- [.NET skaičiuotuvas](../samples/csharp/README.md)
- [JavaScript skaičiuotuvas](../samples/javascript/README.md)
- [TypeScript skaičiuotuvas](../samples/typescript/README.md)
- [Python skaičiuotuvas](../samples/python/README.md)

## Papildomi ištekliai

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## Kas toliau

- Kita: [Diegimas](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->