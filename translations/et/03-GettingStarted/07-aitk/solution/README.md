# 📘 Ülesande lahendus: kalkulaatori MCP-serveri laiendamine ruutjuure tööriistaga

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Läbi [Foundry Toolkiti harjutus](../README.md) esmalt. Allolev Pythoni
koodifragment laiendab kalkulaatoriserverit; see pole täielik rakendus
enne käivitusploki lisamist.

## Mida õpid

Registreerid ruutjuure tööriista ja käsitled negatiivseid sisendeid.

## Eeltingimused

Kasuta Python 3.13.17 ja keskkonda, mida kirjeldatakse juhendis
[Pythoni kalkulaatori seadistamine](../../samples/python/README.md).

## Ülevaade
Selles ülesandes täiustasid oma kalkulaatori MCP-serverit, lisades uue tööriista, mis arvutab arvu ruutjuure. See võimaldab sinu tehisintellekti agendil vastata keerukamatele matemaatilistele päringutele, näiteks „Mis on arvu 16 ruutjuur?“ või „Arvuta √49“, kasutades loomulikus keeles päringuid.

## 🛠️ Ruutjuure tööriista rakendamine
Selle funktsionaalsuse lisamiseks määratlesid oma failis server.py uue tööriistafunktsiooni. Rakendus on järgmine:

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

Selle näite käivitamiseks stdio-serverina salvesta kood nimega `server.py` ja lisa:

```python
if __name__ == "__main__":
    server.run()
```

Kasuta [Pythoni kalkulaatori seadistamise juhendit](../../samples/python/README.md) virtuaalkeskkonna loomiseks ja kindla versiooniga SDK installimiseks. Käivita
virtuaalkeskkond ja installi kindla versiooniga SDK. Käivita `python server.py` alates
kataloogist, mis sisaldab sinu faili. See ootab standardse
sisendi kaudu MCP-klienti; see ei ava veebilehte.

## 🔍 Kuidas see töötab

- **Impordi `math` moodul**: Põhitehetest keerukamate matemaatiliste toimingute tegemiseks pakub Python sisseehitatud `math` moodulit. See moodul sisaldab mitmesuguseid matemaatilisi funktsioone ja konstante. Selle importimisel käsuga `import math`saad kasutada selliseid funktsioone nagu `math.sqrt()`, mis arvutab arvu ruutjuure.
- **Funktsiooni määratlus**: Dekoraator `@server.tool()` registreerib `sqrt` funktsiooni tööriistana, millele sinu tehisintellekti agent pääseb juurde.
- **Sisendparameeter**: Funktsioon võtab vastu ühe argumendi `a` tüübiga `float`.
- **Vigade käsitlemine**: Kui `a` on negatiivne, väljastab funktsioon `ToolError`
  vea selle asemel, et kutsuda välja `math.sqrt()` toetamata väärtusega. Vaata oma kliendis tööriista tulemust, et näha, kuidas viga esitatakse.
  Vaata kliendis tööriista tulemust, et näha, kuidas viga esitatakse.
- **Tagastusväärtus**: Mitte-negatiivsete sisendite korral tagastab funktsioon arvu `a` ruutjuure, kasutades Pythoni sisseehitatud `math.sqrt()` meetodit.

## 🔄 Serveri taaskäivitamine
Pärast uue tööriista `sqrt` lisamist on oluline MCP-server taaskäivitada, et agent tuvastaks uue funktsionaalsuse ja saaks seda kasutada.

## 💬 Näidispäringud uue tööriista katsetamiseks
Ruutjuure funktsionaalsuse katsetamiseks võid kasutada järgmisi loomulikus keeles päringuid:

- „Mis on arvu 25 ruutjuur?“
- „Arvuta arvu 81 ruutjuur.“
- „Leia arvu 0 ruutjuur.“
- „Mis on arvu 2,25 ruutjuur?“

Agent võib otsustada välja kutsuda `sqrt`; kontrolli üksikasju tööriistakutse juures.
Näiteks `sqrt(25)` tagastab `5.0`; negatiivse sisendi korral väljastatakse `ToolError`.

## Tõrkeotsing

Kui klient ei näe `sqrt`, taaskäivita server pärast muudatuste salvestamist
ja kontrolli, et klient käivitaks värskendatud `server.py`.

## Kontrolli, kas said aru

Mis juhtub, kui `sqrt` saab negatiivse arvu? See väljastab `ToolError`
selle asemel, et tagastada arvuline tulemus.

## ✅ Kokkuvõte
Selle ülesande läbimisel tegid järgmist:

- Laiendasid oma kalkulaatori MCP-serverit uue `sqrt` tööriistaga.
- Võimaldasid oma tehisintellekti agendil arvutada ruutjuuri loomulikus keeles päringute abil.
- Harjutasid uute tööriistade lisamist ja serveri taaskäivitamist, et lisafunktsionaalsus kasutusele võtta.

Katseta julgelt ka teiste matemaatiliste tööriistade lisamisega, näiteks astendamise või logaritmifunktsioonidega, et oma agendi võimalusi veelgi täiustada!

## Mis järgmiseks

Naase [Foundry Toolkiti õppetunni juurde](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->