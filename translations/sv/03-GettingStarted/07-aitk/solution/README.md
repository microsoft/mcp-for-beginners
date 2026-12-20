# 📘 Lösning på uppgiften: Utöka din Calculator MCP-server med ett verktyg för kvadratrötter

Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gör först [Foundry Toolkit-övningen](../README.md) Python-
fragmentet nedan utökar en kalkylatorserver; det är inte ett komplett program
förrän du har lagt till ett startblock.

## Det här får du lära dig

Registrera ett verktyg för kvadratrötter och hantera negativa indata.

## Förkunskaper

Använd Python 3.13.17 och miljön som beskrivs i
[konfigurationen av Python-kalkylatorn](../../samples/python/README.md).

## Översikt
I den här uppgiften förbättrade du din Calculator MCP-server genom att lägga till ett nytt verktyg som beräknar kvadratroten ur ett tal. Det här tillägget gör det möjligt för din AI-agent att hantera mer avancerade matematiska frågor, till exempel ”Vad är kvadratroten ur 16?” eller ”Beräkna √49”, med hjälp av naturliga språkprompter.

## 🛠️ Implementera verktyget för kvadratrötter
För att lägga till den här funktionen definierade du en ny verktygsfunktion i filen server.py. Här är implementationen:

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

Om du vill köra det här exemplet som en stdio-server sparar du koden som `server.py` och lägger till:

```python
if __name__ == "__main__":
    server.run()
```

Använd [konfigurationen av Python-kalkylatorn](../../samples/python/README.md) för att skapa en
virtuell miljö och installera den låsta SDK-versionen. Starta `python server.py` från
katalogen som innehåller filen. Den väntar på en MCP-klient på standard-
indata; den öppnar ingen webbsida.

## 🔍 Så fungerar det

- **Importera modulen `math` -modulen**: För att utföra matematiska operationer utöver grundläggande aritmetik tillhandahåller Python den inbyggda `math` -modulen. Den innehåller en mängd matematiska funktioner och konstanter. Genom att importera den med `import math`får du tillgång till funktioner som `math.sqrt()`, som beräknar kvadratroten ur ett tal.
- **Funktionsdefinition**: Dekoratorn `@server.tool()` registrerar `sqrt` funktionen som ett verktyg som din AI-agent kan använda.
- **Indataparameter**: Funktionen tar emot ett enda argument `a` av typen `float`.
- **Felhantering**: Om `a` är negativt utlöser funktionen ett `ToolError`
  i stället för att anropa `math.sqrt()` med ett värde som inte stöds. Granska
  verktygsresultatet i klienten för att se hur felet visas.
- **Returvärde**: För icke-negativa indatavärden returnerar funktionen kvadratroten ur `a` med Pythons inbyggda `math.sqrt()` metod.

## 🔄 Starta om servern
När du har lagt till det nya `sqrt` verktyget är det viktigt att starta om MCP-servern så att agenten känner igen och kan använda den nya funktionen.

## 💬 Exempelprompter för att testa det nya verktyget
Här är några naturliga språkprompter som du kan använda för att testa funktionen för kvadratrötter:

- ”Vad är kvadratroten ur 25?”
- ”Beräkna kvadratroten ur 81.”
- ”Hitta kvadratroten ur 0.”
- ”Vad är kvadratroten ur 2,25?”

Agenten kan välja att anropa `sqrt`; granska verktygsanropsinformationen för att kontrollera.
Till exempel `sqrt(25)` returnerar `5.0`; ett negativt indatavärde utlöser `ToolError`.

## Felsökning

Om klienten inte ser `sqrt`, starta om servern när du har sparat ändringarna
och kontrollera att klienten startar den uppdaterade `server.py`.

## Kontrollera dina kunskaper

Vad händer om `sqrt` tar emot ett negativt tal? Den utlöser `ToolError`
i stället för att returnera ett numeriskt resultat.

## ✅ Sammanfattning
När du har slutfört den här uppgiften har du:

- Utökat din Calculator MCP-server med ett nytt verktyg för `sqrt` .
- Gjort det möjligt för din AI-agent att hantera beräkningar av kvadratrötter med naturliga språkprompter.
- Övat på att lägga till nya verktyg och starta om servern för att integrera ytterligare funktioner.

Experimentera gärna vidare genom att lägga till fler matematiska verktyg, till exempel exponentiering eller logaritmiska funktioner, för att fortsätta utöka agentens förmågor!

## Vad händer härnäst

Gå tillbaka till [Foundry Toolkit-lektionen](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->