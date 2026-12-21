# Low-level Python-stdio-server

Deze les richt zich op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Verken een server die MCP-toolverzoeken verwerkt via standaardinvoer en -uitvoer.
De host start de server als subprocess en wisselt JSON-RPC-berichten uit
(gestructureerde verzoeken en antwoorden) via die streams.

## Wat je leert

Gebruik low-level handlers om tools op te sommen en aanroepen te valideren.

## Vereisten

Gebruik CPython **3.13.17** en **mcp==2.3.0**.

## Instellen en uitvoeren

Voer vanuit deze map het volgende uit:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

Activeer op macOS of Linux met `source .venv/bin/activate`.
De server wacht op stdin. Verbind een moderne MCP-host met behulp van het
Python-uitvoerbare bestand van deze omgeving en het absolute pad naar `server.py`.
Houd diagnostische uitvoer op stderr: stdout bevat alleen JSON-RPC.
De server schrijft de opgegeven namen en getallen naar stderr. Gebruik niet-gevoelige
voorbeeldwaarden en controleer de logs voordat je ze deelt.

## Wat je leert

De low-level `Server` ontvangt `on_list_tools` en `on_call_tool` handlers,
geen verouderde decorators. Het biedt `add`, `multiply`, `get_greeting`, en
`get_server_info`. In tegenstelling tot `MCPServer`, moet de low-level handler
argumenten valideren; dit voorbeeld valideert elke aanroep aan de hand van het geadverteerde JSON Schema.
Het schema beschrijft de verwachte argumentnamen en -typen.
Ongeldige argumenten en onbekende tools leveren expliciete foutresultaten op.
Als je bijvoorbeeld `add` aanroept met `{"a": 5, "b": 3}` wordt de tekst `8`.

Voer de [gedeelde Python-tests](../../../tests/python/README.md) uit de
repositoryhoofdmap uit. Ze vinden het echte subprocess, roepen elke tool aan en
controleren de moderne resultaatmetadata en fouten voor niet-ondersteunde versies.

Bronpatroon: [officiële handleiding voor low-level servers](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Probeer de server

Nadat je de gedeelde testvereisten hebt geïnstalleerd, voer je dit uit vanuit de
repositoryhoofdmap in dezelfde Python-omgeving:

```sh
python -m pytest -q 03-GettingStarted/tests/python/test_protocol.py -k 05-stdio-server
```

De geselecteerde tests moeten slagen. Ze starten hun eigen subprocess voor de server, dus
stop de server in de eerste terminal wanneer je klaar bent.

## Problemen oplossen

Als imports mislukken, activeer dan de omgeving met het voorbeeld en de gedeelde
testvereisten. Als het ontdekken van tests op Windows een time-out geeft, probeer dan
`PYTHONUNBUFFERED=1` in de testterminal in te stellen voordat je de opdracht opnieuw uitvoert.
Stel dit in PowerShell in met `$env:PYTHONUNBUFFERED = "1"`.

## Test je kennis

Wat moet deze low-level handler met toolargumenten doen? Valideer ze aan de hand van
het geadverteerde schema voordat je de tool uitvoert.

## Samenvatting

De server valideert toolinvoer en wisselt MCP-berichten uit via stdio.

## Wat nu

Ga verder met [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->