# 📘 Soluția temei: Extinderea serverului MCP de calculator cu un instrument pentru rădăcina pătrată

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Finalizează mai întâi [exercițiul Foundry Toolkit](../README.md) . Fragmentul Python
de mai jos extinde un server de calculator; nu este o aplicație completă
până când adaugi un bloc de pornire.

## Ce vei învăța

Înregistrează un instrument pentru rădăcina pătrată și gestionează valorile negative.

## Cerințe preliminare

Folosește Python 3.13.17 și mediul descris în
[configurarea calculatorului Python](../../samples/python/README.md).

## Prezentare generală
În această temă, ți-ai îmbunătățit serverul MCP de calculator adăugând un instrument nou care calculează rădăcina pătrată a unui număr. Această adăugire îi permite agentului tău AI să răspundă la întrebări matematice mai complexe, precum „Care este rădăcina pătrată din 16?” sau „Calculează √49”, folosind solicitări în limbaj natural.

## 🛠️ Implementarea instrumentului pentru rădăcina pătrată
Pentru a adăuga această funcționalitate, ai definit o funcție nouă pentru instrument în fișierul server.py. Iată implementarea:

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

Folosește [configurarea calculatorului Python](../../samples/python/README.md) pentru a crea un
mediu virtual și a instala SDK-ul cu versiunea fixată. Pornește `python server.py` din
directorul care conține fișierul. Așteaptă un client MCP la intrarea standard
; nu deschide o pagină web.

## 🔍 Cum funcționează

- **Importă modulul `math` modul**: Pentru a efectua operații matematice mai complexe decât aritmetica de bază, Python oferă modulul încorporat `math` Acest modul include o varietate de funcții și constante matematice. Importându-l cu `import math`, ai acces la funcții precum `math.sqrt()`, care calculează rădăcina pătrată a unui număr.
- **Definirea funcției**: Decoratorul `@server.tool()` înregistrează funcția `sqrt` ca instrument accesibil agentului tău AI.
- **Parametrul de intrare**: Funcția acceptă un singur argument `a` de tipul `float`.
- **Gestionarea erorilor**: Dacă `a` este negativă, funcția generează o `ToolError`
  în loc să apeleze `math.sqrt()` cu o valoare neacceptată. Verifică rezultatul instrumentului în clientul tău pentru a vedea cum este prezentată eroarea.
  Verifică rezultatul instrumentului în clientul tău pentru a vedea cum este prezentată eroarea.
- **Valoarea returnată**: Pentru valori de intrare nenegative, funcția returnează rădăcina pătrată a lui `a` folosind metoda încorporată `math.sqrt()` din Python.

## 🔄 Repornirea serverului
După ce adaugi noul instrument `sqrt` , este esențial să repornești serverul MCP, astfel încât agentul să recunoască și să poată folosi noua funcționalitate.

## 💬 Exemple de solicitări pentru testarea noului instrument
Iată câteva solicitări în limbaj natural pe care le poți folosi pentru a testa funcționalitatea de calculare a rădăcinii pătrate:

- „Care este rădăcina pătrată din 25?”
- „Calculează rădăcina pătrată din 81.”
- „Găsește rădăcina pătrată din 0.”
- „Care este rădăcina pătrată din 2,25?”

Agentul poate alege să invoce `sqrt`; verifică detaliile apelului instrumentului.
De exemplu, `sqrt(25)` returnează `5.0`; o valoare de intrare negativă generează `ToolError`.

## Depanare

Dacă clientul nu vede `sqrt`, repornește serverul după ce salvezi modificările
și verifică dacă clientul lansează versiunea actualizată a `server.py`.

## Verifică-ți cunoștințele

Ce se întâmplă dacă `sqrt` primește un număr negativ? Generează `ToolError`
în loc să returneze o valoare numerică.

## ✅ Rezumat
După ce ai finalizat această temă, ai:

- Extins serverul MCP de calculator cu un nou instrument de tip `sqrt` .
- Permis agentului tău AI să efectueze calcule de rădăcini pătrate pe baza solicitărilor în limbaj natural.
- Exersat adăugarea de instrumente noi și repornirea serverului pentru a integra funcționalități suplimentare.

Nu ezita să experimentezi în continuare adăugând alte instrumente matematice, precum ridicarea la putere sau funcțiile logaritmice, pentru a extinde și mai mult capabilitățile agentului tău!

## Ce urmează

Revino la [lecția Foundry Toolkit](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->