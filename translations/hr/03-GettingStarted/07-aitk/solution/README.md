# 📘 Rješenje zadatka: Proširivanje MCP poslužitelja kalkulatora alatom za kvadratni korijen

Ova je lekcija usklađena sa specifikacijom [specifikacije MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Najprije dovršite [vježbu Foundry Toolkita](../README.md) najprije. Sljedeći Pythonov
fragment u nastavku proširuje poslužitelj kalkulatora; to nije potpuna aplikacija
dok ne dodate blok za pokretanje.

## Što ćete naučiti

Registrirati alat za izračun kvadratnog korijena i obraditi negativne ulazne vrijednosti.

## Preduvjeti

Upotrijebite Python 3.13.17 i okruženje opisano u dokumentu
[Postavljanje Pythonova kalkulatora](../../samples/python/README.md).

## Pregled
U ovom ste zadatku poboljšali MCP poslužitelj kalkulatora dodavanjem novog alata za izračun kvadratnog korijena broja. To omogućuje vašem agentu umjetne inteligencije da obrađuje naprednije matematičke upite, kao što su „Koliki je kvadratni korijen od 16?” ili „Izračunaj √49”, koristeći upite na prirodnom jeziku.

## 🛠️ Implementacija alata za kvadratni korijen
Da biste dodali tu funkcionalnost, definirali ste novu funkciju alata u datoteci server.py. Evo implementacije:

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

Da biste ovaj primjer pokrenuli kao stdio poslužitelj, spremite kod pod nazivom `server.py` i dodajte:

```python
if __name__ == "__main__":
    server.run()
```

Upotrijebite upute za [Postavljanje Pythonova kalkulatora](../../samples/python/README.md) da biste izradili
virtualno okruženje i instalirali fiksiranu verziju SDK-a. Pokrenite `python server.py` iz
direktorija koji sadrži vašu datoteku. Čeka MCP klijenta na standardnom
ulazu; ne otvara web-stranicu.

## 🔍 Kako funkcionira

- **Uvezite `math` modul**: Za izvođenje matematičkih operacija koje nadilaze osnovne aritmetičke operacije, Python nudi ugrađeni `math` modul. Taj modul sadrži razne matematičke funkcije i konstante. Uvozom modula pomoću `import math`dobivate pristup funkcijama kao što je `math.sqrt()`koja izračunava kvadratni korijen broja.
- **Definicija funkcije**: Dekorator `@server.tool()` registrira funkciju `sqrt` kao alat dostupan vašem agentu umjetne inteligencije.
- **Ulazni parametar**: Funkcija prihvaća jedan argument `a` vrste `float`.
- **Obrada pogrešaka**: Ako je `a` negativan, funkcija izaziva iznimku `ToolError`
  umjesto da pozove `math.sqrt()` s nepodržanom vrijednošću. Pregledajte rezultat alata
  u klijentu da biste vidjeli kako prikazuje pogrešku.
- **Povratna vrijednost**: Za nenegativne ulazne vrijednosti funkcija vraća kvadratni korijen vrijednosti `a` pomoću ugrađene Pythonove metode `math.sqrt()` .

## 🔄 Ponovno pokretanje poslužitelja
Nakon dodavanja novog alata `sqrt` važno je ponovno pokrenuti MCP poslužitelj kako bi agent prepoznao novu funkcionalnost i mogao je upotrebljavati.

## 💬 Primjeri upita za testiranje novog alata
Evo nekoliko upita na prirodnom jeziku kojima možete testirati funkcionalnost izračuna kvadratnog korijena:

- „Koliki je kvadratni korijen od 25?”
- „Izračunaj kvadratni korijen od 81.”
- „Pronađi kvadratni korijen od 0.”
- „Koliki je kvadratni korijen od 2,25?”

Agent može odlučiti pozvati `sqrt`; pregledajte pojedinosti poziva alata da biste provjerili.
Na primjer, `sqrt(25)` vraća `5.0`; negativna ulazna vrijednost izaziva iznimku `ToolError`.

## Otklanjanje poteškoća

Ako klijent ne vidi `sqrt`, nakon spremanja promjena ponovno pokrenite poslužitelj
i provjerite pokreće li klijent ažuriranu verziju `server.py`.

## Provjerite svoje razumijevanje

Što se događa ako funkcija `sqrt` primi negativan broj? Izaziva iznimku `ToolError`
umjesto da vrati brojčani rezultat.

## ✅ Sažetak
Dovršetkom ovog zadatka:

- Proširili ste MCP poslužitelj kalkulatora novim alatom za `sqrt` izračun.
- Omogućili ste agentu umjetne inteligencije da obrađuje izračune kvadratnog korijena putem upita na prirodnom jeziku.
- Vježbali ste dodavanje novih alata i ponovno pokretanje poslužitelja radi uključivanja dodatnih funkcionalnosti.

Slobodno nastavite eksperimentirati dodavanjem drugih matematičkih alata, primjerice za potenciranje ili logaritamske funkcije, kako biste dodatno unaprijedili mogućnosti svojeg agenta!

## Što slijedi

Vratite se na lekciju [Foundry Toolkita](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->