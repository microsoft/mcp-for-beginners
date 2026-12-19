# Voorbeeld van een Python-calculator-MCP

Deze les is bedoeld voor [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gebruik CPython **3.13.17** en **mcp==2.3.0**.

Dit optionele voorbeeld hoort bij [je eerste server](../../01-first-server/README.md).
De server biedt vier rekenkundige tools via een lokale stdio-verbinding; er is geen
AI-service of API-sleutel nodig.

## Wat je leert

Voer een lokale calculator uit en ontdek hoe deze een ongeldige deling meldt.

## Vereisten

Neem de bovenstaande les over de eerste server door en gebruik CPython 3.13.17 met de
MCP Python SDK.

## Instellen en uitvoeren

Voer vanuit deze map het volgende uit:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python mcp_calculator_server.py
```

Activeer op macOS of Linux met `source .venv/bin/activate`.
De server wacht op JSON-RPC via stdin. Configureer een moderne MCP-host met het
Python-uitvoerbare bestand van deze omgeving en het absolute pad naar het script.
Het is normaal dat het proces op een client wacht in plaats van een webpagina weer te geven.
Druk op Ctrl+C om het proces te stoppen.

## Wat je leert en controleert

De SDK genereert schema's voor `add`, `subtract`, `multiply`, en `divide`.
Elk schema beschrijft de verwachte invoer van de tool. Bij stdio communiceren de client en de
server via standaardinvoer en -uitvoer.
Delen door nul levert `isError: true`op; het is geen resultaat dat eruitziet als een geslaagde bewerking.
Het voorbeeld gebruikt SDK-eigen ontdekking en metagegevens, geen aangepaste streamwrappers
die versies invoegen of foutantwoorden herschrijven.

Voer dit uit vanuit de hoofdmap van de repository:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
python -m pytest -q 03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Bekijk de [gedeelde testmatrix](../../tests/python/README.md) voor dekking van het wire-protocol
en de beperkingen. `test_calculator.py` kan ook onafhankelijk met pytest worden uitgevoerd.

## Problemen oplossen

Als Python `mcp`niet kan importeren, activeer dan de virtuele omgeving en installeer
`requirements.txt` vanuit de map van dit voorbeeld. Als `pytest` ontbreekt, installeer dan
de hierboven vermelde testvereisten. Een host moet de server starten als een stdio-
subproces, in plaats van verbinding te maken met een HTTP-poort.

Broncodepatroon: [officiële SDK-tools](https://py.sdk.modelcontextprotocol.io/servers/tools/).

## Controleer wat je hebt begrepen

Wat gebeurt er als de deler nul is? De tool retourneert een foutresultaat.

## Samenvatting

De lokale server biedt vier rekenkundige tools en weigert delingen door nul.

## Volgende stap

Ga verder met [je eerste client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->