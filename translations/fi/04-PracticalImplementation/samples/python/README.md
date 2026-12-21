# Käytännön Python-palvelin ja -asiakasohjelma

Tämä oppitunti perustuu määrittelyyn [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käytä CPythonia `3.13.17`, virallista `mcp` SDK:ta `2.3.0`, ja pytestiä `9.2.0`.
Tämä on yksi vaihtoehto [käytännön toteutusoppitunnissa](../../README.md):
Varaa oppituntiin 60–120 minuuttia asennuksia ja latauksia lukuun ottamatta. Sinun
pitäisi osata suorittaa Python-ohjelmia ja ymmärtää työkalut ja resurssit.
Suoritat asiakasohjelman, jäljität työkalukutsun ja erotat kehotteen
mallin vastauksesta.
SDK on kirjasto MCP-sovellusten rakentamiseen. Resurssimalli
kuvaa resurssiosoitteiden joukkoa, kuten `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) tarjoaa nämä ominaisuudet:

| Tyyppi | Nimi tai URI | Tarkoitus |
| --- | --- | --- |
| Työkalu | `completion` | Palauttaa simuloidun vastauksen kohteesta `demo-model` |
| Työkalu | `add` | Laskee kahden kokonaisluvun summan |
| Resurssi | `models://` | Kuvaa paikallista esittelymallia |
| Resurssimalli | `greeting://{name}` | Palauttaa henkilökohtaisen tervehdyksen |
| Kehote | `review_code` | Muodostaa koodikatselmointikehotteen |

Yhteydenottoa mallintarjoajaan ei tehdä. Lämpötila- ja token-parametrit ovat
havainnollistavia syötteitä, eivät todisteita varsinaisesta mallin generoinnista tai käytöstä.
Tokenit ovat mallin käyttämiä tekstin osia; lämpötila vaikuttaa yleensä siihen,
kuinka vaihtelevia mallin vastaukset ovat. Kumpikaan asetus ei muuta tätä simulaatiota.

## Asenna ja suorita

Suorita tästä hakemistosta käyttäen kohteena olevaa Python-tulkkia:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
$env:PYTHONUNBUFFERED = "1"
python client.py
```

[client.py](../../../../../04-PracticalImplementation/samples/python/client.py) käynnistää oman palvelimen aliprosessinsa ja sulkee sen käyttäen
samaa Python-tulkkia. Älä käynnistä toista palvelinta erillisessä päätteessä.
Se tulostaa JSON-tietoja, jotka sisältävät löydetyn version, työkalujen nimet, summan, `12`,
simuloidun täydennysvastauksen, mallin kuvauksen, tervehdyksen ja katselmointikehotteen.
Etsi esimerkiksi `"sum": "12"` ja `"greeting": "Hello, MCP Explorer!"`.

Jos aktivointi on estetty, suorita
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
ja sitten `.\.venv\Scripts\python.exe client.py` ilman aktivointia. Käytä samaa
Python-tulkkia myös alla oleviin testeihin. Jos tuonnissa ilmenee virhe, tarkista, että
asennus onnistui sillä tulkilla, jolla asiakasohjelma suoritetaan.

**Windows-rajoitus:** Löytämisen aikakatkaisu tapahtui testauksessa Python-versiolla
`3.13.14` ja `mcp` `2.3.0`. Yllä oleva asetus poistaa asiakasohjelman tulosteen puskuroinnin, mutta
SDK ei välitä asetusta `PYTHONUNBUFFERED` palvelimen aliprosessille. Voit poistaa
kyseisen prosessin tulosteen puskuroinnin määrittämällä asetuksen `env={"PYTHONUNBUFFERED": "1"}` ympäristömuuttujassa
`StdioServerParameters` tai lisäämällä `-u` palvelinskriptin eteen sen Python-
argumenteissa. Kumpikaan muutos ei ole varmennettu korjaus sivutus-aikakatkaisuihin.

Jotta toinen stdio-asiakasohjelma voi käynnistää palvelimen, määritä `python server.py`.
Tämän komennon suorittaminen suoraan odottaa MCP-viestejä vakiosyötteestä
syöte// (tuloste (stdio)). Palvelimen lokit kirjoitetaan vakiovirtaan (stderr), eivät koskaan
vakiotulosteeseen (stdout), joka sisältää protokollaviestit. Tässä esimerkissä ei ole etä
kuuntelijaa eikä OAuthia. OAuth on kehys, jolla myönnetään käyttöoikeus
palveluihin.

## Ymmärrä nykyisen protokollan mukainen etsintä

Etsinnän avulla asiakasohjelma saa selville, mitä palvelin tukee. Asiakasohjelma valitsee
`mode="2026-07-28"` joten se ei voi huomaamatta käyttää vanhempaa
versiota. SDK:ssa `2.3.0`version valinta täyttää myös paikallisen etsintä
tuloksen valmiiksi. Pelkkä kutsu `session.discover()` voi palauttaa tallennetun tuloksen
kysymättä palvelimelta. Tarkistaaksesi varsinaisen palvelimen asiakasohjelma lähettää
`session.send_discover`, validoi vastauksen ja tarkistaa tarjotun version,
ja käyttää sitten tätä vastausta.

Seuraavissa pyynnöissä lähetetään protokollaversio ja asiakasohjelman metatiedot,
eli asiakasohjelman tunnistavat tiedot. Tässä uudenaikaisessa toimintatavassa ei ole `initialize` /
`notifications/initialized` vaihtoa.

## Suorita testit

```powershell
python -m pytest -q tests
```

Viisi tarkistusta käynnistää oikeat SDK-palvelimet, testaa kaikki ominaisuudet ja hylkää
tukemattomat mallit ja virheelliset argumentit, suorittaa molemmat dokumentoidut asiakasohjelmat
sekä varmistaa raakamuotoisen stdio-tuloksen metatiedot ja tukemattoman version virheet.
Testikokonaisuus kattaa myös
[sivutuspalvelimen ja -asiakasohjelman](../../pagination/README.md), mukaan lukien kaikki
sivut, vanhentuneet ja virheelliset kohdistimet sekä puuttuvat resurssit.

## Tutki palvelinta

Seuraa [Inspector CLI:n asennusohjeita](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Pidä virtuaaliympäristö aktivoituna, jotta Inspector käynnistää saman Python-tulkin
ja käyttää samaa asennettua SDK:ta.

## Tarkista ja jatka

Etsi `add` tiedostosta [server.py](../../../../../04-PracticalImplementation/samples/python/server.py) ja sen kutsu tiedostossa [client.py](../../../../../04-PracticalImplementation/samples/python/client.py).
Miksi `review_code` itsessään koodikatselmointi? Se palauttaa kehotteen; se ei
kutsu mallia.

Asiakasohjelma etsii palvelimen ja käyttää sen työkaluja, resursseja ja kehotetta.
Täydennysvastaus on simuloitu, ei mallin tuottama. Palaa
takaisin [oppitunnin harjoitukseen](../../README.md#exercise) tai kokeile
[sivutusta](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->