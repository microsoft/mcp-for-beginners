# 📘 Uitwerking van de opdracht: je calculator-MCP-server uitbreiden met een vierkantsworteltool

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Rond eerst de [Foundry Toolkit-oefening](../README.md) af. Het Python-
fragment hieronder breidt een calculatorserver uit; het is geen volledige applicatie
totdat je een opstartblok toevoegt.

## Wat je leert

Een vierkantsworteltool registreren en negatieve invoer afhandelen.

## Vereisten

Gebruik Python 3.13.17 en de omgeving die wordt beschreven in de
[Python-calculatorinstallatie](../../samples/python/README.md).

## Overzicht
In deze opdracht heb je je calculator-MCP-server uitgebreid door een nieuwe tool toe te voegen die de vierkantswortel van een getal berekent. Dankzij deze toevoeging kan je AI-agent geavanceerdere wiskundige vragen afhandelen, zoals "Wat is de vierkantswortel van 16?" of "Bereken √49", met behulp van opdrachten in natuurlijke taal.

## 🛠️ De vierkantsworteltool implementeren
Om deze functionaliteit toe te voegen, heb je een nieuwe toolfunctie gedefinieerd in je bestand server.py. Dit is de implementatie:

```python
"""
Sample MCP Calculator Server implementation in Python.

This module demonstrates how to create a simple MCP server with calculator tools
that can perform basic arithmetic operations (add, subtract, multiply, divide).
"""

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
import math

server = MCPServer("calculator")

@server.tool()
def add(a: float, b: float) -> float:
    """Add two numbers together and return the result."""
    return a + b

@server.tool()
def subtract(a: float, b: float) -> float:
    """Subtract b from a and return the result."""
    return a - b

@server.tool()
def multiply(a: float, b: float) -> float:
    """Multiply two numbers together and return the result."""
    return a * b

@server.tool()
def divide(a: float, b: float) -> float:
    """
    Divide a by b and return the result.

    Raises:
        ToolError: If b is zero
    """
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b

@server.tool()
def sqrt(a: float) -> float:
    """
    Return the square root of a.

    Raises:
        ToolError: If a is negative.
    """
    if a < 0:
        raise ToolError("Cannot compute the square root of a negative number.")
    return math.sqrt(a)
```

Om dit voorbeeld als stdio-server uit te voeren, sla je de code op als `server.py` en voeg je het volgende toe:

```python
if __name__ == "__main__":
    server.run()
```

Gebruik de [Python-calculatorinstallatie](../../samples/python/README.md) om een
virtuele omgeving aan te maken en de vastgepinde SDK te installeren. Start `python server.py` vanuit
de map met je bestand. Het wacht op een MCP-client via standaard
invoer; er wordt geen webpagina geopend.

## 🔍 Hoe het werkt

- **Importeer de `math` module**: Voor wiskundige bewerkingen die verder gaan dan basisrekenen, biedt Python de ingebouwde `math` module. Deze module bevat diverse wiskundige functies en constanten. Door deze te importeren met `import math`, krijg je toegang tot functies zoals `math.sqrt()`, die de vierkantswortel van een getal berekent.
- **Functiedefinitie**: De `@server.tool()` decorator registreert de `sqrt` functie als een tool die toegankelijk is voor je AI-agent.
- **Invoerparameter**: De functie accepteert één argument `a` van het type `float`.
- **Foutafhandeling**: Als `a` negatief is, genereert de functie een `ToolError`
  in plaats van `math.sqrt()` aan te roepen met een niet-ondersteunde waarde. Bekijk het
  toolresultaat in je client om te zien hoe de fout wordt weergegeven.
- **Retourwaarde**: Voor niet-negatieve invoer retourneert de functie de vierkantswortel van `a` met de ingebouwde `math.sqrt()` methode van Python.

## 🔄 De server opnieuw starten
Na het toevoegen van de nieuwe `sqrt` tool is het belangrijk om je MCP-server opnieuw te starten, zodat de agent de nieuwe functionaliteit herkent en kan gebruiken.

## 💬 Voorbeeldprompts om de nieuwe tool te testen
Hier zijn enkele opdrachten in natuurlijke taal waarmee je de functionaliteit voor vierkantswortels kunt testen:

- "Wat is de vierkantswortel van 25?"
- "Bereken de vierkantswortel van 81."
- "Vind de vierkantswortel van 0."
- "Wat is de vierkantswortel van 2,25?"

De agent kan ervoor kiezen om `sqrt`aan te roepen; bekijk de details van de toolaanroep om dit te controleren.
Bijvoorbeeld: `sqrt(25)` retourneert `5.0`; bij negatieve invoer wordt `ToolError`.

## Problemen oplossen

Als de client `sqrt`niet ziet, start je de server opnieuw nadat je je wijzigingen hebt opgeslagen
en controleer je of de client de bijgewerkte `server.py`.

## Controleer je begrip

Wat gebeurt er als `sqrt` een negatief getal ontvangt? Er wordt een `ToolError`
gegenereerd in plaats van een numeriek resultaat te retourneren.

## ✅ Samenvatting
Door deze opdracht te voltooien, heb je:

- je calculator-MCP-server uitgebreid met een nieuwe `sqrt` tool.
- Je AI-agent in staat gesteld om vierkantswortels te berekenen aan de hand van opdrachten in natuurlijke taal.
- Geoefend met het toevoegen van nieuwe tools en het opnieuw starten van de server om extra functionaliteit te integreren.

Experimenteer gerust verder door meer wiskundige tools toe te voegen, zoals machtsverheffen of logaritmische functies, om de mogelijkheden van je agent verder uit te breiden!

## Wat nu

Ga terug naar de les van de [Foundry Toolkit-les](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->