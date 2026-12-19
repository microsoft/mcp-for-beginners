# Python MCP-client

Deze les behandelt [de MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Voer een client uit die een lokale MCP-server start en ermee communiceert.

## Wat je leert

Ontdek de mogelijkheden van de server, lees een resource en roep een tool aan.

## Vereisten

Gebruik CPython **3.13.17** en **mcp==2.3.0**.

## Instellen en uitvoeren

Vanuit deze map:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

Op macOS of Linux activeer je met `source .venv/bin/activate`.
De client start `server.py` via stdio met `sys.executable`, en ontdekt
de server, geeft tools en resources weer, leest `greeting://World`, en roept aan
`add(1, 7)`. Het resultaat van de tool is `{"result": 8}`.
Stdio betekent dat de processen berichten uitwisselen via standaardinvoer en -uitvoer;
`sys.executable` identificeert de Python-interpreter die de client uitvoert.

## Wat je leert

`Client(..., mode="2026-07-28")` voorkomt automatische terugval op een verouderde
handshake (een initiële uitwisseling voor protocolonderhandeling). De pinmodus slaat een
synthetisch ontdekkingsresultaat op: een waarde die
lokaal wordt gegenereerd in plaats van van de server ontvangen. Daardoor
`session.discover()` kan worden geretourneerd zonder contact op te nemen met de server. De client
gebruikt expliciet `send_discover("2026-07-28")`, valideert `DiscoverResult`, en
neemt het geretourneerde resultaat over voor volgende aanvragen.
Getypeerde resultaatobjecten bieden `.tools`, `.resources`, en `.resource_templates`;
het zijn geen kale lijsten.

Voer vanuit de hoofdmap van de repository de
[gedeelde Python-tests](../../../tests/python/README.md).
Deze voeren de client ook uit vanuit een andere werkmap.

Zie voor een optionele lokale oefening in code zoeken
[code zoeken via stdio](./code-lookup/README.md). Dit laat het verschil zien
tussen het selecteren van een map, procesmachtigingen en blootstelling van modelgegevens.

Bronpatroon: [officiële SDK-clienttransports](https://py.sdk.modelcontextprotocol.io/client/transports/).

## Problemen oplossen

Als de client niet kan importeren `mcp`, activeer dan de omgeving waarin je
de vereisten hebt geïnstalleerd. Als detectie mislukt, controleer dan de foutuitvoer en verifieer of de
client- en serverbestanden aanwezig zijn in deze oplossingsmap.

## Controleer je begrip

Waarom stuurt deze client een expliciet discoveryverzoek? Alleen de vastgepinde modus kan
een synthetisch resultaat uit de cache retourneren in plaats van contact op te nemen met de server.

## Samenvatting

De client start een server, ontdekt de mogelijkheden ervan en roept een tool aan.

## Wat nu?

Ga verder met de [LLM-clientles](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->