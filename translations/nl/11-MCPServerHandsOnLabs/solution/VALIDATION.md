# Validatiebewijs

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Validatiedatum: **2026-12-03 UTC**. Omgeving: Windows x64, geïsoleerde
**CPython 3.13.17** virtuele omgeving, officiële **mcp 2.3.0**.

## De controles reproduceren

Voer vanuit `11-MCPServerHandsOnLabs/solution`het volgende uit:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

De virtuele omgeving is aangemaakt met de geselecteerde CPython 3.13.17
interpreter. De afhankelijkheden zijn met gewone pip en
certificaatverificatie succesvol geïnstalleerd nadat de TLS-handshake van uv tijdens het downloaden van pakketten mislukte.
Er zijn geen globale pakketten of opties om TLS-controle over te slaan gebruikt.

## Waargenomen bewijs

| Controle | Resultaat en afbakening |
| --- | --- |
| Herstel van afhankelijkheden | GESLAAGD in een nieuwe geïsoleerde omgeving met de vastgezette vereisten |
| Standaard pytest-suite | GESLAAGD: **39 geslaagd, 1 overgeslagen**, met waarschuwingen als fouten (`-W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning`); er zijn geen SDK-afkeuringswaarschuwingen meer |
| Consistentie van afhankelijkheden | GESLAAGD: `python -m pip check` rapporteert geen defecte vereisten |
| Python-compilatie | GESLAAGD: runtimebroncode en tests worden gecompileerd |
| Markdown-lint | GESLAAGD: markdownlint-cli2 0.24.2, 17 Markdown-bestanden, nul problemen; lange tabel/coderegels vrijgesteld door de configuratie met beperkte reikwijdte van de module |
| PowerShell-voorbeelden | GESLAAGD: alle PowerShell-codeblokken zijn geparseerd met de native PowerShell-parser; externe opdrachten zijn niet uitgevoerd alleen omdat ze parseerbaar zijn |
| Officiële SDK-toolroutering | GESLAAGD voor alle vijf tools, beide zoekmodi, validatie, geweigerde stores, annulering en gevallen met afhankelijkheidsfouten; expliciete wire-discovery valideert/dat de serverrespons wordt overgenomen en de geselecteerde versie wordt gecontroleerd |
| Stdio JSON-RPC | GESLAAGD: discovery, vereiste resultaattypen, fout voor niet-ondersteunde versie `-32022`, fout voor ontbrekende resource `-32602`, MRTR, operatorlogboekregistratie op stderr en geen protocol-logmelding, zelfs niet wanneer `logLevel` is opgegeven |
| Databasegrens | GESLAAGD met geïnjecteerde pool: transactiegebonden tenantcontext, gebonden SQL-waarden, rollback/vrijgave bij fouten en annulering |
| Providergrens | GESLAAGD met echte HTTP-client en geïnjecteerd transport: implementatie, scope, requestbody, vectorvalidatie en afgeschermde foutmeldingen |
| Documentatievoorbeelden | Python-broncodefragmenten en SQL/syntaxis van configuratie/vormcontroles uitgevoerd in de standaard pytest-suite; dit zijn geen uitvoeringen bij externe services |
| Inspector 2.17.0 | GESLAAGD: moderne `tools/list` en `tools/call` voor alle vijf tools tegen de echte stdio-app/router met uitsluitend voor tests gebruikte externe afhankelijkheden |

Inspector is gebouwd vanuit de officiële broncode van release 2.17.0 op
`2069a1a4d8c777360621f4c90c04017012bd5fae`, met Node.js **26.14.0**.
Dit is **bewijs van interoperabiliteit met een broncodebuild**, en geen bewering dat het
gepubliceerde npm-artefact is geïnstalleerd. De CLI-aanroep gebruikte de Python-interpreter van de app en
de
`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern`, en
`--connect-timeout 15000`. Vervolgens is elke tool aangeroepen met `--method tools/call`,
de `--tool-name`en expliciete `--tool-args-json`.

De SDK markeert de helper voor logmeldingen als verouderd (SEP-2577). De
applicatie roept deze niet langer aan: de rapportagetool registreert een opgeschoond aantal rijen
via Pythons `logging` module naar stderr. Vóór deze wijziging
produceerde de suite vier `MCPDeprecationWarning` berichten vanuit de helperaanroep; met
waarschuwingen als fouten slaagt deze nu zonder problemen. De stdio-wiretest controleert
dat er geen `notifications/message` wordt verzonden, zelfs niet wanneer een request
`io.modelcontextprotocol/logLevel`bevat, dat de stderr-regel verschijnt en dat er geen
blijvende wijziging van het logniveau bestaat.

### Herhaalde validatie van de logboekwijziging op 2026-12-04

De suite is op 2026-12-04 UTC opnieuw uitgevoerd met CPython 3.13.17 en de vastgezette
`mcp 2.3.0`. `httpx2` opgelost naar **2.16.2** in plaats van de vastgezette
**2.17.0**: de bereikbare pakketindex liep vast op 2.16.2 en de TLS-handshake met de PyPI-bestandshost
mislukte vanaf die machine. `mcp 2.3.0` vereist alleen
`httpx2>=2.10.0`, maar de exacte **pin op 2.17.0 is hier NIET GEVERIFIEERD** . Er zijn geen
opties om TLS-controle over te slaan of globale installaties gebruikt. Inspector is **niet** opnieuw uitgevoerd voor
deze wijziging in de logboekregistratie; het bovenstaande Inspector-bewijs dateert van daarvoor.

## Regressie in discovery met vaste modus

SDK 2.3.0 laadt vooraf synthetische discovery voor `Client(mode="2026-07-28")`;
`session.discover()` en kan die teruggeven zonder een request te verzenden. Het voorbeeld en de
protocoltests roepen nu `send_discover("2026-07-28")`aan, valideren de onbewerkte respons
als `DiscoverResult`, nemen deze over en controleren `session.protocol_version`.

De nieuwe regressietest voor het sample-entrypoint mislukte met de oorspronkelijke client:
er werd geen discovery-request waargenomen. Met de gecorrigeerde client slaagt de test via
echte SDK-routering. Gerichte controles van protocol, stdio en documentatie leverden
**24 geslaagd** (op, op dat moment met vier SDK-waarschuwingen van de loghelper, die inmiddels zijn verwijderd):

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py tests\test_documents.py
```

De volledige suite is opnieuw uitgevoerd met het bovenstaande resultaat. Het eerdere Inspector-bewijs
blijft onafhankelijk; Inspector is niet opnieuw uitgevoerd voor deze correctie aan de Python-client.

## Expliciet niet geverifieerd

- **Live PostgreSQL/pgvector/RLS:** geen geconfigureerde, met testgegevens gevulde testdatabase.
  `test_live_database.py` wordt expliciet overgeslagen zonder `TEST_DATABASE_URL`.
  Mocks en de SQL-parser gelden niet als bewijs voor RLS.
- **Foundry:** geen live-eindpunt, implementatie of Azure-referenties; echte gegevensinvoer,
  autorisatie door providers, similariteitskwaliteit, latentie en quotagedrag niet geverifieerd.
- **VS Code:** geen interactie met de desktop of interoperabiliteitstest met een exacte hostbuild.
- **Containers:** geen Docker-build/uitgevoerd of basisimage/platformvalidatie.
- **Cloud:** geen Azure-implementatie of HTTP-test van de autorisatieserver/gateway,
  PostgreSQL HA/failover, ontvangst via Application Insights of meting van cloudkosten.
- **Belasting/back-up:** geen benchmark op productieschaal of live hersteltest/van een back-up.

Dit zijn externe acceptatietests met duidelijke vereisten, geen redenen
om de uitvoerbare MCP-app op een ouder protocol te laten draaien. De
[les/bronnenkaart](../README.md) maakt onderscheid tussen implementatie en begeleide
werkzaamheden van operators.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->