# Python-hulpmiddelen met schema's registreren

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Voer een low-level Python-server uit die de argumenten van een tool beschrijft en valideert.
Een schema beschrijft de verwachte argumentnamen en -typen.

## Wat je leert

Registreer een tool met een schema en roep die aan vanuit een MCP-client.

## Vereisten

Gebruik CPython **3.13.17** en **mcp==2.3.0**.

## Instellen en uitvoeren

Voer vanuit deze map het volgende uit:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

Activeer de omgeving op macOS of Linux met `source .venv/bin/activate`.
De client start de low-level stdio-server en roept `add(5, 3)`.
De uitvoer vermeldt de `add` tool en de resultaatinhoud bevat `8.0`.

## Wat je leert

`tools/schema.py` definieert het invoermodel met Pydantic, een Python-bibliotheek die gegevens
valideert;
`tools/add.py` koppelt het schema aan de bijbehorende handler. De server biedt de
volledige `model_json_schema()` in plaats van zelf een schema met informatieverlies opnieuw op te bouwen.
Het registreert SDK `on_*` handlers en retourneert toolfouten bij ongeldige invoer.

Voer de [gedeelde Python-tests](../../../tests/python/README.md) vanuit de
hoofdmap van de repository uit. Ze controleren de ontdekking, geldige en ongeldige aanroepen, lijst
stabiliteit en uitvoering door de client buiten deze map.

Bronpatroon: [officiële low-level serverhandleiding](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Probleemoplossing

Als Python `mcp` of `pydantic`niet kan importeren, activeer dan de virtuele omgeving en
voer `python -m pip install -r requirements.txt` opnieuw uit vanuit deze map.

## Controleer je begrip

Waarom een volledig invoerschema aanleveren? Het vertelt clients welke argumenten de tool
accepteert en maakt validatie mogelijk.

## Samenvatting

De server valideert toolargumenten aan de hand van een schema en verwerkt elke aanroep.

## Wat nu?

Ga terug naar de [les over geavanceerde servers](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->