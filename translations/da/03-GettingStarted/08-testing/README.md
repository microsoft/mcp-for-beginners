# Test og fejlfinding

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Mellemniveau. **Anslået tidsforbrug:** 45–90 minutter, eksklusive opsætning.
**Forudsætning:** [Inspector](../13-mcp-inspector/README.md) og sikkerhedsfasen
beskrevet i [læringsforløbet](../README.md#your-learning-path).

**Forløb:**
[Forrige: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[Næste: Udrulning](../09-deployment/README.md).

Før du begynder at teste din MCP-server, er det vigtigt at forstå de tilgængelige værktøjer og bedste praksis for fejlfinding. Effektiv test sikrer, at din server opfører sig som forventet, og hjælper dig med hurtigt at identificere og løse problemer. I det følgende afsnit beskrives anbefalede metoder til validering af din MCP-implementering.

## Oversigt

Denne lektion gennemgår, hvordan du vælger den rette testmetode og det mest effektive testværktøj.

Den [fastlåste upstream-gate](../../.github/conformance/README.md) afprøver nu
begge roller: 37 obligatoriske serverscenarier og 32 obligatoriske scenarier for Python SDK-klienter
med negative kontroller og bevaret dokumentation af wire-trafikken. Et bestået
serverjob, der tager højde for baseline, rapporterer stadig sine kendte fejl; det er ikke en fejlfri
overensstemmelsestest. Klient-gaten har ingen fejlbaseline, og dens dokumenterede
undtagelse for ældre mocks er ikke dokumentation af wire-trafikken fra juli.

## Læringsmål

Når du har gennemført lektionen, vil du kunne:

- Beskrive forskellige testmetoder.
- Bruge forskellige værktøjer til effektivt at teste din kode.


## Test af MCP-servere

MCP tilbyder værktøjer, der hjælper dig med at teste og fejlfinde dine servere:

- **MCP Inspector**: Et kommandolinjeværktøj, der kan køres både som CLI-værktøj og som visuelt værktøj.
- **Manuel test**: Du kan bruge et værktøj som curl til at sende webanmodninger, men ethvert værktøj, der kan håndtere HTTP, kan bruges.
- **Enhedstest**: Du kan bruge dit foretrukne testrammeværk til at teste funktionerne i både serveren og klienten.

### Brug af MCP Inspector

Inspector er bygget med Node.js. Kommandoen `npx` kan downloade en pakke
hvis den ikke allerede er tilgængelig lokalt; npm kan cache den downloadede pakke.

MCP Inspector [MCP Inspector](https://github.com/modelcontextprotocol/inspector) hjælper dig med at:

- **Udforske serverens funktioner**: Automatisk registrere tilgængelige ressourcer, værktøjer og prompts
- **Teste værktøjskørsel**: Afprøve forskellige parametre og se svar i realtid
- **Se servermetadata**: Undersøge serveroplysninger, skemaer og konfigurationer

Byg [TypeScript-førsteserveren](../01-first-server/solution/typescript/README.md)
og kør følgende kommando fra dens mappe:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Kommandoen starter Inspector og den valgte lokale server. Følg det
viste link til webgrænsefladen, vælg den moderne protokolæra, og
opret forbindelse for at undersøge serverens værktøjer, ressourcer og prompts.

Billedet nedenfor viser Inspector 0.10.2, før der oprettes forbindelse til en lokal server;
den aktuelle grænseflade kan se anderledes ud.

![Tidligere version af Inspector, der viser en frakoblet Node-stdio-server.](../../../../translated_images/da/connect.141db0b2bd05f096.webp)

Du kan også køre dette værktøj i CLI-tilstand, hvor du tilføjer `--cli` attributten. Her er et eksempel på, hvordan værktøjet køres i »CLI«-tilstand, hvor alle værktøjerne på serveren vises:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Hvis dit npm-register ikke kan finde Inspector 2.18.0, skal du bruge
[vejledningen til at bygge fra kildekoden](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
som et alternativ, der kun bruger CLI.

### Manuel test

Ud over at køre Inspector for at teste serverens funktioner kan du bruge en lignende metode ved at køre en klient, der kan bruge HTTP, f.eks. curl.

Moderne HTTP-anmodninger er uafhængige. Der er ingen initialiseringshåndtrykning eller
protokolsessions-id. Start den [grundlæggende TypeScript-server med godkendelse](../11-simple-auth/code/basic/typescript/README.md)
på `http://127.0.0.1:8000/mcp`, og indstil `MCP_TOKEN` til en
lokalt genereret hemmelighed i begge skaller. Bash-eksemplet nedenfor bruger curl; i PowerShell skal du
bruge `curl.exe` og den tilsvarende syntaks for miljøvariabler.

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

Vellykkede wire-resultater indeholder `resultType: "complete"`. Opdagelse og lister
indeholder også cachemetadata som `ttlMs` og `cacheScope`. Hjælpefunktioner i Inspector og SDK'et
kan normalisere disse felter væk: undersøg rå svar
ved validering af wire-kontrakten. Ikke-understøttede revisioner returnerer fejlen
`-32022`. Manglende legitimationsoplysninger giver HTTP 401; afviste Hosts og Origins
giver 403. Eksemplet stiller ikke en selvstændig GET-strøm til rådighed.

Brug [den automatiserede JS/TS-protokoltestpakke](../tests/javascript/README.md) til at
kontrollere disse kontrakter på reproducerbar vis uden cloud-legitimationsoplysninger.

### Enhedstest

Opret enhedstest for dine værktøjer og ressourcer for at sikre, at de fungerer som forventet. Her er et eksempel på testkode.
Installer de [fælles testkrav til Python](../tests/python/README.md),
gem dette eksempel som `test_example.py`, og kør det i samme miljø:

```sh
python -m pytest -q test_example.py
```

En bestået kørsel rapporterer én test.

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

Den foregående kode gør følgende:

- Bruger pytest-testrammeværket, som lader dig oprette test som funktioner og bruge assert-sætninger.
- Opretter en MCP-server med et `add` værktøj.
- Bruger `assert` sætningen til at kontrollere, at bestemte betingelser er opfyldt.

Se [Python SDK-testene af liste-metoder](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

for flere eksempler. Med ovenstående fil kan du teste din egen server for at sikre, at funktionerne oprettes som forventet.

Alle større SDK'er har lignende afsnit om test, så du kan tilpasse dem til det runtime-miljø, du har valgt.

### Tre værktøjer, tre spørgsmål

Et grønt resultat fra ét værktøj besvarer ikke spørgsmålet fra et andet værktøj:

| Dokumentation | Hvilket spørgsmål besvarer den? | Hvad beviser den ikke? |
| --- | --- | --- |
| Et vellykket kald i Inspector 2.18.0 | Kan denne klient få forbindelse til denne server og få et resultat én gang? | Hvilken protokolrevision blev brugt, eller hvordan serveren håndterer ugyldige input |
| En pakkeinstallation | Blev den fastlåste SDK-version installeret? | At koden bruger den moderne API eller forhandler `2026-07-28` |
| Et bestået upstream-overensstemmelsesscenarie | Opfylder serveren et navngivet specifikationskrav? | At dine værktøjer er korrekte, eller at scenarier, du ikke har kørt, består |

Dette lager kører en fastlåst upstream-overensstemmelsesgate i CI. Vejledningen til
[overensstemmelsesgaten](../../.github/conformance/README.md) angiver den nøjagtige
pakkeversion, commit og scenarier og indeholder en bevidst fejlbehæftet
server, der skal få jobbet til at fejle. Brug den som model for din egen CI: fastlås
testpakken, registrer hvilke scenarier der blev kørt, og behold én negativ testfixture.

## Kontrollér din forståelse

Hvorfor teste et ugyldigt argument til et værktøj? Det kontrollerer, at ugyldigt input giver en
fejl i stedet for at blive opfattet som et vellykket resultat.

## Opsummering

Brug Inspector til interaktiv udforskning, rå HTTP til wire-detaljer og
automatiserede test til gentagelige kontroller.

## Eksempler 

- [Java-beregner](../samples/java/calculator/README.md)
- [.NET-beregner](../samples/csharp/README.md)
- [JavaScript-beregner](../samples/javascript/README.md)
- [TypeScript-beregner](../samples/typescript/README.md)
- [Python-beregner](../samples/python/README.md)

## Yderligere ressourcer

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## Hvad er det næste?

- Næste: [Udrulning](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->