# 📘 Solusyon sa Assignment: Pagpapalawak sa Iyong Calculator MCP Server Gamit ang Square Root Tool

Nakabatay ang araling ito sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kumpletuhin muna ang [pagsasanay sa Foundry Toolkit](../README.md) . Ang Python
fragment sa ibaba ay nagpapalawak sa isang calculator server; hindi ito isang kumpletong application
hangga't hindi ka nagdaragdag ng startup block.

## Mga matututunan mo

Magrehistro ng square-root tool at pangasiwaan ang mga negatibong input.

## Mga kinakailangan

Gamitin ang Python 3.13.17 at ang environment na inilalarawan sa
[pagse-set up ng Python calculator](../../samples/python/README.md).

## Pangkalahatang-ideya
Sa assignment na ito, pinahusay mo ang iyong calculator MCP server sa pamamagitan ng pagdaragdag ng bagong tool na kumukuwenta ng square root ng isang numero. Dahil sa karagdagan na ito, makasasagot ang iyong AI agent sa mas masasalimuot na tanong sa matematika, gaya ng “Ano ang square root ng 16?” o “Kuwentahin ang √49,” gamit ang mga prompt sa natural na wika.

## 🛠️ Pagpapatupad sa Square Root Tool
Para maidagdag ang functionality na ito, nagtakda ka ng bagong tool function sa iyong server.py file. Narito ang implementasyon:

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

Para patakbuhin ang halimbawang ito bilang stdio server, i-save ang code bilang `server.py` at idagdag ang:

```python
if __name__ == "__main__":
    server.run()
```

Gamitin ang [pagse-set up ng Python calculator](../../samples/python/README.md) para gumawa ng
virtual environment at i-install ang naka-pin na SDK. Simulan `python server.py` mula sa
direktoryong kinaroroonan ng iyong file. Naghihintay ito ng MCP client sa standard
input; hindi ito nagbubukas ng web page.

## 🔍 Paano Ito Gumagana

- **I-import ang `math` module**: Para magsagawa ng mga operasyong matematikal na higit pa sa mga batayang aritmetika, may built-in na `math` module ang Python. Naglalaman ang module na ito ng iba't ibang function at constant sa matematika. Kapag in-import ito gamit ang `import math`, magkakaroon ka ng access sa mga function gaya ng `math.sqrt()`, na kumukuwenta ng square root ng isang numero.
- **Depinisyon ng Function**: Ang `@server.tool()` decorator ang nagrerehistro sa `sqrt` function bilang tool na maa-access ng iyong AI agent.
- **Input Parameter**: Tumatanggap ang function ng iisang argument na `a` may uri na `float`.
- **Pangangasiwa ng Error**: Kung `a` ay negatibo, magtataas ang function ng `ToolError`
  sa halip na tawagin ang `math.sqrt()` gamit ang halagang hindi nito sinusuportahan. Suriin ang
  resulta ng tool sa iyong client para makita kung paano ipinapakita ang error.
- **Return Value**: Para sa mga input na hindi negatibo, ibinabalik ng function ang square root ng `a` gamit ang built-in na `math.sqrt()` method ng Python.

## 🔄 Pag-restart sa Server
Matapos idagdag ang bagong `sqrt` tool, mahalagang i-restart ang iyong MCP server para matiyak na makikilala at magagamit ng agent ang bagong functionality.

## 💬 Mga Halimbawang Prompt para Subukan ang Bagong Tool
Narito ang ilang prompt sa natural na wika na magagamit mo para subukan ang square root functionality:

- “Ano ang square root ng 25?”
- “Kuwentahin ang square root ng 81.”
- “Hanapin ang square root ng 0.”
- “Ano ang square root ng 2.25?”

Maaaring piliin ng agent na tawagin ang `sqrt`; siyasatin ang mga detalye ng tool call para masuri.
Halimbawa, `sqrt(25)` ay nagbabalik ng `5.0`; nagtataas ng `ToolError`.

## Pag-troubleshoot

Kung hindi makita ng client ang `sqrt`, i-restart ang server matapos i-save ang iyong mga pagbabago
at tiyaking ang na-update na `server.py`.

## Suriin ang iyong pagkaunawa

Ano ang mangyayari kung makatanggap ang `sqrt` ng negatibong numero? Nagtataas ito ng `ToolError`
sa halip na magbalik ng numerong resulta.

## ✅ Buod
Sa pagkumpleto ng assignment na ito, nagawa mong:

- Palawakin ang iyong calculator MCP server gamit ang bagong `sqrt` tool.
- Bigyang-kakayahan ang iyong AI agent na magkalkula ng square root gamit ang mga prompt sa natural na wika.
- Magsanay sa pagdaragdag ng mga bagong tool at pag-restart ng server para maisama ang karagdagang functionality.

Huwag mag-atubiling mag-eksperimento pa sa pagdaragdag ng iba pang tool sa matematika, gaya ng exponentiation o mga logarithmic function, para patuloy na mapahusay ang mga kakayahan ng iyong agent!

## Ano ang susunod

Bumalik sa aralin sa [Foundry Toolkit](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->