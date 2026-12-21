# Testning och felsökning

Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Medelnivå. **Beräknad tid:** 45–90 minuter, exklusive installation.
**Förkunskaper:** [Inspector](../13-mcp-inspector/README.md) och säkerhetssteget
som beskrivs i [lärvägen](../README.md#your-learning-path).

**Lärstig:**
[Föregående: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[Nästa: distribution](../09-deployment/README.md).

Innan du börjar testa din MCP-server är det viktigt att förstå vilka verktyg som finns tillgängliga och vilka metoder som är bäst för felsökning. Effektiv testning säkerställer att servern beter sig som förväntat och hjälper dig att snabbt identifiera och lösa problem. I följande avsnitt beskrivs rekommenderade metoder för att validera din MCP-implementering.

## Översikt

I den här lektionen går vi igenom hur du väljer rätt testmetod och det mest effektiva testverktyget.

Den [fastlåsta uppströmsgrinden](../../.github/conformance/README.md) testar nu
båda rollerna: 37 obligatoriska serverscenarier och 32 obligatoriska klientscenarier för Python SDK
med negativa kontroller och bevarade trådbevis. Ett godkänt
serverjobb som tar hänsyn till baslinjen rapporterar fortfarande sina kända fel; det är inte ett rent
överensstämmelsetest. Klientgrinden har ingen felbaslinje, och dess dokumenterade
undantag för äldre mockar är inte trådbevis från juli.

## Lärandemål

När lektionen är slut kan du:

- Beskriva olika testmetoder.
- Använda olika verktyg för att testa koden effektivt.


## Testa MCP-servrar

MCP tillhandahåller verktyg som hjälper dig att testa och felsöka dina servrar:

- **MCP Inspector**: Ett kommandoradsverktyg som kan köras både som CLI-verktyg och som visuellt verktyg.
- **Manuell testning**: Du kan använda ett verktyg som curl för att skicka webbförfrågningar, men alla verktyg som kan hantera HTTP fungerar.
- **Enhetstestning**: Du kan använda det testramverk du föredrar för att testa funktionerna hos både servern och klienten.

### Använda MCP Inspector

Inspector är byggt med Node.js. Kommandot `npx` kan hämta ett paket
om det inte redan finns lokalt; npm kan cachelagra det hämtade paketet.

Med [MCP Inspector](https://github.com/modelcontextprotocol/inspector) kan du:

- **Identifiera serverfunktioner**: Automatiskt hitta tillgängliga resurser, verktyg och promptar
- **Testa verktygskörning**: Prova olika parametrar och se svar i realtid
- **Visa servermetadata**: Granska serverinformation, scheman och konfigurationer

Skapa den [första TypeScript-servern](../01-first-server/solution/typescript/README.md)
och kör följande kommando från dess katalog:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Kommandot startar Inspector och den valda lokala servern. Följ den
visade länken till webbgränssnittet, välj den moderna protokollperioden och
anslut för att granska serverns verktyg, resurser och promptar.

Bilden nedan visar Inspector 0.10.2 innan en lokal server ansluts;
det aktuella gränssnittet kan se annorlunda ut.

![Äldre Inspector som visar en frånkopplad Node-stdio-server.](../../../../translated_images/sv/connect.141db0b2bd05f096.webp)

Du kan också köra verktyget i CLI-läge. Då lägger du till `--cli` attributet. Här är ett exempel på hur verktyget körs i CLI-läge för att visa alla verktyg på servern:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Om ditt npm-register inte hittar Inspector 2.18.0 använder du
[instruktionerna för att bygga från källkod](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
som ett CLI-alternativ.

### Manuell testning

Förutom att köra Inspector för att testa serverfunktioner kan du använda ett liknande tillvägagångssätt och köra en klient som kan använda HTTP, till exempel curl.

Moderna HTTP-förfrågningar är oberoende. Det finns ingen initieringshandskakning eller
protokollsessions-ID. Starta den [grundläggande autentiserade TypeScript-servern](../11-simple-auth/code/basic/typescript/README.md)
med `http://127.0.0.1:8000/mcp`, och ange `MCP_TOKEN` en lokalt genererad
hemlighet i båda skalen. Bash-exemplet nedan använder curl; i PowerShell
använder du `curl.exe` och motsvarande syntax för miljövariabler.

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

Lyckade trådresultat innehåller `resultType: "complete"`. Identifiering och listor
innehåller också cachemetadata, till exempel `ttlMs` och `cacheScope`. Bekvämlighetsmetoder i Inspector och SDK
kan normalisera bort dessa fält: granska råsvaren
när du validerar trådkontraktet. Revideringar som inte stöds ger felet
`-32022`. Saknade autentiseringsuppgifter ger HTTP 401; avvisade Hosts och Origins
ger 403. Exemplet tillhandahåller ingen fristående GET-ström.

Använd [den automatiserade JS-/TS-protokollsviten](../tests/javascript/README.md) för att
kontrollera dessa kontrakt på ett reproducerbart sätt utan molnautentiseringsuppgifter.

### Enhetstestning

Skapa enhetstester för dina verktyg och resurser för att säkerställa att de fungerar som förväntat. Här är ett exempel på testkod.
Installera de [gemensamma testkraven för Python](../tests/python/README.md),
spara det här exemplet som `test_example.py`och kör det i samma miljö:

```sh
python -m pytest -q test_example.py
```

En godkänd körning rapporterar ett test.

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

Koden ovan gör följande:

- Använder testramverket pytest, som låter dig skapa tester som funktioner och använda assert-satser.
- Skapar en MCP-server med ett `add` verktyg.
- Använder `assert` satsen för att kontrollera att vissa villkor är uppfyllda.

Fler exempel finns i [Python SDK-tester för listmetoder](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

Med filen ovan kan du testa din egen server och säkerställa att funktionerna skapas som de ska.

Alla större SDK:er har liknande avsnitt om testning, så du kan anpassa dig till den körmiljö du valt.

### Tre verktyg, tre frågor

Ett godkänt resultat från ett verktyg besvarar inte frågan från ett annat verktyg:

| Bevis | Vilken fråga besvarar det? | Vad bevisar det inte? |
| --- | --- | --- |
| Ett lyckat anrop i Inspector 2.18.0 | Kan den här klienten nå servern och få ett resultat en gång? | Vilken protokollrevision kördes, eller hur servern hanterar felaktiga indata |
| En paketåterställning | Installerades den fastlåsta SDK-versionen? | Att koden använder det moderna API:et eller förhandlar om `2026-07-28` |
| Ett godkänt uppströmskonformitetsscenario | Uppfyller servern ett namngivet krav i specifikationen? | Att dina verktyg är korrekta eller att scenarier du inte körde skulle godkännas |

Det här arkivet kör en fastlåst uppströms konformitetsgrind i CI. Guiden för
[konformitetsgrinden](../../.github/conformance/README.md) anger exakt
paketversion, commit och scenarier samt innehåller en avsiktligt trasig
server som måste få jobbet att misslyckas. Använd den som modell för din egen CI: lås fast
sviten, dokumentera vilka scenarier som kördes och behåll ett negativt testobjekt.

## Kontrollera din förståelse

Varför testa ett ogiltigt verktygsargument? Det kontrollerar att ogiltiga indata ger ett
fel i stället för att misstas för ett lyckat resultat.

## Sammanfattning

Använd Inspector för interaktiv utforskning, rå HTTP för tråddetaljer och
automatiserade tester för repeterbara kontroller.

## Exempel 

- [Java-kalkylator](../samples/java/calculator/README.md)
- [.NET-kalkylator](../samples/csharp/README.md)
- [JavaScript-kalkylator](../samples/javascript/README.md)
- [TypeScript-kalkylator](../samples/typescript/README.md)
- [Python-kalkylator](../samples/python/README.md)

## Ytterligare resurser

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## Vad händer härnäst?

- Nästa: [distribution](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->