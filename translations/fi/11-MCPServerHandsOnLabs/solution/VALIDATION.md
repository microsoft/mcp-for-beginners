# Validoinnin näyttö

Tämä oppitunti kohdistuu [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Validointipäivä: **2026-12-03 UTC**. Ympäristö: Windows x64, eristetty
**CPython 3.13.17** virtuaaliympäristö, virallinen **mcp 2.3.0**.

## Tarkistusten toistaminen

Suorita `11-MCPServerHandsOnLabs/solution`, käytä:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

Virtuaaliympäristö luotiin valitulla CPython 3.13.17
tulkilla. Riippuvuuksien asennus onnistui tavallisella pipillä ja
varmenteiden tarkistuksella, kun uv:n pakettien latauksen TLS-kättely epäonnistui.
Globaaleja paketteja tai TLS-tarkistuksen ohituslippuja ei käytetty.

## Havaitut tulokset

| Tarkistus | Tulos ja rajaus |
| --- | --- |
| Riippuvuuksien palautus | HYVÄKSYTTY uudessa eristetyssä ympäristössä lukittuja riippuvuuksia käyttäen |
| Pytestin oletustestijoukko | HYVÄKSYTTY: **39 läpäisty, 1 ohitettu**, varoitukset virheinä (`-W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning`); SDK:n vanhentuneisuudesta kertovia varoituksia ei enää ole |
| Riippuvuuksien yhdenmukaisuus | HYVÄKSYTTY: `python -m pip check` ei ilmoita rikkinäisistä riippuvuuksista |
| Python-käännös | HYVÄKSYTTY: ajonaikainen lähdekoodi ja testit kääntyvät |
| Markdown-linttaus | HYVÄKSYTTY: markdownlint-cli2 0.24.2, 17 Markdown-tiedostoa, ei virheitä; pitkien taulukoiden/koodirivit on vapautettu moduulin rajatulla asetuksella |
| PowerShell-esimerkit | HYVÄKSYTTY: kaikki PowerShell-koodilohkot jäsennettiin natiivilla PowerShell-jäsentimellä; ulkoisia komentoja ei suoritettu vain siksi, että niiden syntaksi oli kelvollinen |
| Virallisen SDK:n työkalureititys | HYVÄKSYTTY kaikille viidelle työkalulle, molemmille hakutiloille, validoinnille, estetyille tallennuksille, peruutukselle ja riippuvuusvirhetapauksille; eksplisiittinen protokollan mukainen löydös tarkistaa, että se/ottaa palvelimen vastauksen käyttöön ja varmistaa valitun version |
| Stdio JSON-RPC | HYVÄKSYTTY: löydös, vaaditut tulostyypit, virhe tuetun version puuttumisesta `-32022`, resurssin puuttumisesta johtuva virhe `-32602`, MRTR, operaattorille tarkoitettu lokitus stderr-virtaan sekä se, ettei protokollan mukaista loki-ilmoitusta lähetetä edes silloin, kun `logLevel` annetaan |
| Tietokantarajapinta | HYVÄKSYTTY injektoidulla yhteyspoolilla: transaktion paikallinen vuokralaiskonteksti, sidotut SQL-arvot ja palautus/resurssin vapautus virheiden ja peruutuksen yhteydessä |
| Palveluntarjoajarajapinta | HYVÄKSYTTY oikealla HTTP-asiakasohjelmalla ja injektoidulla siirtokerroksella: käyttöönotto, laajuus, pyyntörunko, vektorien validointi ja virheiden tietojen peittäminen |
| Dokumenttiesimerkit | Python-lähdekoodin otteiden ja SQL:n/määrityssyntaksin/rakenteen tarkistukset suoritetaan pytestin oletustestijoukossa; nämä eivät ole ulkoisten palveluiden suorittamista |
| Inspector 2.17.0 | HYVÄKSYTTY: modernit `tools/list` ja `tools/call` kaikki viisi työkalua oikeaa stdio-sovelluksen/reititintä vasten käyttäen vain testeissä injektoituja ulkoisia riippuvuuksia |

Inspector käännettiin virallisen 2.17.0-julkaisun lähdekoodista osoitteessa
`2069a1a4d8c777360621f4c90c04017012bd5fae`, käyttäen Node.js:ää **26.14.0**.
Tämä on **lähdekoodista käännettyä yhteentoimivuusnäyttöä**, eikä väite siitä, että
julkaistu npm-paketti olisi asennettu. CLI-kutsussa käytettiin sovelluksen Python-
tulkkia sekä
`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern`ja
`--connect-timeout 15000`. Kutakin työkalua kutsuttiin sitten käyttämällä `--method tools/call`,
sen `--tool-name`ja eksplisiittistä `--tool-args-json`.

SDK merkitsee loki-ilmoituksen apufunktionsa vanhentuneeksi (SEP-2577).
Sovellus ei enää kutsu sitä: report-työkalu kirjaa tietojen peittämisen jälkeen rivien määrän
Pythonin `logging` moduulin kautta stderr-virtaan. Ennen tätä muutosta testijoukko
tuotti neljä `MCPDeprecationWarning` viestiä apufunktion kutsusta; kun
varoituksia käsitellään virheinä, testit menevät nyt läpi puhtaasti. Stdio-johdotesti varmistaa,
ettei mitään `notifications/message` lähetetä, vaikka pyynnössä annettaisiin
`io.modelcontextprotocol/logLevel`, että stderr-rivi näkyy ja ettei
pysyvää lokitustason muutosta tapahdu.

### Lokitusmuutoksen uudelleenvalidointi 2026-12-04

Testijoukko suoritettiin uudelleen 2026-12-04 UTC käyttäen CPython 3.13.17:ää ja lukittua
`mcp 2.3.0`. `httpx2` ratkesi versioon **2.16.2** eikä lukittuun versioon
**2.17.0**: käytettävissä oleva pakettihakemisto päättyi versioon 2.16.2, ja PyPI-tiedostojen
isäntä epäonnistui TLS-kättelyssä kyseiseltä koneelta. `mcp 2.3.0` vaatii vain
`httpx2>=2.10.0`, mutta tarkka **version 2.17.0 lukitus on VAHVISTAMATTA** tässä. Mitään
TLS-tarkistuksen ohituslippuja tai globaaleja asennuksia ei käytetty. Inspectoria **ei** suoritettu uudelleen
tämän lokitusmuutoksen osalta; yllä olevat Inspector-tulokset ovat sitä edeltävältä ajalta.

## Regressio kiinteän tilan löydöksessä

SDK 2.3.0 lataa ennalta synteettisen löydöksen kohteelle `Client(mode="2026-07-28")`;
`session.discover()` voi palauttaa sen lähettämättä pyyntöä. Esimerkki- ja
protokollatestit kutsuvat nyt `send_discover("2026-07-28")`ja validoivat raakavastauksen
muodossa `DiscoverResult`, ottavat sen käyttöön ja tarkistavat `session.protocol_version`.

Uusi esimerkin käynnistyspisteen regressiotesti epäonnistui alkuperäisellä asiakasohjelmalla:
se ei havainnut yhtään löydöspyyntöä. Korjatulla asiakasohjelmalla testi menee läpi
oikean SDK-reitityksen kautta. Kohdistettujen protokolla-, stdio- ja dokumenttitarkistusten tulos oli
**24 läpäisty** (tuolloin; mukana oli neljä SDK:n lokiapufunktion varoitusta, jotka on sittemmin poistettu):

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py tests\test_documents.py
```

Koko testijoukko suoritettiin uudelleen yllä olevin tuloksin. Aiemmat Inspector-tulokset
ovat edelleen riippumattomia; Inspectoria ei suoritettu uudelleen tämän Python-asiakasohjelman korjauksen yhteydessä.

## Nimenomaisesti vahvistamatta

- **Käynnissä oleva PostgreSQL/pgvector/RLS:** määritettyä valmiiksi täytettyä testitietokantaa ei ole.
  `test_live_database.py` ohitetaan nimenomaisesti ilman `TEST_DATABASE_URL`.
  Mockeja ja SQL-jäsennintä ei lasketa RLS:n todisteeksi.
- **Foundry:** käynnissä olevaa päätepistettä, käyttöönottoa tai Azure-tunnistetietoja ei ole; oikea tiedonsiirto,
  palveluntarjoajan valtuutus, samankaltaisuuden laatu, viive ja kiintiöiden toiminta ovat vahvistamatta.
- **VS Code:** ei työpöytäkäyttöä eikä tarkkaa yhteentoimivuustestiä isännän koontiversiolla.
- **Kontit:** Docker-koontia/ei suoritettu eikä perusnäköistiedoston/alustaa validoitu.
- **Pilvi:** ei Azure-käyttöönottoa eikä HTTP-valtuutuspalvelimen/yhdyskäytävätestiä,
  PostgreSQL:n korkean käytettävyyden/vianvaihtoa, Application Insights -tietojen vastaanoton testausta tai pilvikustannusten mittausta.
- **Kuormitus/varmuuskopiointi:** ei tuotantomittakaavan vertailutestiä eikä käynnissä olevan varmuuskopion/palautustestiä.

Nämä ovat ulkoisia hyväksyntäharjoituksia, joilla on selkeät ennakkoedellytykset; ne eivät ole syy
jättää ajettava MCP-sovellus käyttämään vanhempaa protokollaa. Oppitunnin
[lähdekartta/erottelee](../README.md) toteutuksen ja ohjatun
operaattorityön.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->