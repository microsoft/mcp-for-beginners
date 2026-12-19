# Lab 3: Een weerserver bouwen en debuggen

Publiceer een getypeerde weer-tool, resource en prompt met de MCP SDK **2.3.0**,
en inspecteer het gedrag via stdio en Streamable HTTP.
Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Niveau:** Gemiddeld. **Duur:** 45–90 minuten, exclusief installatie,
downloads en cloudinrichting.

## Leerdoelen

- Invoerbeperkingen en gestructureerde tooluitvoer definiëren.
- Uitvoeringsfouten van tools onderscheiden van JSON-RPC-protocolfouten.
- Naast een tool ook een resource en prompt beschikbaar stellen.
- Een server met het huidige protocol debuggen zonder de verouderde handshake.
- Verbinding maken met een compatibele desktophost zonder uit te gaan van gegenereerde Toolkit-bestanden.

## Vereisten

Voltooi [Lab 2](../lab2/README.md). Gebruik CPython **3.13.17**, optioneel
debugpy **1.8.22**, en optioneel Inspector **2.18.0** met Node.js **26.14.0 LTS**.
Alle installatie-/en uitvoeropdrachten staan in de [README van het weervoorbeeld](code/weather_mcp/README.md).

## De server bekijken

Een MCP **tool** voert een bewerking uit, een **resource** levert gegevens die worden aangeduid met een
URI, en een **prompt** is een herbruikbare berichtsjabloon. Een schema beschrijft
de velden en beperkingen die een client kan inspecteren voordat deze een tool aanroept.

Open [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/src/server.py).
`MCPServer` is de high-level serverklasse in SDK 2.x; deze vervangt de 1.x
`FastMCP` naam. De `get_weather` functie accepteert een begrensde, niet-lege
locatie en retourneert een Pydantic- `Weather` model. De SDK genereert zowel invoer-
als uitvoerschema's en levert `structuredContent`.

De tool retourneert deterministische lesgegevens in plaats van een willekeurige weersverwachting.
Het `source` veld vermeldt dat het resultaat geen actuele weersinformatie is. Lege of alleen uit witruimte bestaande
locaties leiden tot fouten; een fout wordt niet als een geslaagde tekenreeks geretourneerd.

De `weather://guide` resource documenteert deze beperking. De `weather_report`
prompt vraagt het model deze beperking te vermelden. Vermeld en roep alle drie typen mogelijkheden aan
met Inspector; verwar een promptsjabloon niet met een instructie om
automatisch een tool uit te voeren.

## Uitvoeren en verbinden

Volg de [installatie-instructies voor het voorbeeld](code/weather_mcp/README.md#install-and-run).
Het startpunt ondersteunt `stdio`, `http`, en de `streamable-http` alias.
HTTP luistert op `http://127.0.0.1:3001/mcp`, met expliciete controles op Host/en Origin,
JSON-antwoorden en stateless verzoeken.

Voeg dit eindpunt in een Toolkit Agent Builder die het huidige protocol ondersteunt toe als een aangepaste
Streamable HTTP MCP-server en selecteer een beschikbare modelimplementatie. Vraag:
`What does the Seattle weather fixture say, and is it a live forecast?`
Controleer of het antwoord vermeldt dat de gegevens synthetisch zijn.

Als je geen goedgekeurde implementatie hebt, sla Agent Builder dan over en gebruik
Inspector of de geautomatiseerde tests hieronder. Het voorbeeld bevat geen
automatisch startprofiel voor Agent Builder.

## Debuggen en verifiëren

Gebruik de [installatie-instructies voor Inspector vanuit de broncode en CLI-opdrachten](../inspector/README.md).
Ontdek de server en vermeld de tools/resources/en prompts, roep `get_weather`aan, lees
`weather://guide`en haal op `weather_report` met een locatieargument.
Inspecteer de gestructureerde toolinhoud en beschikbare cachehints. De CLI van Inspector
laat mogelijk de wire-envelope van `resultType: "complete"`.
Verwacht voor Seattle `temperature_c` 21, `condition` `Sunny`en een `source`
die het resultaat aanduidt als een testfixture. Dezelfde waarden vormen geen
weersverwachting voor een stad.

De [debuginstructies voor het voorbeeld](code/weather_mcp/README.md#debug-and-test)
starten debugpy alleen op loopback. Stel een breakpoint in `get_weather`, koppel
VS Code en roep deze aan vanuit je client. Dat een debuggerproces start, bewijst niet
dat een visuele host verbinding heeft gemaakt.

Voer vanuit de validatieomgeving in de hoofdmap van de module het volgende uit:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Dit zijn echte SDK-routes, geen aanroepen van alleen de Python-functie. Tests omvatten
huidige metadata en routeringsheaders, resources/prompts, ongeldige invoer,
een fout bij een ontbrekende resource `-32602`, en onafhankelijke HTTP-verzoeken zonder
initialisatie of sessie-ID.

## Controleren en problemen oplossen

Waarom zowel een tool als een resource aanbieden? De tool retourneert een gestructureerde
waarneming voor een locatie; de resource legt uit hoe je die interpreteert. De
prompt is een sjabloon en roept zelf de tool niet aan. Een lege locatie is
een fout, geen weersverwachting.

Als de HTTP-poort bezet is of Inspector geen verbinding kan maken, stop dan de andere listener
en controleer de URL en het transport in de
[probleemoplossing voor het voorbeeld](code/weather_mcp/README.md#troubleshooting).

Je hebt alle drie typen mogelijkheden en hun beperkingen verkend. Keer terug naar
[de vorige les: Lab 2](../lab2/README.md), of ga verder naar
[Lab 4: Een ontwikkelworkflow automatiseren](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->