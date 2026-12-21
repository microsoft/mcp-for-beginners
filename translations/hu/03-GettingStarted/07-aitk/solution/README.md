# 📘 Feladatmegoldás: Bővítsd a számológép MCP-szerverét egy négyzetgyököt számító eszközzel

Ez a lecke a [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Először végezd el a [Foundry Toolkit-gyakorlatot](../README.md) . A Python
alábbi kódrészlet egy számológép-szervert bővít; önmagában nem teljes alkalmazás
mindaddig, amíg nem adsz hozzá egy indítóblokkot.

## Amit megtanulsz

Regisztrálj egy négyzetgyököt számító eszközt, és kezeld a negatív bemeneteket.

## Előfeltételek

Használd a Python 3.13.17-es verzióját és a
[Python calculator setup](../../samples/python/README.md).

## Áttekintés
Ebben a feladatban egy új, számok négyzetgyökét kiszámító eszköz hozzáadásával bővítetted a számológép MCP-szerverét. Ennek köszönhetően az AI-ügynököd természetes nyelvű kérések alapján összetettebb matematikai kérdésekre is válaszolhat, például: „Mennyi 16 négyzetgyöke?” vagy „Számítsd ki √49-et!”.

## 🛠️ A négyzetgyököt számító eszköz megvalósítása
A funkció hozzáadásához egy új eszközfüggvényt definiáltál a server.py fájlban. Íme a megvalósítás:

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

Ha ezt a példát stdio-szerverként szeretnéd futtatni, mentsd a kódot a következő néven: `server.py` és add hozzá:

```python
if __name__ == "__main__":
    server.run()
```

A [Python calculator setup](../../samples/python/README.md) segítségével hozz létre egy
virtuális környezetet, és telepítsd a rögzített SDK-verziót. Indítsd el `python server.py` onnan,
ahol a fájlod található. A program egy MCP-kliensre vár a szabványos
bemeneten; nem nyit meg weboldalt.

## 🔍 Hogyan működik

- **Importáld a `math` modult**: Az alapvető aritmetikai műveleteken túlmutató matematikai műveletekhez a Python beépített `math` modult biztosít. Ez a modul számos matematikai függvényt és konstansot tartalmaz. A `import math`használatával történő importálásával olyan függvényekhez férhetsz hozzá, mint a `math.sqrt()`, amely egy szám négyzetgyökét számítja ki.
- **Függvénydefiníció**: A `@server.tool()` dekorátor eszközként regisztrálja a `sqrt` függvényt, így az AI-ügynököd használhatja.
- **Bemeneti paraméter**: A függvény egyetlen argumentumot fogad el, a(z) `a` típusút: `float`.
- **Hibakezelés**: Ha a `a` negatív, a függvény egy `ToolError`
  hibát dob ahelyett, hogy egy nem támogatott értékkel hívná meg a `math.sqrt()` függvényt. Vizsgáld meg a
  eszköz eredményét a kliensben, hogy lásd, hogyan jeleníti meg a hibát.
- **Visszatérési érték**: Nem negatív bemenet esetén a függvény visszaadja a `a` négyzetgyökét a Python beépített `math.sqrt()` metódusával.

## 🔄 A szerver újraindítása
Az új `sqrt` eszköz hozzáadása után fontos újraindítani az MCP-szervert, hogy az ügynök felismerje és használni tudja az új funkciót.

## 💬 Példakérések az új eszköz teszteléséhez
Íme néhány természetes nyelvű kérés, amellyel tesztelheted a négyzetgyök-funkciót:

- „Mennyi 25 négyzetgyöke?”
- „Számítsd ki 81 négyzetgyökét.”
- „Keresd meg 0 négyzetgyökét.”
- „Mennyi 2,25 négyzetgyöke?”

Az ügynök úgy dönthet, hogy meghívja a `sqrt`függvényt; ellenőrizd a részleteket az eszközhívásnál.
Például a `sqrt(25)` a következő értéket adja vissza: `5.0`; negatív bemenet esetén `ToolError`.

## Hibaelhárítás

Ha a kliens nem látja a `sqrt`eszközt, a módosítások mentése után indítsd újra a szervert,
és ellenőrizd, hogy a kliens a frissített `server.py`.

## Ellenőrizd, hogy megértetted-e

Mi történik, ha a `sqrt` függvény negatív számot kap? `ToolError`
hibát dob ahelyett, hogy számértéket adna vissza.

## ✅ Összefoglalás
A feladat elvégzésével:

- Kibővítetted a számológép MCP-szerverét egy új `sqrt` eszközzel.
- Lehetővé tetted, hogy az AI-ügynököd természetes nyelvű kérések alapján négyzetgyököt számítson.
- Gyakoroltad az új eszközök hozzáadását és a szerver újraindítását további funkciók integrálásához.

Kísérletezz bátran további matematikai eszközök, például hatványozó vagy logaritmikus függvények hozzáadásával, hogy tovább bővítsd az ügynök képességeit!

## Mi következik?

Térj vissza a [Foundry Toolkit-leckéhez](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->