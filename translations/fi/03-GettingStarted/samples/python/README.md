# Python-laskimen MCP-esimerkki

Tämä oppitunti perustuu määritykseen [MCP-määritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Käytä CPythonia **3.13.17** ja **mcp==2.3.0**.

Tämä valinnainen esimerkki täydentää oppituntia [ensimmäisestä palvelimestasi](../../01-first-server/README.md).
Se tarjoaa neljä aritmeettista työkalua paikallisen stdio-yhteyden kautta; se ei
vaadi tekoälypalvelua tai API-avainta.

## Mitä opit

Suorita paikallinen laskin ja selvitä, miten se ilmoittaa virheellisestä jakolaskusta.

## Edellytykset

Kertaa yllä oleva ensimmäisen palvelimen oppitunti ja käytä CPython 3.13.17:ää MCP:n
Python SDK:n kanssa.

## Määritys ja suoritus

Tästä hakemistosta:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python mcp_calculator_server.py
```

macOS:ssä tai Linuxissa aktivoi komennolla `source .venv/bin/activate`.
Palvelin odottaa JSON-RPC-pyyntöjä stdin-syötteessä. Määritä nykyaikainen MCP-isäntä käyttämään
tämän ympäristön Python-suoritettavaa tiedostoa ja komentosarjan absoluuttista polkua.
On normaalia, että prosessi odottaa asiakasta verkkosivun näyttämisen sijaan.
Pysäytä se painamalla Ctrl+C.

## Mitä opit ja voit varmistaa

SDK luo skeemat työkaluille `add`, `subtract`, `multiply`ja `divide`.
Kukin skeema kuvaa työkalun odotettuja syötteitä. Stdio tarkoittaa, että asiakas ja
palvelin viestivät vakiosyötteen ja vakiotulosteen kautta.
Nollalla jakaminen tuottaa `isError: true`; se ei ole onnistumisen näköinen merkkijono.
Esimerkissä käytetään SDK:n omia työkalujen etsintä- ja metatietotoimintoja, ei mukautettuja tietovirran
kääreitä, jotka lisäävät versiotietoja tai muokkaavat virhevastauksia.

Tietovaraston juurihakemistosta:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
python -m pytest -q 03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Katso [jaettu testimatriisi](../../tests/python/README.md) protokollakattavuuden
ja rajoitusten osalta. `test_calculator.py` toimii myös itsenäisesti pytestillä.

## Vianmääritys

Jos Python ei pysty tuomaan moduulia `mcp`, aktivoi virtuaaliympäristö ja asenna
`requirements.txt` tästä esimerkkihakemistosta. Jos `pytest` puuttuu, asenna
yllä mainitut testivaatimukset. Isännän tulee käynnistää palvelin stdio-
aliprosessina HTTP-porttiin yhdistämisen sijaan.

Lähdemalli: [viralliset SDK-työkalut](https://py.sdk.modelcontextprotocol.io/servers/tools/).

## Testaa ymmärryksesi

Mitä tapahtuu, kun jakaja on nolla? Työkalu palauttaa virhetuloksen.

## Yhteenveto

Paikallinen palvelin tarjoaa neljä aritmeettista työkalua ja hylkää nollalla jakamisen.

## Seuraavaksi

Jatka tutustumalla [ensimmäiseen asiakkaaseesi](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->