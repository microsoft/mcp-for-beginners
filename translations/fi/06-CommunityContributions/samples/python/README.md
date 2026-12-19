# Paikallisen CSV:n käsittelyesimerkki

Tämä oppitunti perustuu määritykseen [MCP-määritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Taso:** Keskitaso. **Arvioitu kesto:** 45–90 minuuttia, asetusten ja
riippuvuuksien lataamisen lisäksi.

Tässä opetussuunnitelman esimerkkipalvelimessa käytetään virallista Python SDK:ta, jolla havainnollistetaan
hyödyllistä kontribuutiota ilman tietokantaa, mallia, API-avainta tai verkkopalvelua.
Se käyttää `mcp==2.3.0` ja CPythonia `3.13.17`. SDK:n Python-version vähimmäisvaatimus
on 3.10; muita suoritusympäristöjä ei ole täysin validoitu tätä esimerkkiä varten.

## Mitä teet

Käynnistät asiakkaan, joka käynnistää paikallisen palvelimen, etsii sen työkalun ja pyytää sitä
tiivistämään, suodattamaan ja muuntamaan CSV-tietoja (pilkuilla eroteltuja arvoja) -tekstiä. Muuta sitten
asiakkaan suodatinta ja ennusta tulos. Tarvitset Pythonin, JSONin,
päätteen ja MCP-työkalukutsujen perusteiden tuntemusta
[yhteisön oppitunnilta](../../README.md).

Tarvitset tästä repositoriosta paikallisen kopion, CPythonin `3.13.17`, päätteen
ja verkkoyhteyden kiinnitettyjen pakettien asentamista varten. Tiliä tai API-avainta ei
tarvita. Käytä synteettistä dataa: älä lisää henkilökohtaisia tai luottamuksellisia CSV-tietoja
esimerkkikoodiin, julkisiin ongelmaraportteihin tai lokeihin.

## Asennus ja suoritus

Siirry repositorion juuresta esimerkkihakemistoon ja luo eristetty
Python-ympäristö. Pakettien asentaminen vaatii verkkoyhteyden, mutta esimerkin
suorittaminen ei.

Windows PowerShellissa, kun valittu CPython on polussa `PATH`:

```powershell
Set-Location 06-CommunityContributions\samples\python
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe client.py
```

macOS:ssä tai Linuxissa:

```bash
cd 06-CommunityContributions/samples/python
python3.13 --version
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements-test.txt
.venv/bin/python -m pytest -q
.venv/bin/python client.py
```

Tarkista version tuloste ennen jatkamista. Testit ja asiakas on suoritettu
Linuxissa CPythonilla `3.13.17`. Täsmällisiä uuden virtuaaliympäristön luontiohjeita ja
CPythonia `3.13.17` macOS:ssä ja Windowsissa ei ole **VAHVISTETTU** koska niitä ei ole
suoritettu. Windowsissa CPythonilla `3.13.14`työkalun etsinnässä ja sulkemisessa esiintyi ajoittaisia aikakatkaisuja;
ne eivät välttämättä tarkoita, että asennuksessa olisi ongelma.
Pelkkää suoritusta varten asenna `requirements.txt` sen sijaan; testikomento
tarvitsee `requirements-test.txt`.

Asiakas käynnistää `csv_server.py` samalla tulkilla, lähettää varsinaisen
`server/discover`CSV:n, tarkistaa ja käyttää sen tulosta, luettelee työkalun ja kutsuu kaikkia
kolmea toimintoa. Se kiinnittää SDK:n uudempaan versioon eikä siirry käyttämään
vanhaa alustusvaihetta. Virheet välitetään eteenpäin sen sijaan, että ne tulostettaisiin
onnistuneina tuloksina. Palvelin kirjoittaa protokollaviestit vain stdoutiin;
SDK:n diagnostiikkatiedot menevät stderr-virtaan.

JSON-tuloste sisältää `protocol: "2026-07-28"`, työkalun nimeltä
`csv_processor`, yhteenvedon, jossa on `rowCount: 2`, suodatuksen, joka palauttaa Gracen kaupungissa
New York, sekä kaksi muunnettua tietuetta. `supported_versions` on palvelimen todellinen
ilmoittama luettelo, eikä kovakoodattu oletus siitä, että se tukee
vain yhtä versiota.

## Kokeile toista suodatinta

1. Avaa `client.py` tekstieditorissa. Etsi `filter_value="York"` ja muuta
   `York` arvoksi `London`. Tallenna tiedosto.
2. Suorita asiakas uudelleen esimerkkihakemistosta samalla tulkilla:
   `.\.venv\Scripts\python.exe client.py` PowerShellissa tai
   `.venv/bin/python client.py` macOS:ssä/tai Linuxissa.
3. Kohdassa `results.filter`odota, että `filteredRowCount` on `1` ja `data` on
   Ada Lontoossa Gracen sijaan New Yorkissa. Yhteenveto ja
   muunnos sisältävät edelleen molemmat tietueet.
4. Muuta `London` takaisin arvoon `York` ja tallenna. Suorita asiakas ja testit uudelleen
   palauttaaksesi alkuperäisen esimerkin ja varmistaaksesi sen toiminnan.

Miksi suodatin osui Lontooseen? Se tarkistaa, esiintyykö suodattimen arvo
kirjainkoon huomioivana kirjaimellisena osajonona `city` kentässä.

## Vianmääritys

- **Python-versio on väärä tai komentoa ei löydy:** Asenna CPython
  `3.13.17` ja varmista, että versioitu tulkki löytyy päätteen polusta.
  Luo virtuaaliympäristö uudelleen kyseisellä tulkilla.
- **Pakettien asennus epäonnistuu:** Tarkista verkkoyhteys ja suorita asennuskomento uudelleen
  tästä hakemistosta. Testivaatimukset asentavat myös SDK:n.
- **`No module named mcp` tai `pytest`:** käytä virtuaaliympäristön Python-tulkkia
  (yllä) ja asenna `requirements-test.txt` kyseiseen ympäristöön.
- **`server/discover` aikakatkaistaan:** Varmista, että virtuaaliympäristössä on
  dokumentaatiossa mainittu Python-versio ja riippuvuudet, ja yritä sitten uudelleen. Asiakas odottaa
  vastausta kymmenen sekuntia; palvelimen hidas käynnistyminen voi ylittää tämän ajan.
- **CSV-otsikoita tai rivin leveyttä koskeva virhe:** Anna yksilölliset, ei-tyhjät otsikot
  ja sama määrä kenttiä jokaisella rivillä. Katso alla olevat rajoitukset.
- **Asiakkaan tai testien suoritus epäonnistuu suodatinkokeilun jälkeen:** Palauta `York` arvoon
  `client.py`; dokumentoidun asiakkaan testi odottaa alkuperäistä esimerkkiä.

## Työkalun sopimus

Kaikki kutsut edellyttävät `csv_data` (CSV-tekstiä) ja `operation`.

| Toiminto | Lisäargumentit | Rakenteinen tulos |
| --- | --- | --- |
| `summary` | Ei mitään | Sarakkeet, lukumäärät ja viisi ensimmäistä esimerkkiriviä |
| `filter` | `filter_column`, `filter_value` | Lukumäärät ja täsmäävät tietueet |
| `convert` | Ei mitään | `columns`, `rowCount`, kaikki rivit muodossa `data` |

Yhteenvedon kentät ovat `columns`, `columnCount`, `rowCount`ja `sampleRows`.
Suodatuksen kentät ovat `originalRowCount`, `filteredRowCount`ja `data`.

Suodatus käyttää kirjainkoon huomioivaa **kirjaimellista osajonomätsäystä** , ei säännöllistä lauseketta. Tyhjä suodatinarvo vastaa jokaista riviä. Suodatinargumentit
toisen toiminnon yhteydessä aiheuttavat virheen. Muunnos säilyttää arvot merkkijonoina,
myös tunnisteet, kuten
. Pelkät otsikot sisältävä CSV on kelvollinen, ja tuloksena on `"001"`ei yhtään tietoriviä.
Palvelin hyväksyy enintään 16 384 UTF-8-tavua, 100 tietoriviä ja 32 saraketta.

Otsikoiden on oltava ei-tyhjiä ja yksilöllisiä, ja jokaisella tietueella on oltava sama määrä kenttiä kuin otsikoissa.
Lainausmerkeillä rajatut pilkut ja rivinvaihdot ovat tuettuja. Tyhjät tietueet, joissa ei ole kenttiä,
hylätään rivin leveyden virheinä. Puuttuvat syötteet, tukemattomat toiminnot,
virheellinen CSV ja rajoitusten ylitykset tuottavat näkyviä työkalun virhetuloksia.
Palvelin ei hyväksy URL-osoitteita, avaa tiedostoja, arvioi kaavoja eikä päättele

numeerisia tietotyyppejä. Muunnos palauttaa JSON-yhteensopivia tietueita; se ei
vie tietoja laskentataulukoksi. Nämä ovat sovellustason rajoituksia, eivät siirtotason
viestikoko- tai nopeusrajoituksia. Isännän tulee silti rajoittaa saapuvien viestien kokoa,
samanaikaisuutta ja prosessin kokonaisresurssien käyttöä. Tämä paikallinen harjoitus ei
havainnollista etäkäyttöön perustuvaa HTTP-julkaisua, todennusta, rekisteriin julkaisemista
eikä isäntäsovelluksen käyttöliittymään integrointia.
Testit

## testaa virallista asennettua SDK:ta oikealla aliohjelman

`python -m pytest -q` stdio-siirrolla, ei valetulla siirtokerroksella. Se kattaa työkalun löytämisen, muodostetun syötekaavion,
kaikki kolme toimintoa, kirjaimellisen suodatuksen, lainausmerkeillä rajatut kentät, säilytetyt
merkkijonoarvot, tyhjät tulokset, virheelliset syötteet, tarkat rajoitukset ja niiden
ylitykset sekä dokumentoidun asiakkaan. Raakaviestiä käyttävä testi tarkistaa modernit
metatiedot, täydelliset tuloskuoret ja tukemattoman version hylkäämisen
lähettämättä
Python-lähdetiedostoille ei ole käännös- `initialize`.

tai koontivaihetta. Asennus,/tuonnit, testit ja päästä päähän suoritettava asiakas ovat olennaisia
suoritettavia tarkistuksia; kyseessä ei ole paketoidun jakelun koonti.
Lähteet

## CSV-toiminta on opetussuunnitelman koodia, ei MCP:n sisäänrakennettu vakiokirjasto.

Tässä käytettyihin SDK-rajapintoihin voit tutustua seuraavissa lähteissä:
, tyyppien perusteella muodostettavat skeemat ja virallinen paketin nimi.

- [`README.md`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/README.md):
  `MCPServer`, `@mcp.tool()`työkalun rekisteröinti ja stdio-palvelimen käynnistäminen.
- [`src/mcp/server/mcpserver/server.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py):
  näkyviä sovellusvirheitä varten.
- [`src/mcp/server/mcpserver/exceptions.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/exceptions.py):
  `ToolError` kiinnitetty asiakastila ja tyypitetty työkalujen etsintä
- [`src/mcp/client/client.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py):
  luettelon/kutsujen/tulokset.
- [`src/mcp/client/session.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py):
  `send_discover` ja `adopt`.

Protokollaviite:
[MCP:n versiointi ja yhteensopivuus](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

## Keskeiset asiat

Asiakas löytää paikallisen työkalun ja kutsuu sitä CSV-tekstillä. Palvelin
palauttaa rakenteiset tulokset, säilyttää merkkijonot ja hylkää virheelliset syötteet.

## Seuraavaksi

Palaa [yhteisön oppitunnille](../../README.md)tai jatka seuraavaan:
[Varhaisen käyttöönoton opit](../../../07-LessonsfromEarlyAdoption/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->