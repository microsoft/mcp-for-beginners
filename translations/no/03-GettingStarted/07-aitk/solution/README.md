# 📘 Løsningsforslag: Utvid kalkulator-MCP-serveren med et verktøy for kvadratrot

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Fullfør [Foundry Toolkit-øvelsen](../README.md) først. Python-
fragmentet nedenfor utvider en kalkulatorserver; det er ikke et komplett program
før du legger til en oppstartsblokk.

## Dette lærer du

Registrere et verktøy for kvadratrot og håndtere negative inndata.

## Forutsetninger

Bruk Python 3.13.17 og miljøet som er beskrevet i
[oppsettet for Python-kalkulatoren](../../samples/python/README.md).

## Oversikt
I denne oppgaven forbedret du kalkulator-MCP-serveren ved å legge til et nytt verktøy som beregner kvadratroten av et tall. Med dette tillegget kan AI-agenten håndtere mer avanserte matematiske spørsmål, for eksempel «Hva er kvadratroten av 16?» eller «Beregn √49», ved hjelp av instruksjoner på naturlig språk.

## 🛠️ Implementere verktøyet for kvadratrot
For å legge til denne funksjonaliteten definerte du en ny verktøyfunksjon i filen server.py. Her er implementasjonen:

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

Hvis du vil kjøre dette eksemplet som en stdio-server, lagrer du koden som `server.py` og legger til:

```python
if __name__ == "__main__":
    server.run()
```

Bruk [oppsettet for Python-kalkulatoren](../../samples/python/README.md) for å opprette et
virtuelt miljø og installere den låste SDK-versjonen. Start `python server.py` fra
katalogen som inneholder filen din. Den venter på en MCP-klient via standard
inndata; den åpner ikke en nettside.

## 🔍 Slik fungerer det

- **Importer `math` modulen**: For å utføre matematiske operasjoner utover grunnleggende aritmetikk har Python den innebygde `math` modulen. Denne modulen inneholder en rekke matematiske funksjoner og konstanter. Når du importerer den ved hjelp av `import math`, får du tilgang til funksjoner som `math.sqrt()`, som beregner kvadratroten av et tall.
- **Funksjonsdefinisjon**: Dekoratøren `@server.tool()` registrerer `sqrt` funksjonen som et verktøy AI-agenten kan bruke.
- **Inndataparameter**: Funksjonen tar imot ett argument `a` av typen `float`.
- **Feilhåndtering**: Hvis `a` er negativ, utløser funksjonen en `ToolError`
  i stedet for å kalle `math.sqrt()` med en verdi som ikke støttes. Undersøk
  verktøyresultatet i klienten for å se hvordan feilen vises.
- **Returverdi**: For ikke-negative inndata returnerer funksjonen kvadratroten av `a` ved hjelp av Pythons innebygde `math.sqrt()` metode.

## 🔄 Starte serveren på nytt
Etter at du har lagt til det nye `sqrt` verktøyet, er det viktig å starte MCP-serveren på nytt, slik at agenten gjenkjenner og kan bruke den nye funksjonaliteten.

## 💬 Eksempelspørsmål for å teste det nye verktøyet
Her er noen instruksjoner på naturlig språk du kan bruke til å teste kvadratrotfunksjonaliteten:

- «Hva er kvadratroten av 25?»
- «Beregn kvadratroten av 81.»
- «Finn kvadratroten av 0.»
- «Hva er kvadratroten av 2,25?»

Agenten kan velge å kalle `sqrt`; undersøk detaljene for verktøykallet for å kontrollere dette.
For eksempel `sqrt(25)` returnerer `5.0`; et negativt inndata utløser `ToolError`.

## Feilsøking

Hvis klienten ikke ser `sqrt`, starter du serveren på nytt etter at du har lagret endringene
og kontrollerer at klienten starter den oppdaterte `server.py`.

## Sjekk forståelsen din

Hva skjer hvis `sqrt` mottar et negativt tall? Den utløser `ToolError`
i stedet for å returnere en numerisk verdi.

## ✅ Oppsummering
Når du fullførte denne oppgaven, har du:

- Utvidet kalkulator-MCP-serveren med et nytt verktøy for `sqrt` .
- Gjort det mulig for AI-agenten å beregne kvadratrøtter ut fra instruksjoner på naturlig språk.
- Øvd på å legge til nye verktøy og starte serveren på nytt for å integrere mer funksjonalitet.

Eksperimenter gjerne videre ved å legge til flere matematiske verktøy, for eksempel potensregning eller logaritmiske funksjoner, for å fortsette å utvide agentens funksjonalitet!

## Hva nå

Gå tilbake til [Foundry Toolkit-leksjonen](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->