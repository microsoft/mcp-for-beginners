# Aja havainnollistavat skenaariot

Tämä paikallinen sovellus testaa asiakastuen viitteiden noutoa,
terveydenhuollon koulutustapausten noutoa ja talouslaskentaa
virallisella MCP Python SDK:lla. Kaikki testitiedot ovat keksittyjä. Se ei kutsu mallia,
lähetä tikettiä, käytä sähköistä potilaskertomusta (EHR), tee taloudellista
päätöstä eikä käytä ulkoista palvelua.

Tämä oppitunti perustuu [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tämä on paikallinen harjoitus oppitunnille [Varhaisen käyttöönoton oppeja](../../README.md).
Varaa suorittamiseen ja tarkasteluun 10–15 minuuttia, Pythonin asennus ja
riippuvuuksien lataaminen pois lukien.

Edeltävässä oppitunnissa selitetään stdio, JSON-RPC, skeemat ja muut MCP-termit.
Pythonissa dekoraattori rekisteröi funktion palvelimelle, ja Pydantic-
malli kuvaa ja validoi rakenteista dataa.

## Oppimistavoitteet

- Suorita asiakasohjelma ja tunnista sen kolmen synteettisen työkalun tulokset.
- Selitä, miksi haettu kehote ei itsessään edellytä ihmisen tarkistusta.

## Vaatimukset

- Python 3.10 tai uudempi; esimerkin perustaso on CPython `3.13.17`.
- `mcp==2.3.0`, lukittu tiedostossa `requirements.txt`.
- `pytest==9.2.0` testejä varten, lukittu tiedostossa `requirements-test.txt`.

SDK- ja protokollaversiot ovat erillisiä.

## Asenna ja suorita

Avaa pääte tietovaraston juuressa ja siirry sitten esimerkkihakemistoon:

```powershell
cd 07-LessonsfromEarlyAdoption\samples\python
```

Windowsin PowerShellissä:

```powershell
python -m venv .venv
$env:PYTHONUNBUFFERED = "1"
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe client.py
.\.venv\Scripts\python.exe -m pytest tests -q
```

macOS:ssä tai Linuxissa siirry hakemistoon `07-LessonsfromEarlyAdoption/samples/python`,
käytä `python3` ympäristön luomiseen, suorita `export PYTHONUNBUFFERED=1`ja
korvaa `.\.venv\Scripts\python.exe` arvolla `./.venv/bin/python`.
Tunnistetietoja ei tarvita. Asiakasohjelma käynnistää ja sulkee stdio-
aliohjelman; se ei jätä kuuntelevaa verkkopalvelua käyntiin.

Onnistuneessa suorituksessa asiakasohjelma tuottaa JSON-tietoja, jotka sisältävät muun muassa seuraavat arvot:
muun muassa seuraavat arvot:

| Kenttä | Odotettu arvo |
| --- | --- |
| `protocol_version` | `"2026-07-28"` |
| `support.article_id` | `"KB-DEMO-001"` |
| `healthcare.case_id` | `"DEMO-001"` |
| `healthcare.synthetic` | `true` |
| `finance.expected_loss_usd` | `"12.00"` |
| `catalog.external_systems` | `[]` |

Testikomennon pitäisi päättyä siten, että vähintään yksi testi on läpäisty eikä
virheitä ole. Asiakasohjelma kutsuu kolmea työkalua, lukee resurssin ja noutaa
tarkistuskehotteen yhdellä suorituskerralla; se ei kutsu mallia.

Suorita `server.py` suoraan vain, kun liität siihen stdio MCP -asiakasohjelman. Se odottaa
JSON-RPC:tä stdin-syötteestä; se ei ole vuorovaikutteinen päätesovellus. Älä koskaan tulosta
diagnostiikkaa stdoutiin, koska tämä virta välittää protokollaviestejä.

## Vianmääritys

- **Pythonia ei löydy:** Asenna Python ja avaa pääte uudelleen; tarkista se komennolla
  `python --version` (tai `python3 --version` macOS:ssä/Linuxissa) .
- **Riippuvuutta ei voi asentaa:** Tarkista verkkoyhteys ja paketin
  saatavuus ja suorita sitten asennuskomento uudelleen esimerkkihakemistossa. Vaatimustiedostot lukitsevat suorat riippuvuudet, mutta eivät kaikkia transitiivisia paketteja.
  Vaatimustiedostot lukitsevat suorat riippuvuudet, mutta eivät kaikkia transitiivisia paketteja.
- **Moduulia ei löydy:** Suorita asennus- ja asiakasohjelmakomennot
  virtuaaliympäristön Pythonilla, älä järjestelmän tulkilla.
- **Palvelin vaikuttaa jäävän odottamaan:** Pysäytä suoraan käynnistetty `server.py` komennolla
  Ctrl+C ja suorita sen sijaan `client.py` . Palvelin odottaa protokollaviestejä
  stdin-syötteestä, ei kirjoitettuja komentoja.
- **`server/discover` aikakatkaistaan:** Varmista, että `PYTHONUNBUFFERED=1` on asetettu
  päätteessä ja yritä asiakasohjelmaa uudelleen. Ei tiedetä, auttaako tämä: SDK ei
  välitä tätä muuttujaa palvelimen aliohjelmalle, ja aikakatkaisuja on esiintynyt jopa
  kun se on asetettu. Jos ongelma jatkuu, kirjaa koko virhe, Python-versio,
  ja asennettujen pakettien versiot. Lukitsemattomat transitiiviset riippuvuudet voivat erota
  asennusten välillä.
- **Testi epäonnistuu tai tuloste poikkeaa:** Tarkista Python- ja asennettujen SDK:iden
  versiot ja lue ilmoitettu virhe.

## Tutki toteutusta

[server.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/server.py) rekisteröi työkalut, resurssin ja kehotteen
`MCPServer` dekoraattoreilla. Pydantic-mallit tuottavat rakenteisten työkalutulosten skeemat.
Pythonin `Literal` tyypit rajoittavat tuki- ja terveydenhuoltosyötteet tiettyihin
arvoihin; desimaalimerkkijonojen skeemat rajaavat taloudellisia syötteitä. Palvelin palauttaa
virheellisille syötteille nimenomaiset työkalun virheet. Työkalujen huomautukset kuvaavat toimintaa
mutta eivät myönnä tai valvo käyttöoikeuksia.

[client.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/client.py) käyttää ympäristön omaa `sys.executable` aliohjelmaa varten
Tässä SDK:ssa vain kiinnitetty asiakastila tarjoaa synteettisen etsinnän,
joten se lähettää nimenomaisesti `server/discover`, validoi palautetut versiot
ja hyväksyy todellisen tuloksen. Välimuistista haettua etsintää ei hyväksytä näytöksi.

[tests/test_scenarios.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) kattaa molemmat tukiaiheet,
terveydenhuollon tapauksen, kaikki ilmoitetut primitiivit, tarkat tappio- ja pyöristysrajat,
virheelliset argumentit, puuttuvan resurssin `-32602`, dokumentoidun
asiakasohjelman, raakatason modernien tulosten metatiedot ja tukemattoman version. `-32022`.

## Alkuperä ja rajoitukset

Rekisteröinti noudattaa virallista lähdekoodia osoitteessa
`modelcontextprotocol/python-sdk@2118f14f8a19bc158d8a1cf90af58d85d187f849`:

- [Työkalun ja resurssin esimerkki](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py).
- [Kehote-esimerkki](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/prompts/tutorial001.py).
- [Asiakasohjelman toteutus](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/client.py).
- [Etsinnän ja käyttöönoton toteutus](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/session.py).

Toimialueen testitiedot ja laskenta ovat alkuperäisiä opetusesimerkkejä, eivät kopioituja
asiakastoteutuksia tai kliinisiä/talousmalleja. Vain paikallista stdioa
testattiin. HTTP:tä, todennusta, käyttöönottoa, mallin reititystä, vaatimustenmukaisuutta, ulkoisia
palvelimia eikä muuta kuin Windowsissa suoritusta testattu. SDK:n vanhaa
yhteensopivuutta ei ole poistettu käytöstä eikä näillä testeillä testattu.

## Yhteenveto ja seuraavat vaiheet

Palaa [kolmeen skenaarioon](../../README.md#three-illustrative-scenarios)
ja vertaa niiden kuvauksia tulosteeseen. Esimerkki noutaa synteettistä
dataa ja tarkistuskehotteen; se ei edellytä hyväksyntää eikä kutsu mallia. Kokeile sitten
tietovisaa edeltävässä oppitunnissa.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->