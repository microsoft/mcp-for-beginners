# 📘 Užduoties sprendimas: skaičiuotuvo MCP serverio išplėtimas kvadratinės šaknies įrankiu

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pirmiausia atlikite [Foundry Toolkit pratimą](../README.md) pirmiausia. Toliau pateiktas Python
fragmentas išplečia skaičiuotuvo serverį; tai nėra visa programa
kol nepridėsite paleidimo bloko.

## Ko išmoksite

Užregistruoti kvadratinės šaknies įrankį ir apdoroti neigiamas reikšmes.

## Būtinosios sąlygos

Naudokite Python 3.13.17 ir aplinką, aprašytą
[skaičiuotuvo Python aplinkos paruošimo instrukcijose](../../samples/python/README.md).

## Apžvalga
Atlikdami šią užduotį, patobulinote savo skaičiuotuvo MCP serverį pridėdami naują įrankį, kuris apskaičiuoja skaičiaus kvadratinę šaknį. Šis papildymas leidžia jūsų DI agentui atsakyti į sudėtingesnes matematines užklausas, pavyzdžiui, „Kokia yra skaičiaus 16 kvadratinė šaknis?“ arba „Apskaičiuok √49“, naudojant natūralios kalbos užklausas.

## 🛠️ Kvadratinės šaknies įrankio įgyvendinimas
Norėdami pridėti šią funkciją, faile server.py apibrėžėte naują įrankio funkciją. Štai jos įgyvendinimas:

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

Norėdami paleisti šį pavyzdį kaip stdio serverį, išsaugokite kodą kaip `server.py` ir pridėkite:

```python
if __name__ == "__main__":
    server.run()
```

Naudokite [skaičiuotuvo Python aplinkos paruošimo instrukcijas](../../samples/python/README.md) kad sukurtumėte
virtualiąją aplinką ir įdiegtumėte nurodytą SDK versiją. Paleiskite `python server.py` iš
katalogo, kuriame yra jūsų failas. Programa laukia MCP kliento standartinėje
įvestyje; ji neatidaro tinklalapio.

## 🔍 Kaip tai veikia

- **Importuokite `math` modulį**: Norint atlikti daugiau nei pagrindinius aritmetinius veiksmus, Python turi įtaisytąjį `math` modulį. Jame yra įvairių matematinių funkcijų ir konstantų. Importavę jį naudodami `import math`, gaunate prieigą prie tokių funkcijų kaip `math.sqrt()`, kuri apskaičiuoja skaičiaus kvadratinę šaknį.
- **Funkcijos apibrėžimas**: Dekoratorius `@server.tool()` užregistruoja funkciją `sqrt` kaip įrankį, kuriuo gali naudotis jūsų DI agentas.
- **Įvesties parametras**: Funkcija priima vieną argumentą `a` tipo `float`.
- **Klaidų apdorojimas**: Jei `a` yra neigiamas, funkcija iškelia `ToolError`
  užuot iškvietusi `math.sqrt()` su nepalaikoma reikšme. Peržiūrėkite
  įrankio rezultatą kliente ir pamatysite, kaip jame pateikiama klaida.
- **Grąžinama reikšmė**: Kai įvestis neneigiama, funkcija grąžina skaičiaus `a` kvadratinę šaknį, apskaičiuotą naudojant Python įtaisytąjį `math.sqrt()` metodą.

## 🔄 Serverio paleidimas iš naujo
Pridėjus naują `sqrt` įrankį, būtina iš naujo paleisti MCP serverį, kad agentas atpažintų naują funkciją ir galėtų ja naudotis.

## 💬 Pavyzdinės užklausos naujam įrankiui išbandyti
Štai kelios natūralios kalbos užklausos, kuriomis galite išbandyti kvadratinės šaknies funkciją:

- „Kokia yra skaičiaus 25 kvadratinė šaknis?“
- „Apskaičiuok skaičiaus 81 kvadratinę šaknį.“
- „Rask skaičiaus 0 kvadratinę šaknį.“
- „Kokia yra skaičiaus 2,25 kvadratinė šaknis?“

Agentas gali pasirinkti iškviesti `sqrt`; patikrinkite iškvietimo informaciją, kad tai patvirtintumėte.
Pavyzdžiui, `sqrt(25)` grąžina `5.0`; neigiama įvesties reikšmė iškelia `ToolError`.

## Trikčių šalinimas

Jei klientas nemato `sqrt`, išsaugoję pakeitimus iš naujo paleiskite serverį
ir patikrinkite, ar klientas paleidžia atnaujintą `server.py`.

## Pasitikrinkite, ar supratote

Kas nutinka, jei `sqrt` gauna neigiamą skaičių? Iškeliama `ToolError`
užuot grąžinus skaitinį rezultatą.

## ✅ Santrauka
Atlikę šią užduotį:

- Išplėtėte savo skaičiuotuvo MCP serverį nauju `sqrt` įrankiu.
- Įgalinote savo DI agentą natūralios kalbos užklausomis atlikti kvadratinės šaknies skaičiavimus.
- Išmokote pridėti naujų įrankių ir iš naujo paleisti serverį, kad įdiegtumėte papildomas funkcijas.

Galite eksperimentuoti toliau ir pridėti daugiau matematinių įrankių, pavyzdžiui, kėlimo laipsniu ar logaritmų funkcijas, kad dar labiau išplėstumėte savo agento galimybes!

## Kas toliau

Grįžkite į [Foundry Toolkit pamoką](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->