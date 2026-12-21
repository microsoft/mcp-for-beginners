# Työkalujen suunnittelu Pythonilla

> Tämä oppitunti perustuu määritykseen [MCP-määritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Rakenna tilaustenhallintapiste, jonka työkaluista malli voi valita ja jotka asiakas voi
tarkistaa ennen kuin luottaa niihin. Lue [oppitunnin yleiskatsaus](../../README.md) ensin.

## Edellytykset ja käyttöönotto

Käytä Python 3.13.17:ää. Tässä hakemistossa:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS:ssä/Linuxissa aktivoi komennolla `source .venv/bin/activate` sen sijaan.
`requirements.txt` kiinnittää MCP SDK:n versioon 2.3.0 sekä Pydanticin ja `jsonschema`
sen riippuvuuksiksi valitsemat versiot, joten luodut skeemat ja tiedostossa
`tool_pins.json` pysyvät vakaina.

## Suorittaminen

```powershell
python -W error demo.py
python pin_tools.py --check
```

Esittelyohjelma yhdistää `server.py` ja `untrusted_server.py` saman prosessin sisällä ja tulostaa
JSON-raportin. Vertaa sitä [odotettuun tulosteeseen](../../README.md#run-the-lab).
Version kiinnitysten tarkistus tulostaa `All 4 tool definitions match their pins.` ja päättyy koodiin
0. Se päättyy koodiin 1, jos työkalun määritelmä tai työkalujen järjestys on muuttunut.

Suorita tilaustenhallintapistettä stdio-yhteyden kautta esimerkiksi MCP Inspectorilla näin:

```powershell
python server.py
```

Jos muutat työkalun nimeä, otsikkoa, kuvausta, skeemoja tai huomautuksia
tarkoituksella, tarkista uusi määritelmä ja suorita sitten `python pin_tools.py` kirjoittaaksesi uudelleen
`tool_pins.json`.

## Tarkistaminen

```powershell
python -W error -m unittest -v test_tool_design
```

Odotettavissa on 37 läpäisevää testiä. Useimmat yhdistävät suoraan saman prosessin sisällä toimivaan palvelimeen. Yksi
käynnistää `server.py` kahdesti stdio-aliprosessina tarkistaakseen, että työkaluluettelo on
sama uudelleenkäynnistyksen jälkeen. Verkkotesti estää DNS-kyselyt, loopback-osoitteiden ulkopuoliset
pistokeyhteydet ja URL-osoitteiden noudot, kun se tarkistaa etäkohteiden `$ref` arvot.

Jos sinulla on `pytest` asennettuna, se suorittaa saman testisarjan:

```powershell
python -m pytest -q test_tool_design.py
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->