# Testing og feilsøking

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Middels. **Estimert tidsbruk:** 45–90 minutter, oppsett ikke medregnet.
**Forutsetning:** [Inspector](../13-mcp-inspector/README.md) og sikkerhets
fasen beskrevet i [læringsløpet](../README.md#your-learning-path).

**Læringsløp:**
[Forrige: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[Neste: Utrulling](../09-deployment/README.md).

Før du begynner å teste MCP-serveren din, er det viktig å forstå hvilke verktøy som finnes, og beste praksis for feilsøking. Effektiv testing sikrer at serveren oppfører seg som forventet, og hjelper deg med å finne og løse problemer raskt. I det følgende beskrives anbefalte metoder for å validere MCP-implementeringen din.

## Oversikt

Denne leksjonen handler om hvordan du velger riktig testmetode og det mest effektive testverktøyet.

Den [fastlåste oppstrømsporten](../../.github/conformance/README.md) tester nå
begge rollene: 37 obligatoriske serverscenarioer og 32 obligatoriske klientscenarioer for Python SDK
med negative kontroller og lagret dokumentasjon av ledningsprotokollen. En bestått
serverjobb som tar utgangspunkt i en baseline, rapporterer fortsatt de kjente feilene; den er ikke en ren
samsvarstest. Klientporten har ingen feilbaseline, og det dokumenterte unntaket for
legacy-mock er ikke dokumentasjon av ledningsprotokollen fra juli.

## Læringsmål

Når du er ferdig med denne leksjonen, skal du kunne:

- Beskrive ulike testmetoder.
- Bruke forskjellige verktøy til å teste koden effektivt.


## Testing av MCP-servere

MCP tilbyr verktøy som hjelper deg med å teste og feilsøke serverne dine:

- **MCP Inspector**: Et kommandolinjeverktøy som kan kjøres både som et CLI-verktøy og som et visuelt verktøy.
- **Manuell testing**: Du kan bruke et verktøy som curl til å sende webforespørsler, men alle verktøy som kan håndtere HTTP, fungerer.
- **Enhetstesting**: Du kan bruke det foretrukne testrammeverket ditt til å teste funksjonene til både serveren og klienten.

### Bruke MCP Inspector

Inspector er bygget med Node.js. Kommandoen `npx` kan laste ned en pakke
hvis den ikke allerede er tilgjengelig lokalt; npm kan mellomlagre den nedlastede pakken.

MCP [Inspector](https://github.com/modelcontextprotocol/inspector) hjelper deg med å:

- **Oppdage serverfunksjoner**: Oppdage automatisk tilgjengelige ressurser, verktøy og ledetekster
- **Teste verktøykjøring**: Prøve ulike parametere og se svar i sanntid
- **Vise servermetadata**: Undersøke serverinformasjon, skjemaer og konfigurasjoner

Bygg [den første TypeScript-serveren](../01-first-server/solution/typescript/README.md)
og kjør følgende kommando fra katalogen dens:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Kommandoen starter Inspector og den valgte lokale serveren. Følg
lenken som vises, til webgrensesnittet, velg den moderne protokollperioden, og
koble til for å undersøke serverens verktøy, ressurser og ledetekster.

Bildet nedenfor viser Inspector 0.10.2 før tilkobling til en lokal server;
det nåværende grensesnittet kan være annerledes.

![Tidligere Inspector som viser en frakoblet Node stdio-server.](../../../../translated_images/no/connect.141db0b2bd05f096.webp)

Du kan også kjøre dette verktøyet i CLI-modus. Da legger du til `--cli` attributtet. Her er et eksempel på å kjøre verktøyet i «CLI»-modus, som viser alle verktøyene på serveren:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Hvis npm-registeret ditt ikke finner Inspector 2.18.0, kan du bruke
[instruksjonene for å bygge fra kildekoden](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
som et alternativ med bare CLI.

### Manuell testing

I tillegg til å bruke Inspector-verktøyet til å teste serverfunksjoner, kan du også kjøre en klient som støtter HTTP, for eksempel curl.

Moderne HTTP-forespørsler er uavhengige. Det finnes ingen initieringshåndtrykk eller
protokolløkt-ID. Start den [grunnleggende TypeScript-serveren med autentisering](../11-simple-auth/code/basic/typescript/README.md)
med `http://127.0.0.1:8000/mcp`, og angi `MCP_TOKEN` en lokalt generert
hemmelighet i begge skallene. Bash-eksemplet nedenfor bruker curl; i PowerShell
bruker du `curl.exe` og tilsvarende syntaks for miljøvariabler.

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

Vellykkede resultater på ledningsnivå inneholder `resultType: "complete"`. Oppdagelse og lister
inneholder også hurtigbuffermetadata, for eksempel `ttlMs` og `cacheScope`. Inspector og SDK-ens
praktiske metoder kan normalisere bort disse feltene: undersøk råsvar
når du validerer ledningskontrakten. Ikke-støttede revisjoner gir feilmeldingen
`-32022`. Manglende legitimasjon gir HTTP 401; avviste Hosts og Origins
gir 403. Eksemplet viser ikke en frittstående GET-strøm.

Bruk [den automatiserte JS/TS-protokollpakken](../tests/javascript/README.md) for å
kontrollere disse kontraktene på en reproduserbar måte uten skylegitimasjon.

### Enhetstesting

Opprett enhetstester for verktøyene og ressursene dine for å sikre at de fungerer som forventet. Her er et eksempel på testkode.
Installer de [delte testavhengighetene for Python](../tests/python/README.md),
lagre dette eksemplet som `test_example.py`, og kjør det i samme miljø:

```sh
python -m pytest -q test_example.py
```

En vellykket kjøring rapporterer én test.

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

Koden ovenfor gjør følgende:

- Bruker pytest-rammeverket, som lar deg opprette tester som funksjoner og bruke assert-setninger.
- Oppretter en MCP-server med et `add` verktøy.
- Bruker en `assert` setning til å kontrollere at bestemte betingelser er oppfylt.

Du finner flere eksempler i [testene av listemetodene i Python SDK](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

Med filen ovenfor kan du teste din egen server for å sikre at funksjonene opprettes som de skal.

Alle større SDK-er har tilsvarende avsnitt om testing, så du kan tilpasse dem til kjøremiljøet du har valgt.

### Tre verktøy, tre spørsmål

Et grønt resultat fra ett verktøy besvarer ikke spørsmålet til et annet verktøy:

| Dokumentasjon | Spørsmål det besvarer | Hva det ikke beviser |
| --- | --- | --- |
| Et vellykket kall i Inspector 2.18.0 | Kan denne klienten nå serveren og få et resultat én gang? | Hvilken protokollrevisjon som ble brukt, eller hvordan serveren håndterer ugyldige inndata |
| En pakkeinstallasjon | Ble den fastlåste SDK-versjonen installert? | At koden bruker det moderne API-et eller forhandler om `2026-07-28` |
| Et bestått oppstrøms samsvarsscenario | Oppfyller serveren ett navngitt krav i spesifikasjonen? | At verktøyene dine er riktige, eller at scenarioer du ikke kjørte, består |

Dette repositoriet kjører en fastlåst oppstrøms samsvarsport i CI. Veiledningen for
[samsvarsporten](../../.github/conformance/README.md) oppgir nøyaktig
pakkeversjon, commit og scenarioer, og inkluderer en bevisst feilaktig
server som skal få jobben til å mislykkes. Bruk dette som modell for din egen CI: fastlås
testpakken, registrer hvilke scenarioer som ble kjørt, og behold én negativ testfixture.

## Test forståelsen din

Hvorfor teste et ugyldig verktøyargument? Det kontrollerer at ugyldige inndata gir en
feil i stedet for å bli tolket som et vellykket resultat.

## Sammendrag

Bruk Inspector til interaktiv utforsking, rå HTTP for detaljer om ledningsprotokollen og
automatiserte tester for repeterbare kontroller.

## Eksempler 

- [Java-kalkulator](../samples/java/calculator/README.md)
- [.NET-kalkulator](../samples/csharp/README.md)
- [JavaScript-kalkulator](../samples/javascript/README.md)
- [TypeScript-kalkulator](../samples/typescript/README.md)
- [Python-kalkulator](../samples/python/README.md)

## Flere ressurser

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## Hva skjer nå?

- Neste: [Utrulling](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->