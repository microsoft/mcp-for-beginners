# 📘 Riešenie zadania: Rozšírenie servera Calculator MCP o nástroj na výpočet druhej odmocniny

Táto lekcia vychádza zo špecifikácie [špecifikácia MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Najprv dokončite [cvičenie Foundry Toolkit](../README.md) . Python
fragment nižšie rozširuje server kalkulačky; nejde o úplnú aplikáciu
kým nepridáte blok na spustenie.

## Čo sa naučíte

Zaregistrujete nástroj na výpočet druhej odmocniny a ošetríte záporné vstupy.

## Predpoklady

Použite Python 3.13.17 a prostredie opísané v dokumente
[nastavenie kalkulačky v Pythone](../../samples/python/README.md).

## Prehľad
V tomto zadaní ste rozšírili svoj server MCP kalkulačky pridaním nového nástroja na výpočet druhej odmocniny čísla. Vďaka tomu môže váš agent AI spracovať aj pokročilejšie matematické otázky, napríklad „Aká je druhá odmocnina zo 16?“ alebo „Vypočítaj √49“, zadané v prirodzenom jazyku.

## 🛠️ Implementácia nástroja na výpočet druhej odmocniny
Ak chcete pridať túto funkciu, definujte v súbore server.py novú funkciu nástroja. Jej implementácia vyzerá takto:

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

Ak chcete tento príklad spustiť ako server stdio, uložte kód ako `server.py` a pridajte:

```python
if __name__ == "__main__":
    server.run()
```

Použite [nastavenie kalkulačky v Pythone](../../samples/python/README.md) na vytvorenie
virtuálneho prostredia a nainštalovanie pripnutej verzie SDK. Spustite ho `python server.py` z
adresára obsahujúceho váš súbor. Čaká na klienta MCP na štandardnom
vstupe; neotvára webovú stránku.

## 🔍 Ako to funguje

- **Importujte `math` modul**: Na vykonávanie matematických operácií nad rámec základnej aritmetiky poskytuje Python vstavaný `math` modul. Tento modul obsahuje rôzne matematické funkcie a konštanty. Jeho importovaním pomocou `import math`, získate prístup k funkciám, ako je `math.sqrt()`, ktorá počíta druhú odmocninu čísla.
- **Definícia funkcie**: Dekorátor `@server.tool()` registruje funkciu `sqrt` ako nástroj dostupný vášmu agentovi AI.
- **Vstupný parameter**: Funkcia prijíma jeden argument `a` typu `float`.
- **Spracovanie chýb**: Ak `a` je záporné, funkcia vyvolá výnimku `ToolError`
  namiesto volania `math.sqrt()` s nepodporovanou hodnotou. Skontrolujte
  výsledok nástroja vo svojom klientovi, aby ste zistili, ako zobrazuje chybu.
- **Návratová hodnota**: Pre nezáporné vstupy funkcia vráti druhú odmocninu z `a` pomocou vstavanej funkcie Pythonu `math.sqrt()` metódy.

## 🔄 Reštartovanie servera
Po pridaní nového `sqrt` nástroja je nevyhnutné reštartovať server MCP, aby agent rozpoznal a mohol využívať novú funkciu.

## 💬 Príklady pokynov na otestovanie nového nástroja
Tu je niekoľko pokynov v prirodzenom jazyku, ktorými môžete otestovať výpočet druhej odmocniny:

- „Aká je druhá odmocnina z 25?“
- „Vypočítaj druhú odmocninu z 81.“
- „Nájdi druhú odmocninu z 0.“
- „Aká je druhá odmocnina z 2,25?“

Agent sa môže rozhodnúť zavolať `sqrt`; skontrolujte podrobnosti volania nástroja.
Napríklad, `sqrt(25)` vracia `5.0`; záporný vstup vyvolá `ToolError`.

## Riešenie problémov

Ak klient nevidí `sqrt`, po uložení zmien reštartujte server
a skontrolujte, či klient spúšťa aktualizovaný `server.py`.

## Overte si, čo ste sa naučili

Čo sa stane, ak `sqrt` dostane záporné číslo? Vyvolá `ToolError`
namiesto vrátenia číselného výsledku.

## ✅ Zhrnutie
Dokončením tohto zadania ste:

- Rozšírili server MCP kalkulačky o nový `sqrt` nástroj.
- Umožnili agentovi AI počítať druhé odmocniny pomocou pokynov v prirodzenom jazyku.
- Precvičili pridávanie nových nástrojov a reštartovanie servera na integráciu ďalších funkcií.

Pokojne ďalej experimentujte pridaním ďalších matematických nástrojov, napríklad umocňovania alebo logaritmických funkcií, a rozširujte tak možnosti svojho agenta!

## Čo ďalej

Vráťte sa na [lekciu Foundry Toolkit](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->