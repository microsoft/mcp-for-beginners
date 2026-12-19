# 📘 Suluhisho la Zoezi: Kupanua Seva Yako ya MCP ya Kikokotoo kwa Zana ya Mzizi wa Mraba

Somo hili linalenga [Vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kamilisha [zoezi la Foundry Toolkit](../README.md) kwanza. Kipande cha Python
hapa chini kinapanua seva ya kikokotoo; si programu kamili
mpaka uongeze bloku ya uanzishaji.

## Utajifunza nini

Sajili zana ya kukokotoa mzizi wa mraba na ushughulikie ingizo hasi.

## Masharti ya awali

Tumia Python 3.13.17 na mazingira yaliyofafanuliwa katika
[usanidi wa kikokotoo cha Python](../../samples/python/README.md).

## Muhtasari
Katika zoezi hili, uliimarisha seva yako ya MCP ya kikokotoo kwa kuongeza zana mpya inayokokotoa mzizi wa mraba wa nambari. Nyongeza hii humwezesha wakala wako wa AI kushughulikia maswali changamano zaidi ya hisabati, kama vile "Mzizi wa mraba wa 16 ni nini?" au "Kokotoa √49," kwa kutumia maagizo ya lugha ya kawaida.

## 🛠️ Kutekeleza Zana ya Mzizi wa Mraba
Ili kuongeza utendakazi huu, ulifafanua kitendakazi kipya cha zana katika faili yako ya server.py. Huu hapa utekelezaji wake:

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

Ili kuendesha mfano huu kama seva ya stdio, hifadhi msimbo kama `server.py` na uongeze:

```python
if __name__ == "__main__":
    server.run()
```

Tumia [usanidi wa kikokotoo cha Python](../../samples/python/README.md) ili kuunda
mazingira pepe na usakinishe SDK iliyobainishwa. Anzisha `python server.py` kutoka
saraka iliyo na faili yako. Inasubiri mteja wa MCP kupitia ingizo la kawaida; haifungui ukurasa wa wavuti.
Hii haisababishi ukurasa wa wavuti kufunguka.

## 🔍 Jinsi Inavyofanya Kazi

- **Ingiza `math` moduli**: Ili kufanya shughuli za hisabati zinazozidi hesabu za msingi, Python hutoa `math` moduli iliyojengewa ndani. Moduli hii ina vitendakazi na vihisabati mbalimbali. Kwa kuiingiza kwa kutumia `import math`, unapata ufikiaji wa vitendakazi kama vile `math.sqrt()`, ambacho hukokotoa mzizi wa mraba wa nambari.
- **Ufafanuzi wa Kitendakazi**: Dekorata ya `@server.tool()` husajili kitendakazi cha `sqrt` kama zana inayoweza kutumiwa na wakala wako wa AI.
- **Kigezo cha Ingizo**: Kitendakazi hupokea hoja moja `a` ya aina ya `float`.
- **Ushughulikiaji wa Hitilafu**: Ikiwa `a` ni hasi, kitendakazi hutupa hitilafu ya `ToolError`
  badala ya kuita `math.sqrt()` kwa thamani isiyokubalika. Kagua
  matokeo ya zana katika mteja wako ili kuona jinsi inavyoonyesha hitilafu hiyo.
- **Thamani ya Kurudisha**: Kwa ingizo zisizo hasi, kitendakazi hurudisha mzizi wa mraba wa `a` kwa kutumia mbinu ya Python iliyojengewa ndani ya `math.sqrt()` .

## 🔄 Kuanzisha Upya Seva
Baada ya kuongeza zana mpya ya `sqrt` , ni muhimu kuanzisha upya seva yako ya MCP ili kuhakikisha wakala anatambua na anaweza kutumia utendakazi huo mpya.

## 💬 Maagizo ya Mfano ya Kujaribu Zana Mpya
Hapa kuna baadhi ya maagizo ya lugha ya kawaida unayoweza kutumia kujaribu utendakazi wa mzizi wa mraba:

- "Mzizi wa mraba wa 25 ni nini?"
- "Kokotoa mzizi wa mraba wa 81."
- "Tafuta mzizi wa mraba wa 0."
- "Mzizi wa mraba wa 2.25 ni nini?"

Wakala anaweza kuchagua kuita `sqrt`; kagua maelezo ya mwito wa zana ili kuthibitisha.
Kwa mfano, `sqrt(25)` hurejesha `5.0`; ingizo hasi husababisha hitilafu ya `ToolError`.

## Utatuzi wa Matatizo

Ikiwa mteja haoni `sqrt`, anzisha upya seva baada ya kuhifadhi mabadiliko yako
na uhakikishe kuwa mteja anazindua `server.py`.

## Jipime uelewa wako

Ni nini hutokea ikiwa `sqrt` itapokea nambari hasi? Hutupa `ToolError`
badala ya kurudisha matokeo ya nambari.

## ✅ Muhtasari
Kwa kukamilisha zoezi hili, umeweza:

- Kupanua seva yako ya MCP ya kikokotoo kwa `sqrt` zana mpya.
- Kuwezesha wakala wako wa AI kushughulikia ukokotoaji wa mizizi ya mraba kupitia maagizo ya lugha ya kawaida.
- Kujizoeza kuongeza zana mpya na kuanzisha upya seva ili kujumuisha utendakazi wa ziada.

Jisikie huru kufanya majaribio zaidi kwa kuongeza zana nyingine za hisabati, kama vile kupeana nguvu au vitendakazi vya logariti, ili kuendelea kuboresha uwezo wa wakala wako!

## Nini kinafuata

Rudi kwenye [somo la Foundry Toolkit](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->