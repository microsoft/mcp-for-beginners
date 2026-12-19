# Toolontwerp in Python

> Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bouw een orderdesk met tools waaruit een model kan kiezen en die een client kan
controleren voordat die ze vertrouwt. Lees het [lesoverzicht](../../README.md) eerst.

## Vereisten en installatie

Gebruik Python 3.13.17. In deze map:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Op macOS/Linux, activeer met `source .venv/bin/activate` in plaats daarvan.
`requirements.txt` legt MCP SDK 2.3.0 vast, plus Pydantic en de `jsonschema`
versies waarnaar het deze vastzet, zodat gegenereerde schema's en de hashes in
`tool_pins.json` stabiel blijven.

## Voer uit

```powershell
python -W error demo.py
python pin_tools.py --check
```

De demo maakt verbinding met `server.py` en `untrusted_server.py` in hetzelfde proces en drukt
een JSON-rapport af. Vergelijk dit met de [verwachte uitvoer](../../README.md#run-the-lab).
De controle van de vastgezette versies drukt `All 4 tool definitions match their pins.` af en eindigt met
code 0. De uitvoering eindigt met code 1 als een tooldefinitie of de volgorde van de tools is gewijzigd.

Gebruik het volgende om de orderdesk via stdio uit te voeren, bijvoorbeeld met MCP Inspector:

```powershell
python server.py
```

Als je de naam, titel, beschrijving, schema's of annotaties van een tool met
opzet wijzigt, bekijk dan de nieuwe definitie en voer vervolgens uit `python pin_tools.py` om te herschrijven
`tool_pins.json`.

## Controleren

```powershell
python -W error -m unittest -v test_tool_design
```

Verwacht 37 tests die slagen. De meeste maken rechtstreeks verbinding met een server in hetzelfde proces. Eén
start `server.py` twee keer als stdio-subproces om te controleren of de lijst met tools
na een herstart hetzelfde is. De netwerktest blokkeert DNS-lookups, socketverbindingen buiten de loopback-interface en URL-opvragingen terwijl deze externe
waarden `$ref` controleert.

Als je `pytest` geïnstalleerd hebt, voert het dezelfde testsuite uit:

```powershell
python -m pytest -q test_tool_design.py
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->