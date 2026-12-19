# 📘 Řešení úkolu: Rozšíření serveru MCP kalkulačky o nástroj pro druhou odmocninu

Tato lekce vychází ze specifikace [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Nejprve dokončete cvičení [Foundry Toolkit](../README.md) . Pythonový
fragment níže rozšiřuje server kalkulačky; nejde o kompletní aplikaci
dokud nepřidáte blok pro spuštění.

## Co se naučíte

Zaregistrovat nástroj pro výpočet druhé odmocniny a ošetřit záporné vstupy.

## Požadavky

Použijte Python 3.13.17 a prostředí popsané v části
[Nastavení kalkulačky v Pythonu](../../samples/python/README.md).

## Přehled
V tomto úkolu jste vylepšili server MCP kalkulačky přidáním nového nástroje, který vypočítá druhou odmocninu čísla. Díky tomu může váš agent AI zpracovávat pokročilejší matematické dotazy, například „Jaká je druhá odmocnina ze 16?“ nebo „Vypočítej √49“, zadávané v přirozeném jazyce.

## 🛠️ Implementace nástroje pro výpočet druhé odmocniny
Tuto funkci přidáte definováním nové funkce nástroje v souboru server.py. Zde je její implementace:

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

Chcete-li tento příklad spustit jako server stdio, uložte kód jako `server.py` a přidejte:

```python
if __name__ == "__main__":
    server.run()
```

Použijte [Nastavení kalkulačky v Pythonu](../../samples/python/README.md) k vytvoření
virtuálního prostředí a instalaci připnuté verze SDK. Spusťte `python server.py` z
adresáře obsahujícího váš soubor. Čeká na klienta MCP na standardním
vstupu; neotevře webovou stránku.

## 🔍 Jak to funguje

- **Importujte `math` modul**: Pro provádění matematických operací nad rámec základní aritmetiky nabízí Python vestavěný `math` modul. Obsahuje řadu matematických funkcí a konstant. Jeho importem pomocí `import math`získáte přístup k funkcím, jako je `math.sqrt()`, která počítá druhou odmocninu čísla.
- **Definice funkce**: Dekorátor `@server.tool()` registruje funkci `sqrt` jako nástroj přístupný vašemu agentovi AI.
- **Vstupní parametr**: Funkce přijímá jediný argument `a` typu `float`.
- **Ošetření chyb**: Pokud je `a` záporné, funkce vyvolá výjimku `ToolError`
  místo toho, aby zavolala `math.sqrt()` s nepodporovanou hodnotou. Prohlédněte si
  výsledek nástroje v klientovi a zjistěte, jak chybu zobrazuje.
- **Návratová hodnota**: Pro nezáporné vstupy funkce vrací druhou odmocninu z `a` pomocí vestavěné metody Pythonu `math.sqrt()` .

## 🔄 Restartování serveru
Po přidání nového `sqrt` nástroje je nezbytné restartovat server MCP, aby agent rozpoznal nově přidanou funkčnost a mohl ji využívat.

## 💬 Ukázkové dotazy pro otestování nového nástroje
Zde je několik dotazů v přirozeném jazyce, kterými můžete otestovat funkci pro výpočet druhé odmocniny:

- „Jaká je druhá odmocnina z 25?“
- „Vypočítej druhou odmocninu z 81.“
- „Najdi druhou odmocninu z 0.“
- „Jaká je druhá odmocnina z 2,25?“

Agent se může rozhodnout zavolat `sqrt`; podrobnosti volání nástroje ověřte jejich prohlédnutím.
Například `sqrt(25)` vrací `5.0`; záporný vstup vyvolá výjimku `ToolError`.

## Řešení problémů

Pokud klient nevidí `sqrt`, po uložení změn restartujte server
a zkontrolujte, zda klient spouští aktualizovaný `server.py`.

## Ověřte, co jste se naučili

Co se stane, když `sqrt` obdrží záporné číslo? Vyvolá výjimku `ToolError`
místo toho, aby vrátil číselný výsledek.

## ✅ Shrnutí
Dokončením tohoto úkolu jste:

- Rozšířili server MCP kalkulačky o nový nástroj pro `sqrt` .
- Umožnili agentovi AI zpracovávat výpočty druhé odmocniny pomocí dotazů v přirozeném jazyce.
- Procvičili přidávání nových nástrojů a restartování serveru pro začlenění dalších funkcí.

Neváhejte dále experimentovat přidáním dalších matematických nástrojů, například pro umocňování nebo výpočet logaritmů, a pokračovat tak ve vylepšování možností svého agenta!

## Co dál

Vraťte se k lekci [Foundry Toolkit](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->