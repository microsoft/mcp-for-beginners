# Dokumentasjonssøk og studieplaner med MCP

Bruk det offisielle MCP Python SDK-et til å søke i dokumentasjonen og lage en
studieplan uke for uke. Begge kommandolinjescenarioene kjører som standard mot en ekte lokal
MCP-server, uten legitimasjon eller nettverkstilgang etter installasjonen.
De samme klientene støtter eksterne Streamable HTTP-endepunkter.

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Denne løsningen støtter [dokumentasjonsscenarioet](../../README.md), en
mellomliggende øvelse beregnet til 45–90 minutter, utenom oppsett. Fullfør
klientintroduksjonen [først. Klienten ber om et søk; den lokale serveren leverer et lite,](../../../../03-GettingStarted/02-client/README.md)
kurert sett med referanser. Gjennomgangen nedenfor kobler til den lokale serveren
over Streamable HTTP med
uten `--server`. `--server` (eller med
`--server demo`)starter klienten den lokale serveren og kommuniserer via
standard inn- og utdata (stdio) i stedet.

## Forutsetninger og installasjon

Bruk Python 3.10 eller nyere. Dette eksemplet er testet med Python 3.13.17 og
`mcp==2.3.0`. Fra denne katalogen:

```shell
python -m venv .venv
```

Aktiver miljøet:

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

Det kreves ingen Azure OpenAI-modell, Azure-legitimasjon eller betalt distribusjon.

## Start den frakoblede serveren

Start demoen på loopback fra denne katalogen i en aktivert terminal:

```shell
python -c "from demo_server import server; server.run(transport='streamable-http', host='127.0.0.1', port=8000)"
```

La den kjøre mens du utfører øvelsene, og kjør klientkommandoene nedenfor i en
andre aktivert terminal i samme katalog. Stopp serveren med Ctrl+C
når du er ferdig. Loopback godtar bare tilkoblinger fra maskinen din; denne demoen
har ingen autentisering og er ikke en produksjonsdistribusjon.

## Scenario 1: Søk i dokumentasjonen

Kjør et interaktivt søk:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp
```

Skriv inn `Azure Functions`, `Key Vault`, eller `MCP`; skriv inn `exit` eller `quit` for å avslutte.
For en reproducerbar enkeltforespørsel:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Serveren `demo_server.py` tilbyr verktøyet `microsoft_docs_search` med
`MCPServer`. Det søker i et lite, kurert referansesett og merker
hvert svar `OFFLINE DEMO`; det utgir seg ikke for å hente innhold fra Learn i sanntid.
Et emne uten treff gir en tydelig melding om at ingen lokale referanser samsvarer.
For kommandoen med én forespørsel kan du forvente `MCP 2026-07-28: server discovery verified.`
og et `OFFLINE DEMO` resultat som inneholder URL-en til oversikten over Azure Functions.

## Scenario 2: Lag en studieplan

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Utelat argumentene for å angi emne og varighet interaktivt. Varigheten er
begrenset til 1–12 uker for å begrense eksterne forespørsler. Klienten søker etter
grunnleggende stoff i uke 1, veiledninger i mellomliggende uker og en prosjekt/gjennomgang i
den siste uken. En plan på én uke begynner med grunnleggende stoff.

Resultatet inneholder én del per uke og dokumentasjonsinnholdet fra verktøyet,
inkludert eventuelle kilde-URL-er. Dette er en deterministisk, søkebasert plan, **ikke**
et LLM-generert svar eller en verifisert sertifiseringspensumplan. Resultater kan overlappe
mellom uker; den frakoblede demoen har med hensikt bare noen få referanser. Gå gjennom
kildene og tilpass øvelsene til læringsmålene dine.
For kommandoen ovenfor bør du se etter `# Study plan: Azure Functions` og deler
`## Week 1` til og med `## Week 4`. En verdi på null uker avvises før tilkobling.

## Feilsøking

- **`No module named mcp`:** Aktiver det virtuelle miljøet, og kjør installasjonskommandoene
  ovenfor på nytt med samme `python` kjørbare fil.
- **Aktivering er blokkert i PowerShell:** Kjør det virtuelle miljøets
  tolk direkte med `-m pip` for installasjon og for begge server-
  og klientkommandoene ovenfor, og erstatt `python` med `.\.venv\Scripts\python.exe`.
- **Ingen lokale referanser samsvarer:** Prøv `Azure Functions`, `Key Vault`, eller `MCP`.
  Den frakoblede demoen søker ikke i vilkårlige emner.
- **Ekstern oppdagelse mislykkes:** Kontroller URL-en og leverandørens støttede revisjon.
  Bruk bare `--legacy-server` med hensikt for et eldre endepunkt; det
  beviser ikke støtte for gjeldende protokoll.
- **Søkeverktøyet mangler:** Kontroller at den valgte serveren tilbyr
  `microsoft_docs_search`; ikke alle MCP-servere har dette verktøyet.
- **Lokal stdio-oppdagelse får tidsavbrudd:** På Windows med Python 3.13.14 og
  `mcp==2.3.0`fikk standarddemoen tidsavbrudd under `server/discover` i ett
  miljø. Ved å angi `$env:PYTHONUNBUFFERED = "1"` i PowerShell lyktes noen stdio-kall
  i det miljøet, men ikke alle tidsavbruddene ble borte.
  Bruk [loopback HTTP-serveren](#start-the-offline-server) i stedet
  hvis et kall fortsatt mislykkes. Resultatene kan variere med andre konfigurasjoner.

## Moderne eksterne servere

Velg ditt eget moderne endepunkt med `--server`:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "MCP"
```

Den [frakoblede serveren](#start-the-offline-server) ovenfor er ett eksempel. La den være
bundet til loopback; den har ingen autentisering.

Klienten bruker **MCP 2026-07-28** uttrykkelig. Den sender `server/discover`,
validerer serverens `supportedVersions`, bruker resultatet og lister opp verktøyene, og
kaller deretter `microsoft_docs_search`. SDK-ens datomodus kan alene starte oppdagelse
lokalt, så den eksplisitte `send_discover` er viktig når du kontrollerer en server.
Det finnes ingen moderne `initialize` håndtrykk. SDK-et leverer metadata per forespørsel
og HTTP-rutingshoder, inkludert `Mcp-Method` og `Mcp-Name` for verktøykall.

En avvist oppdagelse gir en prosessavslutning med statuskode som ikke er null. Klienten
nedgraderer aldri automatisk. Tekstinnhold antas ikke å være JSON; resultater som bare
inneholder strukturerte data, serialiseres, og verktøyfeil, tomme resultater og ikke-støttet
innhold som ikke er tekst, gir en tydelig feil i stedet for en vellykket studieplan.

## Microsoft Learn: Eksplisitt eldre interoperabilitet

Den **3. desember 2026**, ga en ekte SDK-forespørsel til
`https://learn.microsoft.com/api/mcp` følgende resultat:
`Method 'server/discover' is not available.` Direktesøk og en to ukers plan
lyktes bare med eksplisitt eldre interoperabilitet, og forhandlet fram **2025-06-18**.
Dette er ikke bevis på at den eksterne tjenesten støtter MCP 2026-07-28.

Observasjonene fra [ledningen 5. desember](../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
beholder den moderne oppdagelsesfeilen og en separat katalogoppføring for eldre håndtrykk/av verktøy
. Også her ble 2025-06-18 observert, uten at noen verktøy ble kalt. Disse daterte
opptakene supplerer, men erstatter ikke, observasjonen fra 3. desember.

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions best practices"
python scenario2.py --server https://learn.microsoft.com/api/mcp --legacy-server --topic "Azure Functions" --weeks 2
```

Dette er skrivebeskyttede nettverkskall. `--legacy-server` skriver den faktisk forhandlede
revisjonen til stderr og krever et endepunkt som er valgt eksplisitt. Bruk den bare når
du har til hensikt å teste en eldre ekstern server, ikke for å bekrefte moderne støtte.
Når leverandøren oppgraderer, fjerner du flagget og kjører den strenge oppdagelseskontrollen på nytt.
Du trenger ingen API-nøkkel eller Azure-konto for disse Learn-forespørslene.

## Reproduserbar validering uten nett

Fra depotets rotkatalog, etter at du har installert kravene for dette eksemplet:

```shell
python -m unittest discover -s 09-CaseStudy/docs-mcp/solution/python -p "test_*.py" -v
python -m compileall -q 09-CaseStudy/docs-mcp/solution/python
```

Testene starter faktiske `MCPServer` forekomster, bruker den installerte `Client`, og
injiserer bare utdata fra dokumentasjonsleverandøren. HTTP-testene undersøker forespørsler som faktisk
sendes via loopback: oppdagelse, verktøyoppføring,/kall, versjonsmetadata,
`Mcp-Method`, `Mcp-Name`og fravær av et initialiseringshåndtrykk eller en sesjonsheader.
De tester også CLI-underprosessene, standardverdien stdio, ukentlig
innhold, inndatabegrensninger og feilformidling. De kontakter ikke skytjenester.

Testene uten nett bekrefter ikke at VS Code, autentiserte leverandører eller
skydistribusjoner fra tredjeparter støtter målrevisjonen.

## Scenario 3: Dokumentasjon i redigeringsprogrammet

For innebygd Copilot-oppsett kan du se `mcpServers` eksemplet i
[gjennomgangen i redigeringsprogrammet](../scenario3/README.md). Den tilhørende
[konfigurasjonsfilen](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) bruker det redigeringsprogramadministrerte `servers`
formatet bare for kompatibilitet med eksisterende lokale testoppsett; ikke bruk det som et innebygd
arbeidsområderot `.mcp.json`. VS Code håndterer sin egen protokollkompatibilitet, så
konfigurasjonen alene bekrefter ikke støtte for målrevisjonen.

## Kilder

- [Offisielt Python SDK på v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Klientimplementasjon](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py)
- [Implementasjon av øktoppdagelse](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py)
- [Versjonering av MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Microsoft Learn MCP-server](https://github.com/MicrosoftDocs/mcp)

## Hva nå?

Gå tilbake til [casestudien](../../README.md#check-your-understanding) for å sammenligne
lokale og eksterne søk, eller prøv den valgfrie [VS Code-grenen](../scenario3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->