# 📘 Rešitev naloge: Razširite strežnik MCP za kalkulator z orodjem za kvadratni koren

Ta lekcija je usklajena s [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Najprej dokončajte [vajo Foundry Toolkit](../README.md) najprej. Spodnji Python
odlomek razširi strežnik kalkulatorja; ni popolna aplikacija
dokler ne dodate zagonskega bloka.

## Kaj se boste naučili

Registrirati orodje za izračun kvadratnega korena in obravnavati negativne vrednosti.

## Predpogoji

Uporabite Python 3.13.17 in okolje, opisano v dokumentaciji
[za nastavitev kalkulatorja Python](../../samples/python/README.md).

## Pregled
V tej nalogi ste strežnik MCP za kalkulator razširili z novim orodjem za izračun kvadratnega korena števila. Tako lahko vaš agent z umetno inteligenco obravnava zahtevnejša matematična vprašanja, kot sta »Kolikšen je kvadratni koren iz 16?« ali »Izračunaj √49«, zastavljena v naravnem jeziku.

## 🛠️ Implementacija orodja za izračun kvadratnega korena
To funkcionalnost ste dodali tako, da ste v datoteki server.py določili novo funkcijo orodja. Njena implementacija je naslednja:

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

Če želite ta primer zagnati kot strežnik stdio, shranite kodo kot `server.py` in dodajte:

```python
if __name__ == "__main__":
    server.run()
```

Uporabite [navodila za nastavitev kalkulatorja Python](../../samples/python/README.md) za ustvarjanje
navideznega okolja in namestitev SDK-ja z določeno različico. Zaženite `python server.py` iz
imenika, v katerem je vaša datoteka. Program čaka na odjemalca MCP prek standardnega
vhoda; ne odpre spletne strani.

## 🔍 Kako deluje

- **Uvozite `math` modul**: Za izvajanje matematičnih operacij, ki presegajo osnovno aritmetiko, Python ponuja vgrajeni `math` modul. Vključuje različne matematične funkcije in konstante. Če ga uvozite z uporabo `import math`, dobite dostop do funkcij, kot je `math.sqrt()`, ki izračuna kvadratni koren števila.
- **Definicija funkcije**: Dekorator `@server.tool()` registrira funkcijo `sqrt` kot orodje, do katerega lahko dostopa vaš agent z umetno inteligenco.
- **Vhodni parameter**: Funkcija sprejme en argument `a` tipa `float`.
- **Obravnava napak**: Če je `a` negativen, funkcija sproži izjemo `ToolError`
  namesto da bi poklicala `math.sqrt()` z nepodprto vrednostjo. V odjemalcu preglejte rezultat
  orodja, da vidite, kako prikaže napako.
- **Vrnjena vrednost**: Pri nenegativnih vhodnih vrednostih funkcija vrne kvadratni koren iz `a` z uporabo vgrajene Pythonove metode `math.sqrt()` .

## 🔄 Ponovni zagon strežnika
Ko dodate novo `sqrt` orodje, morate znova zagnati strežnik MCP, da ga agent prepozna in lahko uporablja novo funkcionalnost.

## 💬 Primeri pozivov za preizkus novega orodja
Funkcionalnost za izračun kvadratnega korena lahko preizkusite z naslednjimi pozivi v naravnem jeziku:

- »Kolikšen je kvadratni koren iz 25?«
- »Izračunaj kvadratni koren iz 81.«
- »Poišči kvadratni koren iz 0.«
- »Kolikšen je kvadratni koren iz 2,25?«

Agent se lahko odloči za klic funkcije `sqrt`; podrobnosti klica orodja preglejte in to preverite.
Na primer, `sqrt(25)` vrne `5.0`; pri negativni vhodni vrednosti pa sproži izjemo `ToolError`.

## Odpravljanje težav

Če odjemalec ne zazna `sqrt`, po shranjevanju sprememb znova zaženite strežnik
in preverite, ali odjemalec zažene posodobljeno različico `server.py`.

## Preverite svoje razumevanje

Kaj se zgodi, če `sqrt` prejme negativno število? Sproži izjemo `ToolError`
namesto da bi vrnila številski rezultat.

## ✅ Povzetek
S to nalogo ste:

- razširili strežnik MCP za kalkulator z novim orodjem za `sqrt` izračun kvadratnega korena.
- Omogočili agentu z umetno inteligenco, da z pozivi v naravnem jeziku izvaja izračune kvadratnih korenov.
- Vadili dodajanje novih orodij in ponovni zagon strežnika za vključitev dodatnih funkcionalnosti.

Preizkusite lahko tudi dodajanje drugih matematičnih orodij, na primer za potenciranje ali logaritemske funkcije, in tako še naprej izboljšujete zmogljivosti svojega agenta!

## Kaj sledi

Vrnite se na lekcijo [Foundry Toolkit](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->