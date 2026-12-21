# 📘 Opgaveløsning: Udvidelse af din Calculator MCP-server med et kvadratrodsværktøj

Denne lektion følger [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gennemfør først [Foundry Toolkit-øvelsen](../README.md) . Python
fragmentet nedenfor udvider en calculator-server; det er ikke en komplet applikation
før du tilføjer en startblok.

## Det lærer du

Registrere et kvadratrodsværktøj og håndtere negative input.

## Forudsætninger

Brug Python 3.13.17 og det miljø, der er beskrevet i
[opsætningen af Python-calculatoren](../../samples/python/README.md).

## Oversigt
I denne opgave har du forbedret din calculator MCP-server ved at tilføje et nyt værktøj, der beregner kvadratroden af et tal. Denne tilføjelse gør det muligt for din AI-agent at håndtere mere avancerede matematiske forespørgsler, såsom "Hvad er kvadratroden af 16?" eller "Beregn √49", ved hjælp af naturlige sprogprompter.

## 🛠️ Implementering af kvadratrodsværktøjet
For at tilføje denne funktionalitet definerede du en ny værktøjsfunktion i din server.py-fil. Her er implementeringen:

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

Hvis du vil køre dette eksempel som en stdio-server, skal du gemme koden som `server.py` og tilføje:

```python
if __name__ == "__main__":
    server.run()
```

Brug [opsætningen af Python-calculatoren](../../samples/python/README.md) til at oprette et
virtuelt miljø og installere den fastlåste SDK. Start `python server.py` fra
mappen, der indeholder din fil. Den venter på en MCP-klient via standard
input; den åbner ikke en webside.

## 🔍 Sådan fungerer det

- **Importér `math` modulet**: Til at udføre matematiske operationer ud over grundlæggende aritmetik har Python det indbyggede `math` modul. Dette modul indeholder en række matematiske funktioner og konstanter. Ved at importere det med `import math`får du adgang til funktioner som `math.sqrt()`, der beregner kvadratroden af et tal.
- **Funktionsdefinition**: Dekoratoren `@server.tool()` registrerer `sqrt` funktionen som et værktøj, din AI-agent kan bruge.
- **Inputparameter**: Funktionen accepterer et enkelt argument `a` af typen `float`.
- **Fejlhåndtering**: Hvis `a` er negativt, udløser funktionen en `ToolError`
  i stedet for at kalde `math.sqrt()` med en værdi, der ikke understøttes. Undersøg
  værktøjsresultatet i din klient for at se, hvordan fejlen vises.
- **Returværdi**: For ikke-negative input returnerer funktionen kvadratroden af `a` ved hjælp af Pythons indbyggede `math.sqrt()` metode.

## 🔄 Genstart af serveren
Når du har tilføjet det nye `sqrt` værktøj, er det vigtigt at genstarte din MCP-server, så agenten kan registrere og bruge den nye funktionalitet.

## 💬 Eksempelprompter til afprøvning af det nye værktøj
Her er nogle naturlige sprogprompter, du kan bruge til at afprøve kvadratrodsfunktionen:

- "Hvad er kvadratroden af 25?"
- "Beregn kvadratroden af 81."
- "Find kvadratroden af 0."
- "Hvad er kvadratroden af 2,25?"

Agenten vælger muligvis at kalde `sqrt`; undersøg værktøjskaldets detaljer for at kontrollere det.
For eksempel `sqrt(25)` returnerer `5.0`; et negativt input udløser `ToolError`.

## Fejlfinding

Hvis klienten ikke kan se `sqrt`, skal du genstarte serveren, når du har gemt dine ændringer
og kontrollere, at klienten starter den opdaterede `server.py`.

## Tjek din forståelse

Hvad sker der, hvis `sqrt` modtager et negativt tal? Den udløser `ToolError`
i stedet for at returnere et numerisk resultat.

## ✅ Opsummering
Når du har gennemført denne opgave, har du:

- Udvidet din calculator MCP-server med et nyt `sqrt` værktøj.
- Gjort det muligt for din AI-agent at håndtere kvadratrodsberegninger via naturlige sprogprompter.
- Øvet dig i at tilføje nye værktøjer og genstarte serveren for at integrere yderligere funktionalitet.

Du er velkommen til at eksperimentere videre ved at tilføje flere matematiske værktøjer, såsom potensberegning eller logaritmefunktioner, så du kan udvide din agents muligheder yderligere!

## Hvad nu

Gå tilbage til [Foundry Toolkit-lektionen](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->