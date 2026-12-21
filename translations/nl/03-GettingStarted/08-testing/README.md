# Testen en fouten opsporen

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Gemiddeld. **Geschatte tijd:** 45–90 minuten, exclusief installatie.
**Vereiste voorkennis:** [Inspector](../13-mcp-inspector/README.md) en de beveiligings
fase die wordt beschreven in [het leertraject](../README.md#your-learning-path).

**Leertraject:**
[Vorige: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[Volgende: implementatie](../09-deployment/README.md).

Voordat je je MCP-server gaat testen, is het belangrijk om te weten welke tools en aanbevolen werkwijzen beschikbaar zijn om fouten op te sporen. Effectief testen zorgt ervoor dat je server zich gedraagt zoals verwacht en helpt je problemen snel te herkennen en op te lossen. In het volgende gedeelte worden aanbevolen methoden beschreven om je MCP-implementatie te valideren.

## Overzicht

In deze les leer je hoe je de juiste testmethode en de meest effectieve testtool kiest.

De [vastgepinde upstream-gate](../../.github/conformance/README.md) test nu
beide rollen: 37 verplichte serverscenario's en 32 verplichte scenario's voor de Python SDK-client
inclusief negatieve controles en bewaard wire-bewijs. Een geslaagde
servertaak die rekening houdt met de baseline, rapporteert nog steeds de bekende fouten; dit is geen geslaagde
conformiteitstest. De client-gate heeft geen foutenbaseline en de gedocumenteerde
uitzondering voor legacy-mocks is geen wire-bewijs van juli.

## Leerdoelen

Na afloop van deze les kun je:

- Verschillende testmethoden beschrijven.
- Verschillende tools gebruiken om je code effectief te testen.


## MCP-servers testen

MCP biedt tools om je servers te testen en fouten op te sporen:

- **MCP Inspector**: Een opdrachtregelprogramma dat zowel als CLI-tool als visuele tool kan worden uitgevoerd.
- **Handmatig testen**: Je kunt bijvoorbeeld curl gebruiken om webverzoeken uit te voeren, maar elke tool die HTTP ondersteunt is geschikt.
- **Unittests**: Je kunt het testframework van je voorkeur gebruiken om de functies van zowel de server als de client te testen.

### MCP Inspector gebruiken

Inspector is gebouwd met Node.js. De `npx` opdracht kan een pakket downloaden
als het nog niet lokaal beschikbaar is; npm kan het gedownloade pakket in de cache opslaan.

De [MCP Inspector](https://github.com/modelcontextprotocol/inspector) helpt je om:

- **Servermogelijkheden ontdekken**: Beschikbare resources, tools en prompts automatisch detecteren
- **Tooluitvoering testen**: Verschillende parameters uitproberen en reacties in realtime bekijken
- **Servermetadata bekijken**: Serverinformatie, schema's en configuraties bekijken

Bouw de [eerste TypeScript-server](../01-first-server/solution/typescript/README.md)
en voer de volgende opdracht uit vanuit de bijbehorende map:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

De opdracht start Inspector en de geselecteerde lokale server. Volg de
weergegeven link naar de webinterface, selecteer de moderne protocolperiode en
maak verbinding om de tools, resources en prompts van de server te inspecteren.

De volgende afbeelding toont Inspector 0.10.2 voordat er verbinding wordt gemaakt met een lokale server;
de huidige interface kan er anders uitzien.

![Eerdere versie van Inspector met een niet-verbonden Node-stdio-server.](../../../../translated_images/nl/connect.141db0b2bd05f096.webp)

Je kunt deze tool ook in de CLI-modus uitvoeren; voeg in dat geval het `--cli` attribuut toe. Hier is een voorbeeld van het uitvoeren van de tool in de 'CLI'-modus, waarin alle tools op de server worden weergegeven:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Als je npm-register Inspector 2.18.0 niet kan vinden, gebruik dan de
[instructies voor het bouwen vanaf de broncode](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
als alternatief dat alleen de CLI gebruikt.

### Handmatig testen

Naast het uitvoeren van de inspectortool om de servermogelijkheden te testen, kun je een vergelijkbare aanpak gebruiken: voer een client uit die HTTP ondersteunt, zoals curl.

Moderne HTTP-verzoeken staan op zichzelf. Er is geen initialisatiehandshake of
protocolsessie-ID. Start de [basale, geauthenticeerde TypeScript-server](../11-simple-auth/code/basic/typescript/README.md)
op `http://127.0.0.1:8000/mcp`, en stel `MCP_TOKEN` in op een lokaal gegenereerd
geheim in beide shells. In het volgende Bash-voorbeeld wordt curl gebruikt; gebruik in PowerShell
en de bijbehorende syntaxis voor omgevingsvariabelen. `curl.exe` De wire-resultaten bij succes bevatten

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

. Ontdekking en lijsten `resultType: "complete"`bevatten ook cachemetadata, zoals
en `ttlMs` . Inspector en de SDK `cacheScope`kunnen deze velden met hun gemaksmethoden normaliseren en verwijderen: inspecteer de onbewerkte reacties
wanneer je het wire-contract valideert. Niet-ondersteunde revisies leveren de fout
op. Ontbrekende referenties leiden tot HTTP 401; geweigerde Hosts en Origins
`-32022`leiden tot 403. Het voorbeeld biedt geen afzonderlijke GET-stream.
Gebruik de

geautomatiseerde protocoltestsuite voor JS [en TS/om](../tests/javascript/README.md) deze contracten reproduceerbaar te controleren zonder cloudreferenties.
Unittests

### Maak unittests voor je tools en resources om te controleren of ze werken zoals verwacht. Hier volgt een voorbeeld van testcode.

Installeer de
gedeelde testvereisten voor Python [sla dit voorbeeld op als](../tests/python/README.md),
en voer het uit in dezelfde omgeving: `test_example.py`Een geslaagde uitvoering rapporteert één test.

```sh
python -m pytest -q test_example.py
```

De voorgaande code doet het volgende:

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

Gebruikt het pytest-framework, waarmee je tests als functies kunt maken en assert-instructies kunt gebruiken.

- Maakt een MCP-server met een
- tool. `add` Gebruikt de
- instructie om te controleren of aan bepaalde voorwaarden is voldaan. `assert` Bekijk voor meer voorbeelden de

tests voor lijstmethoden in de Python SDK [Met het bovenstaande bestand kun je je eigen server testen om te controleren of de mogelijkheden worden aangemaakt zoals bedoeld.](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

Alle belangrijke SDK's hebben vergelijkbare testgedeelten, zodat je die kunt aanpassen aan de runtime van je keuze.

Drie tools, drie vragen

### Een groen resultaat van één tool beantwoordt niet de vraag van een andere tool:

Bewijs

| Welke vraag het beantwoordt | Wat het niet bewijst | Een geslaagde aanroep in Inspector 2.18.0 |
| --- | --- | --- |
| Kan deze client deze server bereiken en één keer een resultaat ophalen? | Welke protocolrevisie is gebruikt, of hoe de server omgaat met ongeldige invoer | Een pakket herstellen |
| Is de vastgepinde SDK-versie geïnstalleerd? | Dat de code de moderne API gebruikt of onderhandelt | Een geslaagd upstream-conformiteitsscenario `2026-07-28` |
| Voldoet de server aan één specifieke eis uit de specificatie? | Dat je tools correct zijn, of dat niet-uitgevoerde scenario's slagen | Deze repository voert in CI een vastgepinde upstream-conformiteitsgate uit. De |

handleiding voor de conformiteitsgate
[vermeldt de exacte](../../.github/conformance/README.md) pakketversie, commit en scenario's, en bevat een opzettelijk defecte
server die ervoor moet zorgen dat de taak mislukt. Gebruik dit als voorbeeld voor je eigen CI: pin de
testsuite, registreer welke scenario's zijn uitgevoerd en bewaar één negatieve fixture.
Test je kennis

## Waarom test je een ongeldig toolargument? Hiermee controleer je of ongeldige invoer een

fout oplevert in plaats van ten onrechte als een geslaagd resultaat te worden beschouwd.
Samenvatting

## Gebruik Inspector voor interactieve verkenning, onbewerkte HTTP voor wire-details en

geautomatiseerde tests voor herhaalbare controles.
Voorbeelden

## Java-calculator 

- [.NET-calculator](../samples/java/calculator/README.md)
- [JavaScript-calculator](../samples/csharp/README.md)
- [TypeScript-calculator](../samples/javascript/README.md)
- [Python-calculator](../samples/typescript/README.md)
- [Aanvullende bronnen](../samples/python/README.md)

## Python SDK

- [Wat nu?](https://github.com/modelcontextprotocol/python-sdk)

## Volgende:

- Implementatie [Implementatie](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->