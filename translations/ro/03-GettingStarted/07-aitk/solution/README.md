# 📘 Soluția temei: Extinderea serverului MCP pentru calculator cu un instrument de rădăcină pătrată

Această lecție vizează [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Finalizează mai întâi [exercițiul Foundry Toolkit](../README.md) . Fragmentul Python
de mai jos extinde un server de calculator; nu este o aplicație completă
până când adaugi un bloc de pornire.

## Ce vei învăța

Înregistrează un instrument de calculare a rădăcinii pătrate și gestionează valorile negative.

## Cerințe preliminare

Folosește Python 3.13.17 și mediul descris în
[Configurarea calculatorului Python](../../samples/python/README.md).

## Prezentare generală
În această temă, ai îmbunătățit serverul MCP pentru calculator adăugând un instrument nou, care calculează rădăcina pătrată a unui număr. Această adăugare îi permite agentului AI să răspundă la întrebări matematice mai complexe, precum „Care este rădăcina pătrată a lui 16?” sau „Calculează √49”, folosind solicitări în limbaj natural.

## 🛠️ Implementarea instrumentului de rădăcină pătrată
Pentru a adăuga această funcționalitate, ai definit o funcție nouă de instrument în fișierul server.py. Iată implementarea:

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

Pentru a rula acest exemplu ca server stdio, salvează codul ca `server.py` și adaugă:

```python
if __name__ == "__main__":
    server.run()
```

Folosește [Configurarea calculatorului Python](../../samples/python/README.md) pentru a crea un
mediu virtual și a instala SDK-ul cu versiunea fixată. Pornește `python server.py` din
directorul care conține fișierul. Așteaptă un client MCP la intrarea standard
; nu deschide o pagină web.

## 🔍 Cum funcționează

- **Importă modulul `math` modul**: Pentru a efectua operații matematice dincolo de aritmetica de bază, Python oferă modulul încorporat `math` modul. Acesta include o varietate de funcții și constante matematice. Importându-l cu `import math`, obții acces la funcții precum `math.sqrt()`, care calculează rădăcina pătrată a unui număr.
- **Definirea funcției**: Decoratorul `@server.tool()` înregistrează funcția `sqrt` ca instrument accesibil agentului tău AI.
- **Parametru de intrare**: Funcția acceptă un singur argument `a` de tip `float`.
- **Tratarea erorilor**: Dacă `a` este negativ, funcția generează o excepție de tip `ToolError`
  în loc să apeleze `math.sqrt()` cu o valoare neacceptată. Inspectează rezultatul instrumentului în clientul tău pentru a vedea cum este prezentată eroarea.
  Valoare returnată
- **Pentru intrări nenegative, funcția returnează rădăcina pătrată a**: folosind metoda încorporată în Python `a` metoda `math.sqrt()` .

## Repornirea serverului
După adăugarea noului `sqrt` instrument, este esențial să repornești serverul MCP pentru ca agentul să recunoască și să poată utiliza funcționalitatea nou-adăugată.

## 💬 Exemple de solicitări pentru testarea noului instrument
Iată câteva solicitări în limbaj natural pe care le poți folosi pentru a testa funcționalitatea de calculare a rădăcinii pătrate:

- „Care este rădăcina pătrată a lui 25?”
- „Calculează rădăcina pătrată a lui 81.”
- „Găsește rădăcina pătrată a lui 0.”
- „Care este rădăcina pătrată a lui 2,25?”

Agentul poate alege să invoce `sqrt`; inspectează detaliile apelului instrumentului pentru a verifica.
De exemplu, `sqrt(25)` returnează `5.0`; pentru o valoare negativă, se generează `ToolError`.

## Depanare

Dacă clientul nu vede `sqrt`, repornește serverul după ce salvezi modificările
și verifică dacă clientul lansează versiunea actualizată a `server.py`.

## Verifică-ți înțelegerea

Ce se întâmplă dacă `sqrt` primește un număr negativ? Generează `ToolError`
în loc să returneze un rezultat numeric.

## ✅ Rezumat
Prin finalizarea acestei teme, ai:

- Extins serverul MCP pentru calculator cu un instrument nou de `sqrt` rădăcină pătrată.
- Permis agentului AI să efectueze calcule de rădăcini pătrate prin solicitări în limbaj natural.
- Exersat adăugarea de instrumente noi și repornirea serverului pentru a integra funcționalități suplimentare.

Simte-te liber să experimentezi în continuare, adăugând alte instrumente matematice, precum ridicarea la putere sau funcții logaritmice, pentru a îmbunătăți și mai mult capacitățile agentului!

## Ce urmează

Revino la [lecția Foundry Toolkit](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->