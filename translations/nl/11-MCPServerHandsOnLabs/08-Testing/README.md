# Testen en debuggen

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gebruik CPython **3.13.17**, **mcp 2.3.0**, en optionele Inspector **2.18.0**.
De [testmap](../../../../11-MCPServerHandsOnLabs/solution/tests) is uitvoerbare broncode, geen pseudocode.
Reken op 45–90 minuten, exclusief installatie. Voltooi
[toolontwikkeling](../06-Tools/README.md) en de
[offline-installatie](../solution/README.md#run-without-external-services).
Voor de live database- en providercontroles zijn de optionele services uit labs 04
en 07 vereist; je kunt het offline traject ook zonder deze services voltooien.

## Leerdoelen

- Implementeer unit- en integratietestsuites.
- Kies geschikte tool-//database-testgrenzen.
- Debug protocol-, applicatie-, database- en providerfouten.
- Valideer prestaties onder realistische belasting.
- Bewaak resultaten met bruikbare telemetrie.
- Automatiseer deterministische controles in CI.

## De offline suite uitvoeren

Voer vanuit `solution`uit, nadat je hebt geïnstalleerd `requirements-test.txt`:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

| Testbestand | Bewijs | Bewijst niet |
| --- | --- | --- |
| `test_protocol.py` | Echte officiële client/serverroutering, alle tools, deterministische lijstvolgorde, MRTR, validatie, geweigerde stores, afhankelijkheidsfouten | Uitvoering van databasebeleid |
| `test_stdio.py` | Echt JSON-RPC-subprocestransport, ontdekking, `resultType`versiefout, fout wegens ontbrekende resource, MRTR, stderr-logging zonder protocol-logmeldingen | HTTP-autorisatie of hostinteroperabiliteit |
| `test_database.py` | Transactiegebonden instellingen, parameterbinding, rollback/releasecontract | RLS-afdwinging door PostgreSQL |
| `test_embeddings.py` | Echte HTTP-client met geïnjecteerd transport, implementatie-/body/doelgroepcontract, providerfouten | Een live Foundry-aanvraag |
| `test_documents.py` | Huidige doelaanwijzingen, Python/SQL-syntaxis, JSON-vormen, bronfragmenten, lokale links | Cloud/gedrag tijdens de configuratieruntime |
| `test_live_database.py` | Echte RLS met beperkte rol en poolhergebruik wanneer geconfigureerd | Cloud-HA of productieschaal |

Testfakes implementeren de externe repository-/providerinterfaces. De app
bevat geen mockmodus of bypassvlag. De wire-harnas draait een uitsluitend voor tests bedoelde
compositieroot met dezelfde toolregistratie en echte SDK.

## Gedrag met meerdere roundtrips inspecteren

De handmatige MRTR-test inspecteert het tussenliggende `InputRequiredResult`en bevestigt
de methode/schemavorm `ElicitResult`en probeert het opnieuw met
een ongeautoriseerde store-respons en geweigerde/annuleringsresultaten. De JSON-RPC-test
neemt dezelfde stroom waar via een echte stdio-pipe.

De testclient gebruikt de huidige modus en verzendt expliciet `server/discover`,
valideert en neemt het antwoord over, en controleert de geselecteerde protocolversie.
Een regressietest voert het entrypoint van de voorbeeldclient uit via echte SDK-routering
en vereist een discovery-aanvraag ondanks de synthetische discoverycache van de vaste modus.
De test initialiseert geen legacy-sessie en leidt protocolondersteuning niet alleen af van een pakket-
versie.
`input_required` is een tussenresultaat, geen geslaagd, voltooid rapport.

## Verifieer PostgreSQL afzonderlijk

Richt een toegewezen database in en vul deze met gegevens zoals beschreven in
[lab 04](../04-Database/README.md). Stel `TEST_DATABASE_URL` in op de beperkte
runtime-aanmelding en voer vervolgens uit:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
```

De test maakt of verwijdert nooit een database. De test accepteert superuser- of
`BYPASSRLS` inloggegevens niet als geldig bewijs. De test gebruikt een pool met één verbinding om
context hergebruik te testen, controleert bekende Seattle-/Redmond-totalen, controleert weigering zonder context,
dwingt rollback af en probeert een verboden schrijfbewerking.

Zonder die DSN slaat pytest de live controle over. De rest van de suite
bewijst niet dat PostgreSQL RLS heeft afgedwongen. Gebruik een database met testgegevens die je kunt weggooien, geen
productie-inloggegevens.

## Debuggen per grens

Begin met `test_protocol.py` voor bedrijfslogica, en vervolgens `test_stdio.py` voor
serialisatie-/framing. Controleer bij live fouten de databaseconnectiviteit met de
beperkte aanmelding voordat je een MCP-host start. Controleer de providerconfiguratie
onafhankelijk met goedgekeurde tools en opgeschoonde logs.

Gebruik breakpoints in `operation`, de repositorytransactie en de provider-
adapter. Registreer toolnaam, resultaat en duur, geen invoerwaarden of toegangstokens.
Houd stderr zichtbaar voor de operator; voeg nooit diagnostische `print` aanroepen toe aan de
stdout van de stdio-server.

De server logt via de Python- `logging` module naar stderr. MCP-protocollogging
is verouderd sinds 2026-07-28, daarom roept het voorbeeld de logmeldingshelper van de SDK niet aan.
De wire-test controleert dat een aanvraag die
de `io.modelcontextprotocol/logLevel` metadatasleutel aanlevert nog steeds geen
`notifications/message`heeft, dat de operatorlogregel op stderr verschijnt, en
dat stdout zuivere JSON-RPC blijft. De test roept de verwijderde persistente
logniveau-methode niet aan. Voer de suite uit met waarschuwingen als fouten om te bewijzen dat de app
geen verouderde SDK-helper gebruikt:

```powershell
.\.venv\Scripts\python.exe -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning
```

## Zinvolle belastingstests ontwerpen

Latentie is de tijd die een aanvraag nodig heeft. De p95-latentie is de waarde waaronder
95% van de waargenomen aanvraaglatenties valt. Een continuous integration- (CI)
taak voert automatisch controles uit bij wijzigingen.

Gebruik synthetische gegevens en afzonderlijke laadidentiteiten. Verhoog de gelijktijdigheid stapsgewijs,
met een vaste query-/relevantiecorpus. Meet p50-/p95-/p99-latentie, time-outsnelheid
poolwachttijd, database-CPU/I/O, providerbeperking en cross-store-
correctheid. Neem annulering, provider-429-/5xx-fouten, koude caches en één trage
query op terwijl een andere store actief is.

Vermeld de datasetgrootte, poolgrenzen, indexconfiguratie, hardware-/servicelaag,
aanvraagmix en waargenomen duur. Een snelle gemockte tool-lus is een routerings-
microbenchmark, geen resultaat voor productiedoorvoer of tenantisolatie.

## CI-contract

CI moet CPython 3.13.17 gebruiken, installeren `solution/requirements-test.txt`en uitvoeren
`python -m pytest -q` vanuit `solution`. Laat de taak mislukken bij een exitcode die niet nul is.
Voor standaardcontroles zijn geen live inloggegevens nodig. Beperk integratie-inloggegevens
tot een opt-in, afgeschermde taak; stel ze niet bloot aan niet-vertrouwde code.

Containerbuilds, cloudimplementatie en UI-interactie zijn afzonderlijke controles
en geen aannames die bij een geslaagde unittests horen.

## Oefen

Voeg een verkeerde store toe aan een uitsluitend voor tests bedoelde aanvraag en een ongeldige provider-
respons toe aan het mocktransport. Bevestig dat elk op de verwachte grens mislukt.
Verwijder vervolgens de wijzigingen en voer de tests opnieuw uit. Noteer welk bewijs nodig zou zijn
om elke externe afhankelijkheid in een echte omgeving te controleren.

Controleer je begrip: een geslaagde `test_database.py` toont het gemockte
transactiecontract, niet de daadwerkelijke RLS-afdwinging. De geconfigureerde live databasetest
is nodig om het beleid zelf te controleren.

## Wat je hebt geleerd

Tests stellen alleen eigenschappen vast op de grenzen die ze uitvoeren.
[Vorige: semantisch zoeken](../07-Semantic-Search/README.md) |
[Volgende: VS Code-integratie](../09-VS-Code/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->