# Dokumentationssøgning og studieplaner med MCP

Brug den officielle MCP Python-SDK til at søge i dokumentation og udarbejde en
uge-for-uge-studieplan. Begge kommandolinjescenarier køres som standard mod en reel lokal
MCP-server uden legitimationsoplysninger eller netværksadgang efter installationen.
De samme klienter understøtter eksterne Streamable HTTP-endpoints.

Denne lektion tager udgangspunkt i [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Denne løsning understøtter [dokumentationsscenariet](../../README.md), en
mellemliggende øvelse, der anslås at tage 45–90 minutter eksklusive opsætning. Gennemfør
den [introduktion til klienten](../../../../03-GettingStarted/02-client/README.md)
først. Klienten anmoder om en søgning; den lokale server leverer et lille,
udvalgt sæt referencer. Gennemgangen nedenfor opretter forbindelse til den lokale server
via Streamable HTTP med `--server`. Uden `--server` (eller med
`--server demo`)starter klienten den lokale server og kommunikerer via
standard input og output (stdio) i stedet.

## Forudsætninger og installation

Brug Python 3.10 eller nyere. Dette eksempel er afprøvet med Python 3.13.17 og
`mcp==2.3.0`. Fra denne mappe:

```shell
python -m venv .venv
```

Aktivér miljøet:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS or Linux
source .venv/bin/activate
```

```shell
python -m pip install -r requirements.txt
python -m pip check
```

Der kræves ingen Azure OpenAI-model, Azure-legitimationsoplysninger eller betalt installation.

## Start offline-serveren

Start demoen på loopback fra denne mappe i en aktiveret terminal:

```shell
python -c "from demo_server import server; server.run(transport='streamable-http', host='127.0.0.1', port=8000)"
```

Lad den køre under øvelserne, og kør klientkommandoerne nedenfor i en
anden aktiveret terminal i samme mappe. Stop serveren med Ctrl+C
når du er færdig. Loopback accepterer kun forbindelser fra din maskine; denne demo
har ingen godkendelse og er ikke en produktionsinstallation.

## Scenarie 1: Søg i dokumentationen

Kør en interaktiv søgning:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp
```

Indtast `Azure Functions`, `Key Vault`, eller `MCP`; indtast `exit` eller `quit` for at stoppe.
For en reproducerbar enkeltforespørgsel:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Serveren `demo_server.py` eksponerer værktøjet `microsoft_docs_search` med
`MCPServer`. Det søger i et lille, udvalgt referencesæt og mærker
hvert svar `OFFLINE DEMO`; det giver sig ikke ud for at hente aktuelt Learn-indhold.
Et emne uden match giver eksplicit meddelelsen "Ingen lokale referencer matcher".
For kommandoen med én forespørgsel kan du forvente `MCP 2026-07-28: server discovery verified.`
og et `OFFLINE DEMO` resultat, der indeholder URL'en til Azure Functions-oversigten.

## Scenarie 2: Generér en studieplan

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Udelad argumenterne for at indtaste emne og varighed interaktivt. Varigheden er
begrænset til 1-12 uger for at begrænse eksterne forespørgsler. Klienten søger efter
grundlæggende emner i uge 1, vejledninger i de mellemliggende uger og en/projektgennemgang i
den sidste uge. En plan på én uge begynder med grundlæggende emner.

Outputtet indeholder et afsnit for hver uge og værktøjets dokumentationsindhold,
herunder eventuelle kilde-URL'er. Dette er en deterministisk, søgebaseret plan, **ikke**
et LLM-genereret svar eller et verificeret certificeringspensum. Resultater kan overlappe
mellem ugerne; offline-demoen har med vilje kun få referencer. Gennemgå
kilderne, og tilpas øvelserne til dine læringsmål.
For kommandoen ovenfor skal du kontrollere, at der er `# Study plan: Azure Functions` og afsnit
`## Week 1` til og med `## Week 4`. En værdi på nul uger afvises, før der oprettes forbindelse.

## Fejlfinding

- **`No module named mcp`:** Aktivér det virtuelle miljø, og kør
  installationskommandoerne ovenfor igen med samme `python` eksekverbare fil.
- **Aktivering er blokeret i PowerShell:** Kør det virtuelle miljøs
  fortolker direkte med `-m pip` til installation og til både server-
  og klientkommandoerne ovenfor, og erstat `python` med `.\.venv\Scripts\python.exe`.
- **Ingen lokale referencer matcher:** Prøv `Azure Functions`, `Key Vault`, eller `MCP`.
  Offline-demoen søger ikke efter vilkårlige emner.
- **Ekstern opdagelse mislykkes:** Kontrollér URL'en og den revision, udbyderen understøtter.
  Brug kun `--legacy-server` bevidst til et ældre endpoint; det
  beviser ikke understøttelse af den aktuelle protokol.
- **Søgeværktøjet mangler:** Bekræft, at den valgte server eksponerer
  `microsoft_docs_search`; ikke alle MCP-servere leverer dette værktøj.
- **Opdagelse via lokal stdio får timeout:** På Windows med Python 3.13.14 og
  `mcp==2.3.0`fik standarddemoen timeout under `server/discover` i ét
  miljø. Ved at indstille `$env:PYTHONUNBUFFERED = "1"` i PowerShell lykkedes det at få
  nogle stdio-kald til at fungere i det miljø, men ikke alle
  timeouter forsvandt. Brug [loopback-HTTP-serveren](#start-the-offline-server) i stedet
  hvis et kald stadig mislykkes. Resultaterne kan variere med andre konfigurationer.

## Moderne eksterne servere

Vælg dit eget moderne endpoint med `--server`:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "MCP"
```

Den [offline-server](#start-the-offline-server) ovenfor er et eksempel. Sørg for, at den er
bundet til loopback; den har ingen godkendelse.

Klienten bruger **MCP 2026-07-28** eksplicit. Den sender `server/discover`,
validerer serverens `supportedVersions`, anvender dette resultat, viser værktøjer og
kalder derefter `microsoft_docs_search`. SDK'ets datotilstand kan alene starte opdagelse
lokalt, så den eksplicitte `send_discover` er vigtig, når en server kontrolleres.
Der er ingen moderne `initialize` handshake. SDK'et leverer metadata pr. forespørgsel
og HTTP-routingheadere, herunder `Mcp-Method` og `Mcp-Name` til værktøjskald.

En afvist opdagelse medfører en procesafslutning med en statuskode, der ikke er nul. Klienten
nedgraderer aldrig automatisk. Tekstindhold antages ikke at være JSON; resultater, der kun indeholder strukturerede data,
serialiseres, og værktøjsfejl, tomme resultater og ikke-understøttet indhold, der ikke er tekst,
medfører eksplicit fejl i stedet for at blive til en vellykket studieplan.

## Microsoft Learn: Eksplicit interoperabilitet med ældre versioner

Den **3. december 2026**, returnerede en reel SDK-forespørgsel til
`https://learn.microsoft.com/api/mcp` resultatet
`Method 'server/discover' is not available.` Live-søgning og en to ugers plan
lykkedes kun med eksplicit interoperabilitet med ældre versioner, hvor der blev forhandlet **2025-06-18**.
Det er ikke dokumentation for, at den eksterne tjeneste understøtter MCP 2026-07-28.

De [trådobservationer fra 5. december](../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
bevarer den moderne opdagelsesfejl og en separat katalogliste fra et legacy-/handshake
. De observerede igen 2025-06-18 uden at kalde noget værktøj. Disse daterede
registreringer supplerer, men erstatter ikke, observationen fra 3. december.

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions best practices"
python scenario2.py --server https://learn.microsoft.com/api/mcp --legacy-server --topic "Azure Functions" --weeks 2
```

Dette er skrivebeskyttede netværkskald. `--legacy-server` udskriver den faktisk forhandlede
revision til stderr og kræver et eksplicit valgt endpoint. Brug den kun, når
du har til hensigt at afprøve en ældre ekstern server, ikke til at certificere moderne understøttelse.
Når udbyderen opgraderer, skal flaget fjernes, og den strenge opdagelseskontrol køres igen.
Der kræves ingen API-nøgle eller Azure-konto til disse Learn-forespørgsler.

## Reproducerbar offlinevalidering

Fra repositoryets rodmappe efter installation af kravene til dette eksempel:

```shell
python -m unittest discover -s 09-CaseStudy/docs-mcp/solution/python -p "test_*.py" -v
python -m compileall -q 09-CaseStudy/docs-mcp/solution/python
```

Testene starter faktiske `MCPServer` instanser, bruger den installerede `Client`og
indsætter kun output fra dokumentationsudbyderen. HTTP-testene undersøger faktiske anmodninger
sendt via loopback: opdagelse, værktøjsliste/-kald, versionsmetadata,
`Mcp-Method`, `Mcp-Name`samt fraværet af et initialiserings-handshake eller en sessionsheader.
De afprøver også CLI-underprocesserne, standardindstillingen stdio, ugentligt
indhold, inputgrænser og fejloverførsel. De kontakter ikke cloudtjenester.

Offline-testene dokumenterer ikke, at VS Code, godkendte udbydere eller
tredjeparts cloudinstallationer understøtter målrevisionen.

## Scenarie 3: Dokumentation i editoren

Se `mcpServers` eksemplet til
[gennemgangen i editoren](../scenario3/README.md). Den medfølgende
[konfigurationsfil](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) bruger editorstyret `servers`
format udelukkende for at sikre kompatibilitet med eksisterende Local-harness; brug den ikke som et native
workspace-root `.mcp.json`. VS Code håndterer sin egen protokolkompatibilitet, så
konfigurationen alene bekræfter ikke understøttelse af målrevisionen.

## Kilder

- [Officiel Python-SDK på v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Klientimplementering](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py)
- [Implementering af sessionsopdagelse](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py)
- [MCP-versionering 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Microsoft Learn MCP-server](https://github.com/MicrosoftDocs/mcp)

## Hvad nu?

Gå tilbage til [casestudiet](../../README.md#check-your-understanding) for at sammenligne
lokale og eksterne søgninger, eller prøv den valgfri [VS Code-gren](../scenario3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->