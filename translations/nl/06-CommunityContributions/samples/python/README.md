# Lokaal CSV-bijdragevoorbeeld

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Gemiddeld. **Geschatte tijd:** 45–90 minuten, exclusief installatie en
downloads van afhankelijkheden.

Deze door het curriculum geschreven server gebruikt de officiële Python SDK om
een nuttige bijdrage te demonstreren zonder database, model, API-sleutel of netwerkservice.
De server gebruikt `mcp==2.3.0` en CPython `3.13.17`. De minimale Python-versie van de SDK
is 3.10; andere runtimes zijn niet volledig gevalideerd voor dit voorbeeld.

## Wat je gaat doen

Een client uitvoeren die een lokale server start, de tool ervan ontdekt en vraagt om
CSV samen te vatten, te filteren en te converteren (door komma's gescheiden waarden) tekst. Wijzig vervolgens
het filter van de client en voorspel het resultaat. Je hebt basiskennis nodig van Python, JSON,
de terminal en MCP-toolaanroepen uit de
[communityles](../../README.md).

Je hebt een lokale kopie van deze repository, CPython `3.13.17`, een terminal
en netwerktoegang nodig om de vastgezette pakketten te installeren. Je hebt geen account of API-sleutel
nodig. Gebruik synthetische gegevens: plaats geen persoonlijke of vertrouwelijke CSV-gegevens in
voorbeeldcode, openbare issues of logs.

## Instellen en uitvoeren

Ga vanuit de hoofdmap van de repository naar de voorbeeldmap en maak een geïsoleerde
Python-omgeving. Voor het installeren van pakketten is netwerktoegang nodig; voor het
uitvoeren van het voorbeeld niet.

In Windows PowerShell, met de geselecteerde CPython op `PATH`:

```powershell
Set-Location 06-CommunityContributions\samples\python
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe client.py
```

Op macOS of Linux:

```bash
cd 06-CommunityContributions/samples/python
python3.13 --version
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements-test.txt
.venv/bin/python -m pytest -q
.venv/bin/python client.py
```

Controleer de versie-uitvoer voordat je verdergaat. De tests en client zijn uitgevoerd op
Linux met CPython `3.13.17`. De exacte stappen voor een nieuwe virtuele omgeving en
CPython `3.13.17` op macOS en Windows zijn **NIET GEVERIFIEERD** omdat ze niet
zijn uitgevoerd. Op Windows met CPython `3.13.14`kwamen incidenteel time-outs op bij het ontdekken en
afsluiten; dit wijst niet noodzakelijkerwijs op een installatiefout.
Installeer voor alleen runtimegebruik `requirements.txt` in plaats daarvan; voor de testopdracht
is `requirements-test.txt`.

De client start `csv_server.py` met dezelfde interpreter, verstuurt echte
`server/discover`, controleert en gebruikt het resultaat ervan, geeft de tool weer en roept alle
drie bewerkingen aan. De client gebruikt de moderne revisie en valt niet terug op een
verouderde initialisatiehandshake. Fouten worden doorgegeven in plaats van weergegeven
als geslaagde resultaten. De server schrijft protocolberichten alleen naar stdout;
SDK-diagnostiek gaat naar stderr.

De JSON-uitvoer bevat `protocol: "2026-07-28"`, een tool met de naam
`csv_processor`, een samenvatting met `rowCount: 2`, een filter dat Grace in
New York retourneert, en twee geconverteerde records. `supported_versions` is de daadwerkelijke
geadverteerde lijst van de server, geen hardgecodeerde verwachting dat de server
slechts één revisie ondersteunt.

## Een ander filter proberen

1. Open `client.py` in een teksteditor. Zoek `filter_value="York"` en wijzig
   `York` in `London`. Sla het bestand op.
2. Voer de client vanuit de voorbeeldmap opnieuw uit met dezelfde interpreter:
   `.\.venv\Scripts\python.exe client.py` in PowerShell, of
   `.venv/bin/python client.py` op macOS/en Linux.
3. Verwacht in `results.filter`dat `filteredRowCount` wordt `1` en `data` wordt
   Ada in Londen bevat in plaats van Grace in New York. De samenvatting en
   conversie bevatten nog steeds beide records.
4. Wijzig `London` terug in `York` en sla op. Voer de client en tests opnieuw uit om
   het oorspronkelijke voorbeeld te herstellen en te controleren.

Waarom kwam het filter overeen met Londen? Het controleert of de filterwaarde voorkomt
als een hoofdlettergevoelige letterlijke deelreeks in het veld `city` .

## Problemen oplossen

- **Python-versie wijkt af of de opdracht is niet gevonden:** installeer CPython
  `3.13.17` en controleer of de versiegebonden interpreter in het pad van je terminal staat.
  Maak de virtuele omgeving opnieuw aan met die interpreter.
- **Installatie van pakketten mislukt:** controleer de netwerktoegang en voer de installatieopdracht opnieuw uit
  vanuit deze map. De testvereisten installeren ook de SDK.
- **`No module named mcp` of `pytest`:** gebruik de Python-interpreter van de virtuele omgeving
  die hierboven wordt weergegeven en installeer `requirements-test.txt` in die omgeving.
- **`server/discover` loopt vast door een time-out:** controleer of de virtuele omgeving de
  gedocumenteerde Python-versie en afhankelijkheden gebruikt en probeer het opnieuw. De client wacht
  tien seconden op een antwoord; het opstarten van een trage server kan langer duren.
- **Foutmelding over CSV-koppen of rijbreedte:** gebruik unieke, niet-lege koppen
  en evenveel velden in elke rij. Zie hieronder de limieten.
- **De client of tests mislukken na het filterexperiment:** herstel `York` in
  `client.py`; de test van de gedocumenteerde client verwacht het oorspronkelijke voorbeeld.

## Toolcontract

Voor alle aanroepen is `csv_data` (CSV-tekst) en `operation`.

| Bewerking | Aanvullende argumenten | Gestructureerd resultaat |
| --- | --- | --- |
| `summary` | Geen | Kolommen, aantallen, eerste vijf voorbeeldrijen |
| `filter` | `filter_column`, `filter_value` | Aantallen en overeenkomende records |
| `convert` | Geen | `columns`, `rowCount`, alle rijen in `data` |

Samenvattingsvelden zijn `columns`, `columnCount`, `rowCount`, en `sampleRows`.
Filtervelden zijn `originalRowCount`, `filteredRowCount`, en `data`.

Filteren gebruikt een **letterlijke deelreeks** als overeenkomst, geen reguliere
expressie. Een lege filterwaarde komt overeen met elke rij. Filterargumenten bij
een andere bewerking geven een fout. Conversie behoudt waarden als tekenreeksen,
ook identificaties zoals `"001"`. Een CSV-bestand met alleen een kopregel is geldig en levert
geen gegevensrijen op.

De server accepteert maximaal 16.384 UTF-8-bytes, 100 gegevensrijen en 32 kolommen.
Koppen moeten niet leeg en uniek zijn, en elk record moet dezelfde breedte hebben als de kopregel
. Aanhalingstekens rond komma's en nieuwe regels worden ondersteund. Lege records zonder velden
worden afgewezen omdat hun breedte niet overeenkomt. Ontbrekende invoer, niet-ondersteunde bewerkingen,
ongeldige CSV en overschreden limieten leveren zichtbare foutresultaten van de tool op.

De server accepteert geen URL's, opent geen bestanden, evalueert geen formules en leidt geen
numerieke gegevenstypen af. Conversie retourneert JSON-compatibele records; er wordt geen
spreadsheet geëxporteerd. Dit zijn limieten op toepassingsniveau, geen limieten voor berichtgrootte of snelheid op transportniveau.
Een host moet nog steeds de binnenkomende berichten, gelijktijdigheid en totale procesbronnen begrenzen.
Deze lokale oefening
demonstreert geen externe HTTP-implementatie, authenticatie, publicatie in een registry
of integratie met de gebruikersinterface van een host.

## Tests

`python -m pytest -q` test de geïnstalleerde officiële SDK met echte subprocess-
stdio, niet met een nagebootst transport. De tests behandelen ontdekking, het gegenereerde invoer-
schema, alle drie bewerkingen, letterlijk filteren, velden met aanhalingstekens, behouden
tekenreekswaarden, lege resultaten, ongeldige invoer, exacte limieten en limiet-
overschrijdingen, en de gedocumenteerde client. Een test op het ruwe protocol controleert moderne
metadata, volledige resultaatenveloppen en afwijzing van niet-ondersteunde versies
zonder `initialize`.

Er is geen compilatie-/of buildstap voor deze Python-bronbestanden. Installatie,
imports, tests en een end-to-end-uitvoering van de client zijn de relevante uitvoerbare
controles; dit is geen build van een verpakte distributie.

## Referenties

Het CSV-gedrag is curriculumcode, geen ingebouwde standaardbibliotheek van MCP.
Bekijk het volgende om de SDK-API's te verkennen die hier worden gebruikt:

- [`README.md`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/README.md):
  `MCPServer`, `@mcp.tool()`, schema's afgeleid van typen en de officiële pakketnaam.
- [`src/mcp/server/mcpserver/server.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py):
  toolregistratie en serveruitvoering via stdio.
- [`src/mcp/server/mcpserver/exceptions.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/exceptions.py):
  `ToolError` voor zichtbare toepassingsfouten.
- [`src/mcp/client/client.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py):
  vastgezette clientmodus en getypeerde ontdekking/lijst/aanroepresultaten.
- [`src/mcp/client/session.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py):
  `send_discover` en `adopt`.

Protocolreferentie:
[MCP-versiebeheer en compatibiliteit](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

## Belangrijkste punten

De client ontdekt een lokale tool en roept deze aan met CSV-tekst. De server
retourneert gestructureerde resultaten, behoudt tekenreeksen en wijst ongeldige invoer af.

## Wat volgt

Ga terug naar de [communityles](../../README.md), of ga verder naar
[Lessen uit vroege adoptie](../../../07-LessonsfromEarlyAdoption/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->