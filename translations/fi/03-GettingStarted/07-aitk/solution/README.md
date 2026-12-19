# 📘 Tehtävän ratkaisu: Laskin-MCP-palvelimen laajentaminen neliöjuurityökalulla

Tässä oppitunnissa noudatetaan määritystä [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Suorita ensin [Foundry Toolkit -harjoitus](../README.md) . Python-
katkelma laajentaa laskinpalvelinta; se ei ole kokonainen sovellus
ennen kuin lisäät käynnistyslohkon.

## Mitä opit

Rekisteröimään neliöjuurityökalun ja käsittelemään negatiivisia syötteitä.

## Edellytykset

Käytä Python-versiota 3.13.17 ja ympäristöä, joka on kuvattu ohjeessa
[Python-laskimen määritys](../../samples/python/README.md).

## Yleiskatsaus
Tässä tehtävässä laajensit laskin-MCP-palvelintasi lisäämällä uuden työkalun, joka laskee luvun neliöjuuren. Tämän lisäyksen ansiosta tekoälyagenttisi voi käsitellä edistyneempiä matemaattisia kysymyksiä, kuten ”Mikä on luvun 16 neliöjuuri?” tai ”Laske √49”, luonnollisella kielellä annettujen kehotteiden avulla.

## 🛠️ Neliöjuurityökalun toteuttaminen
Lisäsit tämän toiminnallisuuden määrittelemällä uuden työkalufunktion server.py-tiedostossa. Tässä on toteutus:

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

Jos haluat suorittaa tämän esimerkin stdio-palvelimena, tallenna koodi nimellä `server.py` ja lisää:

```python
if __name__ == "__main__":
    server.run()
```

Käytä ohjetta [Python-laskimen määritys](../../samples/python/README.md) luodaksesi
virtuaaliympäristön ja asentaaksesi lukitun SDK-version. Käynnistä `python server.py` hakemistosta
joka sisältää tiedostosi. Se odottaa MCP-asiakasta vakiosyötteessä
eikä avaa verkkosivua.

## 🔍 Näin se toimii

- **Tuo `math` moduuli**: Python tarjoaa sisäänrakennetun `math` moduulin matemaattisiin operaatioihin, jotka ylittävät peruslaskutoimitukset. Tämä moduuli sisältää useita matemaattisia funktioita ja vakioita. Kun tuot sen käyttämällä `import math`-komentoa, saat käyttöösi esimerkiksi funktion `math.sqrt()`, joka laskee luvun neliöjuuren.
- **Funktion määrittely**: Dekoraattori `@server.tool()` rekisteröi `sqrt` funktion työkaluksi, jota tekoälyagenttisi voi käyttää.
- **Syöteparametri**: Funktio ottaa yhden argumentin, `a` jonka tyyppi on `float`.
- **Virheenkäsittely**: Jos `a` on negatiivinen, funktio nostaa `ToolError`
  sen sijaan, että kutsuisi funktiota `math.sqrt()` arvolla, jota se ei tue. Tarkastele
  työkalun tulosta asiakkaassasi nähdäksesi, miten virhe esitetään.
- **Palautusarvo**: Ei-negatiivisilla syötteillä funktio palauttaa luvun `a` neliöjuuren Pythonin sisäänrakennetulla `math.sqrt()` metodilla.

## 🔄 Palvelimen käynnistäminen uudelleen
Kun olet lisännyt uuden `sqrt` työkalun, MCP-palvelin on tärkeää käynnistää uudelleen, jotta agentti tunnistaa uuden toiminnallisuuden ja voi käyttää sitä.

## 💬 Esimerkkikehotteita uuden työkalun testaamiseen
Tässä on luonnollisella kielellä esitettyjä kehotteita, joilla voit testata neliöjuuritoimintoa:

- ”Mikä on luvun 25 neliöjuuri?”
- ”Laske luvun 81 neliöjuuri.”
- ”Etsi luvun 0 neliöjuuri.”
- ”Mikä on luvun 2,25 neliöjuuri?”

Agentti saattaa päättää kutsua funktiota `sqrt`; tarkista työkalukutsun tiedot.
Esimerkiksi `sqrt(25)` palauttaa `5.0`; negatiivinen syöte nostaa virheen `ToolError`.

## Vianmääritys

Jos asiakas ei näe funktiota `sqrt`, käynnistä palvelin uudelleen muutosten tallentamisen jälkeen
ja tarkista, että asiakas käynnistää päivitetyn `server.py`.

## Testaa ymmärryksesi

Mitä tapahtuu, jos funktio `sqrt` saa negatiivisen luvun? Se nostaa virheen `ToolError`
numeerisen tuloksen palauttamisen sijaan.

## ✅ Yhteenveto
Tämän tehtävän suoritettuasi olet:

- Laajentanut laskin-MCP-palvelintasi uudella `sqrt` työkalulla.
- Ottanut käyttöön tekoälyagentin, joka käsittelee neliöjuurilaskuja luonnollisella kielellä annettujen kehotteiden avulla.
- Harjoitellut uusien työkalujen lisäämistä ja palvelimen käynnistämistä uudelleen lisätoiminnallisuuksien integroimiseksi.

Voit kokeilla lisäämällä muita matemaattisia työkaluja, kuten potenssiin korotuksen tai logaritmifunktioita, ja jatkaa agenttisi ominaisuuksien kehittämistä!

## Seuraavaksi

Palaa [Foundry Toolkit -oppituntiin](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->