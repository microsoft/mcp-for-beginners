# MCP-kehityksen parhaat käytännöt

[![MCP-kehityksen parhaat käytännöt -oppitunnin video](../../../translated_images/fi/09.d0f6d86c9d72134c.webp)](https://youtu.be/W56H9W7x-ao)

Video on täydentävää materiaalia. Käytä versioituja ohjeita ja suoritettavia esimerkkejä
alla nykyisen protokollan mukaisesti.

## Yleiskatsaus

Rakenna luotettavia Model Context Protocol (MCP) -työkaluja tarkistamalla kolme asiaa:
asiakkaan ja palvelimen väliset viestit, sovelluksesi toiminta ja sen kutsumat
ulkoiset palvelut. Pelkkä läpäisty yksikkötesti ei todista, että
asiakas ja palvelin voivat viestiä keskenään tai että käyttöönotto on tuotantovalmis.

Tämä oppitunti perustuu versioon [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Se sisältää paikallisen Python MCP -palvelimen ja asiakkaan sekä valinnaisen SQLite
-luotettavuusharjoituksen. Esimerkeissä käytetään kuvitteellisia tietoja, eikä niihin tarvita pilvi-
tiliä tai mallin API-avainta.

**Taso:** Keskitaso. **Kesto:** 20–40 minuuttia, ilman asennusta ja latauksia.

## Ennen aloittamista

Suorita ensin [Käytännön toteutus](../04-PracticalImplementation/README.md)
tai vastaava ensimmäisen MCP-palvelimen ja -asiakkaan harjoitus. Sinun tulisi tuntea
Python-funktiot, JSON-oliot, komentorivityökalut ja MCP-termit
*asiakas*, *palvelin*, ja *työkalu*. Et tarvitse kokemusta tuotantoon viennistä.

Aloita alla olevasta dokumenttihausta ja yhdistä sitten sen testien avulla kukin
käytäntö havaittavaan tulokseen. Tietotestin jälkeen valitse
valinnainen luotettavuusoppitunti tai jatka tapaustutkimuksiin.

## Oppimistavoitteet

Oppitunnin lopuksi osaat:

- Suunnitella kohdennettuja työkaluja, joiden syötteet ovat rajattuja ja tulosteet jäsenneltyjä.
- Erottaa protokollavirheet työkalun suoritusvirheistä.
- Yhdistää työkaluja piilottamatta virheitä tai toistamatta epävarmoja kirjoitustoimintoja.
- Testata sovelluksen toimintaa, asiakas-palvelin-viestintää ja raakoja viestejä
  erikseen.
- Suunnitella pääsynhallintaa, valvontaa, välimuistia ja suorituskykytestejä sekoittamatta
  harjoitusta tuotantoon vietyyn palveluun.

## MCP:n keskeiset periaatteet

MCP käyttää JSON-RPC 2.0:aa (pyynnöissä määritetään metodi, ja niillä on tunniste, jolla vastaus voidaan yhdistää
pyyntöön), ei standardoitua REST-reittien kokoelmaa, kuten
`GET /tools` tai `POST /mcp/execute`. Streamable HTTP -kuljetuksessa JSON-RPC-metodit lähetetään
palvelimen MCP POST -päätepisteeseen. stdio-kuljetuksessa palvelinprosessin kanssa vaihdetaan rivinvaihdolla erotettuja
viestejä sen vakiosyöte- ja vakiotulostevirtojen kautta.

SDK (ohjelmistokehityspaketti) sisältää koodia asiakkaan tai
palvelimen toteuttamiseen. Skeema kuvaa syötteen tai tulosteen muotoa ja rajoituksia.
Valtuutus määrittää, saako tunnistettu kutsuja suorittaa toiminnon.
Toiminto on *idempotentti* kun sen toistaminen ei toista sen vaikutusta.

### Aloita ominaisuuksien selvittämisestä ja työkalun kutsumisesta

Tämän oppitunnin myöhempi paikallinen esimerkki etenee näin:

1. Asiakas kysyy palvelimelta, mitä protokollaversioita ja ominaisuuksia se
   tarjoaa. Tätä vaihetta kutsutaan *ominaisuuksien selvittämiseksi* ja siinä käytetään `server/discover`.
2. Asiakas tarkistaa, että palvelin tarjoaa `2026-07-28` ja kutsuu
   `search_documents`. Testeissä tarkistetaan myös käytettävissä olevat työkalut.
3. Palvelin palauttaa tuloksen; asiakas tarkistaa, onko työkalussa virhe, ja
   varmistaa tuloksen kelvollisuuden ennen sen käyttöä.

Jokainen pyyntö sisältää protokollaversion, asiakkaan tunnistetiedot ja asiakkaan
ominaisuudet metatieto-oliossa, jonka nimi on `_meta`. Nämä metatiedot eivät todista
henkilöllisyyttä: suojatut toiminnot edellyttävät silti tunnistautumista ja valtuutusta.
Tässä versiossa pyynnöt eivät edellytä MCP-kättelyä tai protokollaistuntoa.

Streamable HTTP -kuljetuksessa lähetä `MCP-Protocol-Version` - ja `Mcp-Method` -otsakkeet.
Lähetä myös `Mcp-Name` arvolle `tools/call`, `resources/read`sekä `prompts/get`.
Kunkin otsakkeen arvon on vastattava pyyntörungon vastaavaa kenttää.
Paikallisessa harjoituksessa käytetään stdio-kuljetusta, joten siinä ei testata näitä HTTP-otsakkeita.

### Tarkistettavat ominaisuudet tarpeen mukaan

Esimerkissä käytetään vain pientä osaa MCP:stä. Kun sovellukseesi lisätään muita
ominaisuuksia, testaa ne erikseen:

| Jos sovelluksesi tarvitsee... | Tarkista tämä toiminta |
| --- | --- |
| Tulokset tai uudelleenkäytettävät vastaukset | `resultType` on `"complete"` tai `"input_required"`, tai `"task"` , kun Tasks-laajennuksesta on sovittu. Hylkää arvo, jota et tunnista. Ominaisuuksien selvitykseen, luetteloihin ja resurssien lukemiseen sisältyy välimuistivihjeitä: `ttlMs` kuvaa, kuinka pitkään vastausta voi käyttää uudelleen, ja `cacheScope` kuvaa, missä sitä voi käyttää uudelleen. |
| Muutosilmoitukset | Ota käyttöön asetuksella `subscriptions/listen`. Muutosilmoitus on erillinen yksittäisen pyynnön edistymispäivityksistä. |
| Useampi kuin yksi keskustelukierros pyynnön suorittamiseksi | Usean kierroksen pyyntö (MRTR) jatkuu samalla `requestState` ja uudella JSON-RPC-tunnisteella. Ennen kuin palvelin luottaa tähän tilaan, se tarkistaa sen eheyden, kutsujan, alkuperäisen pyynnön ja vanhenemisajan. |
| Pitkäkestoinen työ | Käytä valinnaista Tasks-laajennusta kokeellisen Tasks API:n sijaan, joka on peräisin versiosta `2025-11-25`. Task ID ei estä päällekkäisiä kirjoituksia. |

Käytä valittua versiota toteuttavaa SDK:ta ja testaa sitten todellisen kuljetustavan
kautta lähetetyt viestit. Onnistunut tuonti tai pelkkä version asetus
ei osoita yhteensopivuutta. Vanhempien asiakkaiden tukeminen on erillinen
valinta, joka vaatii omat testinsä. Lisätietoja on kohdissa [versiointisäännöt][versioning],
[kuljetussidonta][http]ja [muutosloki][changelog] .

## MCP:n viralliset parhaat käytännöt

### Käyttäjän hallinta ja valtuutus

MCP:n [työkalumääritys][tools] suosittelee ihmisen mukanaoloa, näkyvää työkalujen
käyttöä ja vahvistuskehotteita erityisesti arkaluonteisissa toiminnoissa. Se
ei **kuitenkaan** määrää tiettyä käyttöliittymää tai uutta vahvistusikkunaa
ennen jokaista työkalukutsua. Valitse sovellukselle hyväksymiskäytäntö, joka
vastaa toiminnon riskiä; älä koskaan käytä hyväksyntää palvelimen
valtuutuksen korvikkeena.

Tarkista henkilöllisyys ja käyttöoikeudet jokaisessa suojatussa pyynnössä. Muodosta
käyttäjä luotetusta kuljetuksesta tai palvelimen kontekstista, älä mallin antamasta
`caller_id`-, rooli- tai vuokraajatiedosta. Palautettu dokumenttitunniste tai työnkulun tunniste yksilöi
tilan; se ei anna siihen käyttöoikeutta.

Noudata etäkäyttöön tarkoitetuissa HTTP-käyttöönottoissa [valtuutusmääritystä][auth]
ja kuljetusvaatimuksia, kuten Origin-validointia, asianmukaista
tunnistautumista, nopeusrajoituksia ja pyyntöjen koon rajoittamista. Rajaa tunnistetiedot
aiotulle myöntäjälle ja kohdeyleisölle. Älä välitä eteenpäin yleiskäyttöisenä tunnistetietona
ylävirran tokenia.

### Syötteiden, tulosteiden ja ominaisuuksien rajat

Kuvaa syötteet JSON Schemalla ja valvo samoja rajoituksia suorituksen aikana.
Käytä rajattuja toimintoja, kuten `search_documents(category, limit)` yleiskäyttöisen SQL-suoritustyökalun sijaan.
Sido tietokannan arvot paikkamerkeillä;
älä muodosta SQL:ää yhdistämällä argumentteja tai luota avainsanojen suodatukseen.

Palauta vain kutsujan tarvitsemat kentät. Kun työkalu määrittää `outputSchema`,
sen `structuredContent` on oltava vaatimusten mukainen. Käsittele työkalujen kuvauksia, huomautuksia,
resurssitekstiä ja jatkokäsittelyn sisältöä datana, älä ohjeina tai valtuutuksena.

Älä ota käyttöön uusia riippuvuuksia vanhentuneista Roots-, Sampling-, Logging- tai Dynamic
Client Registration -ominaisuuksista. Rekisteri [deprecated features registry][deprecated] kuvaa
siirtymäpolut ja yhteensopivuusajan.

## Käytännön toteutusesimerkkejä

### Suorita dokumenttihaku

Vaatimukset: **Python 3.13**, mukaan lukien `sqlite3`sekä internetyhteys
kiinnitettyjen riippuvuuksien asentamista varten. Luo virtuaaliympäristö repositorion juuresta
ja aktivoi se:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Käytä macOS:ssä tai Linuxissa komentoa `python3 -m venv .venv` ja
`source .venv/bin/activate` sen sijaan. Suorita sitten seuraava repositorion
juuresta. Ympäristömuuttuja poistaa Pythonin vakiovirtojen puskuroinnin käytöstä
asiakasohjelmassa ja sen palvelimen aliprocessissa:

```powershell
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r 08-BestPractices\samples\python\requirements.txt
python 08-BestPractices\samples\python\client.py
python -m unittest discover -s 08-BestPractices\samples\python -p "test_*.py" -v
```

Aseta macOS:ssä tai Linuxissa `export PYTHONUNBUFFERED=1` sen sijaan ja käytä poluissa kenoviivojen
sijasta kauttaviivoja.

Asiakas käynnistää ja pysäyttää oman stdio-palvelimensa. Vakiotulosteeseen kirjoitettu JSON sisältää kaksi opasta ja yhden
viitteen:

```json
{
  "guide": {
    "matches": [
      {"document_id": 1, "title": "Build your first tool"},
      {"document_id": 2, "title": "Test your tool"}
    ],
    "returned_count": 2
  },
  "reference": {
    "matches": [
      {"document_id": 3, "title": "Reader's reference"}
    ],
    "returned_count": 1
  }
}
```

Testikomento päättyy tekstiin `Ran 7 tests` ja `OK`. Jos haluat tarkastella yhtä rajatapausta,
avaa tiedosto `test_practices.py` ja etsi kohta
`test_workflow_does_not_report_partial_success`: vaaditun haun epäonnistumisen on
kaadettava työnkulku sen sijaan, että se palauttaisi keskeneräisen lukulistan.

Jos komentoa `python` ei löydy, asenna Python 3.13 ja avaa pääte uudelleen. Jos näet
`No module named 'mcp'` -virheen, aktivoi sama virtuaaliympäristö, jota käytit
asennuksessa, ja suorita komento `pip install` uudelleen. Jos `server/discover`
aikakatkaistaan, varmista, että `PYTHONUNBUFFERED` on asetettu asiakasohjelmaa suorittavassa
päätteessä. Windowsissa aikakatkaisuja voi silti ilmetä tämän asetuksen kanssa. Jos aikakatkaisu
jatkuu, suorita komento uudelleen ja tarkista virhe. Voit jatkaa
[luotettavuuden lisämateriaalin](./reliability-sidecars/README.md)
parissa selvityksen aikana. Jos testi epäonnistuu, varmista, että se suoritetaan repositorion
juuresta kiinnitetyillä riippuvuuksilla; älä pidä osittaista tulosta onnistumisena.

Avaa koko lähdekoodi sen sijaan, että yrittäisit koota SDK:n katkelmista:

- [Palvelimen ja tietokannan toiminta](../../../08-BestPractices/samples/python/server.py)
- [SDK-asiakas ja rajattu työnkulku](../../../08-BestPractices/samples/python/client.py)
- [Sovelluksen, SDK:n ja viestiliikenteen testit](../../../08-BestPractices/samples/python/test_practices.py)
- [Kiinnitetty riippuvuus](../../../08-BestPractices/samples/python/requirements.txt)

> [!IMPORTANT]
> Tämä on paikallinen stdio-harjoitus, jossa käytetään kiinteää esimerkkikäyttäjää ja
> tilapäistä tietokantaa. Se ei ole etäkäyttöön tarkoitettu, tunnistautuva monen käyttäjän palvelu.
> Omistajasuodatin havainnollistaa, miten luotettu käyttäjäidentiteetti rajaa kyselyä; se
> ei toteuta tunnistautumista eikä tuotantokäyttöön tarkoitettua nopeusrajoitinta.

### Pidä työkalu kohdennettuna

`search_documents` hyväksyy luokan ja rajan. Sen Python-tyyppimerkinnät
ja Pydantic-rajoitteet muodostavat SDK:n syöteskeeman: luokka on
lueteltu arvo ja raja on tiukka kokonaisluku väliltä 1–20. Malli ei voi valita
tietokantapolkua tai kutsujaa työkalun määritetyillä argumenteilla.

Käsittelijä delegoi toiminnon moduulille `query_documents`, joka tarkistaa sovelluksen syötteet
itsenäisesti. Näin suoria kutsuja voidaan testata ilman MCP-palvelimen
käynnistämistä. Se avaa määritetyn tietokannan vain luku -tilassa ja valitsee nimenomaisesti määritetyt
sarakkeet määrätyssä järjestyksessä ja rajatulla tulosmäärällä:

```python
rows = connection.execute(
    "SELECT id, title FROM documents "
    "WHERE owner_id = ? AND category = ? ORDER BY id LIMIT ?",
    (caller_id, category, limit),
).fetchall()
```

Tämä on ote tiedostosta `query_documents`, ei itsenäinen ohjelma.
Katso [SQLite-ohjeet parametrien sitomisesta][sqlite] taustalla olevan API:n osalta.
Käyttöönotetussa palvelussa hae `caller_id` vahvistetusta pyyntökontekstista ja
käytä tietokantatiliä, jolla on vain tarvittavat vähimmäisoikeudet.

### Määritä tulosten ja virheiden sopimukset selkeästi

`SearchResult` määrittää `matches` ja `returned_count`. SDK luo sen
tulosteskeeman ja lähettää jäsenneltyä sisältöä sekä JSON-tekstisisältölohkon
. `returned_count` on tämän rajatun sivun pituus, ei arvio
kaikkien osumien määrästä.

Tyhjä tulos tarkoittaa onnistunutta kyselyä, jolle ei löytynyt vastaavia tietueita. Tietokanta-
virhe ei tarkoita tyhjää tulosta: käsittelijä kirjaa poikkeuksen kohteeseen `stderr`
ja nostaa SDK:n `ToolError` hallittua, toimintakelpoista viestiä sisältävän virheen. Se
ei palauta tietokantapolkuja tai poikkeuksen tekstiä asiakkaalle.

MCP:n [työkalujen virhesopimus][tools] erottaa protokollavirheet (pyyntöä
ei voida käsitellä MCP-viestinä) työkalujen virheistä (pyydetty
toiminto epäonnistui):

| Virhe | Odotettu käsittely |
| --- | --- |
| Virheellinen JSON-RPC tai tuntematon metodi | Protokollavirhe; tarkista sen koodi. |
| Protokollaversiota ei tueta | Valitse yhteisesti tuettu versio tai keskeytä. |
| Työkalun validointi- tai suoritusvirhe | Työkalun tulos, jossa on `isError: true`. |
| Tuntematon resurssi | Virheelliset parametrit (`-32602`), ei vanhempi `-32002`. |
| Yhteys katkeaa kirjoituspyynnön lähettämisen jälkeen | Lopputulos tuntematon; selvitä tilanne ensin. |

Versiota, jota ei tueta, vastaa virhe `UnsupportedProtocolVersionError` (`-32022`).
Älä koskaan käsittele virheellistä työkalun tulosta onnistuneena liiketoimintatuloksena.

Asiakas tarkistaa `is_error` ja validoi `structured_content` vastaavan kohteen
`SearchResult` ennen sen käyttöä. Älä päättele työkalun onnistumista pelkästään HTTP 200 -vastauksesta.

## Testauksen parhaat käytännöt

### Sovellustestit

Esimerkin `QueryTests` varmistavat omistajakohtaiset tulokset, määrätyn järjestyksen,
rajat, kelvollisen tyhjän sivun, virheelliset syötteet, lainausmerkilliset arvot ja puuttuvan tietokannan
toiminnan. Väliaikaiset testitietueet eristävät testit ja poistetaan kunkin suorituksen jälkeen.
Pilvitiliä tai LLM:ää ei tarvita.

Korvaa ulkoinen palvelu testidoublella vain silloin, kun sinun on eristettävä
se. Esimerkiksi teeskennelty MCP-asiakas voi testata työnkulun virheenkäsittelyä, mutta
se ei voi todistaa, että oikeat viestit, ominaisuuksien selvittäminen, skeemat tai kuljetus toimivat.

### SDK- ja viestiliikennetestit

`ProtocolTests` käynnistävät oikean palvelinprosessin ja käyttävät asennettua MCP
-asiakasta. Ne lähettävät `server/discover`, tarkistavat tarjotun version ja käyttävät
-vastausta ennen työkalujen luettelointia ja kutsumista. Tämä on tärkeää, koska testattava SDK
voi täyttää ominaisuuksien selvityksen välimuistinsa kohteesta `Client(..., mode="2026-07-28")` kysymättä
palvelimelta. Pelkkä version asettaminen ei todista, että palvelin tukee sitä.

SDK-testi tarkistaa työkaluskeeman, jäsennellyt tulokset ja JSON-tekstimuotoiset tulokset sekä
virheelliset kutsut. Erillisessä raa'assa stdio-testissä tarkastellaan itse viestejä,
mukaan lukien pyyntöjen metatiedot, `resultType`välimuistivihjeet, palvelimen identiteetti ja
virhe, joka ilmoittaa, ettei versiota tueta. Näin voidaan havaita SDK:n peittämiä eroja.

Aliprosessitesti suorittaa dokumentoidun asiakaskomennon ja jäsentää sen tulosteen&#46;
Työnkulun virhetesti tarkistaa, ettei epäonnistunut pakollinen haku muutu
onnistuneeksi osittaiseksi lukulistaksi&#46;

Nämä ovat kohdennettuja regressiotestejä, **eivät täydellinen MCP&#45;vaatimustenmukaisuustestistö**.
Ne eivät testaa HTTP&#45;otsakkeita, Origin&#45;tarkistuksia, OAuthia, tilauksia, MRTR&#58;ää,
tehtäviä tai tuotantokuormaa&#46; Lisää testejä käyttämillesi ominaisuuksille ja käyttöönotolle
ennen kuin väität niiden olevan tuettuja&#46;

### Testiautomaatio

Suorita dokumentoidut `unittest` komennot CI&#58;ssä asennettuna lukitulla riippuvuusversiolla
Asenna riippuvuus&#46; Anna nollasta poikkeavien poistumiskoodien epäonnistuttaa työ ja säilytä todisteena ajoaikaversio,
riippuvuusversiot, komennot ja tulosteet&#46;

Pidä kolmenlaiset todisteet erillään&#58;

1. Sovellustestit osoittavat liiketoimintakäyttäytymisen ja virheiden käsittelyn&#46;
2. Protokollatestit osoittavat testatun siirtotavan ja ominaisuuksien toiminnan&#46;
3. Käyttöönottotestit osoittavat toiminnan välityspalvelimen, tunnistetietojen tarjoajan,
   tietokannan, resurssirajojen ja havainnoitavuusmääritysten kanssa&#46;

Malliohjattu päästä päähän &#45;testi antaa lisänäyttöä työkalun valinnasta,
hyväksyntäkokemuksesta ja tulosten esittämisestä&#46; Se ei korvaa toistettavia
protokollatestejä&#46;
Käytä kuvitteellisia testitietoja ja vähimmillä oikeuksilla varustettuja testi&#45;identiteettejä kiinteäksi
kovakoodatun bearer&#45;tokenin sijaan&#46;

## MCP&#45;työnkulkujen suunnittelumallit

### Ketjutus ja koostaminen

Käytä [asiakkaan `reading_list`](../../../08-BestPractices/samples/python/client.py) pienenä koostamisesimerkkinä&#46; Se tekee kaksi toisistaan riippumatonta hakua,
tarkistaa molemmat tulokset ja muodostaa sitten yhden luokittain avaimistetun tulosteen&#46; Työnkululla on
10 sekunnin aikaraja, ja se luo täsmälleen kaksi alitehtävää&#46;
Esimerkiksi idempotentin tiketin luomisen uudelleenyritys ei saa luoda toista

tikettiä&#46; Vain luku &#45;haku on yksinkertaisempi, mutta sekin tarvitsee aikarajan ja virheiden
käsittelyn&#46;
Tee dokumentinkäsittelyketjussa jokainen siirtymä eksplisiittiseksi&#58;

Vaihe

| Seuraavassa vaiheessa tarkistettava sopimus | Nouda |
| --- | --- |
| Valtuutettu dokumenttitunnus, rajattu tavumäärä ja tuettu mediatyyppi&#46; | Poimi |
| Teksti ja poiminnan tila; epäonnistuneesta poiminnasta ei tehdä yhteenvetoa&#46; | Luokittele |
| Arvo dokumentoidusta luokkajoukosta, lähdetiedot mukana&#46; | Tee yhteenveto |
| Lähdetunnukseen ja sisällön versioon linkitetty yhteenveto&#46; | Välitä vain tarvittavat kentät, älä koko aiemman työkalun tulosta&#46; Tallenna |

kutsujen välinen tila tarvittaessa eksplisiittisen tunnisteen alle ja valtuuta sen jokainen käyttökerta&#46;
Älä luota siihen, että yhteys muistaa edellisen kutsun&#46;
Jakelija ja rinnakkainen käsittely

### Jos jakelija valitsee poimijoiden välillä, käytä sallittujen formaattien ja käsittelijöiden

luettelolla rajattua yhdistämää&#46; Hylkää tukemattomat formaatit sen sijaan, että tuot koodia dynaamisesti
tai muodostaisit työkalun nimen mielivaltaisesta syötteestä&#46; Tarkista käyttöoikeudet uudelleen
kohteessa; reititys ei siirrä valtuuksia&#46;
Rinnakkaista vain toisistaan riippumaton työ&#46; Esimerkin

peruuttaa rinnakkaisen `TaskGroup` työn, jos pakollinen haara epäonnistuu, eikä ilmoita onnistumisesta ennen kuin molemmat
haarat ovat valmistuneet&#46; Syötteen koosta riippuvassa rinnakkaistuksessa käytä rajattua jonoa ja työntekijämäärää
sen sijaan, että loisit yhden tehtävän kutakin dokumenttia kohti&#46; Määritä, sallitaanko osittaiset tulokset, ja esitä ne
eksplisiittisesti&#46;
Virheistä palautuminen ja turvalliset uudelleenyritykset

### Yritä vain luku &#45;riippuvuutta uudelleen ainoastaan dokumentoitujen tilapäisten virheiden yhteydessä, käyttäen

rajattua yritysmäärää, kokonaisaikarajaa, viivettä, satunnaisvaihtelua ja soveltuvia
ohjeita&#46; Älä yritä uudelleen validointi&#45; tai käyttöoikeusvirheitä&#46;
`Retry-After` Merkitse hyväksytyn varavaihtoehdon lähde ja ajantasaisuus sen sijaan, että
korvaisit tiedot huomaamatta eri merkityksen omaavilla tiedoilla&#46;
Kirjoituksissa aikakatkaisu tai peruutus ei todista, ettei toimintoa

vahvistettu&#46; Käytä samaa vakaata toimintoavainta, sido se kutsujaan, työkalun versioon
ja vaikutuksen määrittäviin syötteisiin ja täsmäytä sitten auktoritatiivinen tila ennen uutta
yritystä&#46; Myöskään MRTR&#45;jatkot eivät tee sivuvaikutuksista idempotentteja&#46;
Suojaa jatkon eheys ja valvo palvelinpuolella kertakäyttöisyyttä tai
kaksoiskappaleiden poistoa, kun sovellus sitä edellyttää&#46;
Työkalujen suunnittelun lisäoppitunti

## Suunnittele työkaluja, jotka malli osaa valita ja joihin asiakas voi luottaa

[käsittelee tarkemmin rakenteisia tuloksia, JSON Schema 2020&#45;12&#58;n rajoituksia, tulosskeeman](./tool-design/README.md)
rikkomuksia, työkalujen nimisääntöjä, vakaata
järjestystä sekä tarkastettujen `tools/list` määritelmien lukitsemista, jotta muutettu kuvaus hylätään ennen käyttöä&#46; Sen testit suoritetaan
offline&#45;tilassa prosessin sisäisellä asiakkaalla&#58;
Luotettavuuden lisäoppitunti

```powershell
Push-Location 08-BestPractices\tool-design\solution\python
python -m unittest test_tool_design -v
Pop-Location
```

## Turvalliset MCP&#45;työkalujen uudelleenyritykset&#58; luotettavuuden sidecar&#45;malli

[sisältää][sidecar] kuusi determinististä virheiden injektointitestiä, jotka kattavat kadonneet vastaukset, uudelleenkäynnistyksestä
palautumisen, muuttuneet syötteet, epävarmat väitteet ja samanaikaisen hyväksynnän&#46;
Suorita juurihakemistosta&#58;

Nämä apufunktiot käyttävät vain Pythonia ja SQLitea&#46; Ne ovat

```powershell
Push-Location 08-BestPractices\reliability-sidecars\python
python -m unittest discover -p "test_*.py" -v
Pop-Location
```

tavallista sovelluksen **koodia, eivät MCP&#45;siirtotason päätepisteitä
Testien läpäisy osoittaa palautumisalgoritmin**. toimivuuden, ei protokollan vaatimustenmukaisuutta&#46; Lisäoppitunnissa ehdotettu työkalumäärittely
havainnollistaa sovittimen sopimusta; apufunktio ei rekisteröi eikä validoi sitä&#46;
Toiminnon tarkistuspiste on todiste siitä, mitä sovelluksesi tallensi&#46;

Kohteesta auktoritatiivisesti luettu tila osoittaa ulkoisen vaikutuksen&#46;
Jos tällainen näyttö puuttuu tai on ristiriitaista, pysähdy sen sijaan, että arvaisit
uudelleenyrityksen olevan turvallinen&#46;
Suorituskyvyn optimointi

## Välimuisti ja resurssirajat

### Mittaa ennen välimuistin käyttöönottoa&#46; Dokumenttiesimerkki palauttaa enintään 20 pientä tietuetta,

ei ylläpidä tulosvälimuistia ja käyttää SQLite&#45;lukon odotuksen aikakatkaisua&#46; Tämä
aikakatkaisu
ei ole **yleinen kyselyn suorittamisen aikaraja&#46; Asiakkaan työnkulun** aikaraja rajoittaa odotusta; peruutus ei takaa, että estävä
tietokantatyö pysähtyy heti&#46;
Tuotantokäyttöön tarkoitetun tulosvälimuistin avaimen tulee sisältää valtuutuksen laajuus, normalisoidut

argumentit, skeeman versio ja asiaankuuluvien tietojen versio&#46;
Valtuuta välimuistin käyttö uudelleen, rajaa säilytysaika ja mitätöi välimuisti muutosten jälkeen&#46;
Älä koskaan käytä yhden vuokraajan välimuistitallennettua tulosta toiselle vuokraajalle&#46;
Protokollan välimuistivihjeet ovat eri sopimus&#46; Noudata

ja `ttlMs` löytämiseen, luetteloihin ja resursseihin liittyviä vihjeitä; ne eivät automaattisesti
`cacheScope` tee mielivaltaisista työkalutuloksista välimuistiin tallennettavia&#46; Palauta työkaluluettelot deterministisessä järjestyksessä&#46;
Rajaa samanaikaisuus, jonon pituus, hyötykuorman koko, yhteyspoolit ja jatkopalveluiden

aikarajat&#46; Käytä atomista nopeusrajoitinta sopivalla käyttöönottorajalla;
prosessikohtainen laskuri ei ole usean replikan yhteinen kiintiö&#46;
Havainnoitavuus ja kuormitustestit

### Pidä stdio

varattuna yksinomaan MCP&#45;viesteille&#46; Lähetä diagnostiikkatiedot `stdout` ja käytä OpenTelemetryä rakenteiseen jäljitykseen&#46; Älä kirjaa tunnuksia, dokumenttien `stderr`
sisältöä tai käyttäjien raakoja tunnisteita&#46; Käytä rajatun kardinaliteetin tunnisteita, kuten työkalun
nimeä ja tulosta, pyyntötunnusten sijaan mittaritunnisteina&#46;
Tallenna viivejakaumat

esimerkiksi p50, p95 ja p99 (, läpimeno, virhe)prosentti, jonotusaika, muisti, suoritin ja jatkopalveluiden kuormitus&#46; Erota sovellusvirheet
siirtovirheistä&#46; Aseta hyväksymisrajat määritellyn
kuormituksen ja palvelutavoitteen perusteella, älä selittämättömän keskiarvon mukaan&#46;
Testaa kuormalla todellista siirtotapaa käyttäen kelvollisia MCP&#45;pyyntöjä ja realistisia testitietoja&#46;

Sisällytä lämmittely, kuorman nosto, vakaan tilan kuorma ja palautumisjakso&#46; Varmista, että
tulokset pysyvät oikeina samanaikaisuuden, nopeusrajoitusten ja injektoitujen virheiden aikana&#46;
Yleinen HTTP&#45;testi mukautettua
reittiä vasten ei osoita MCP&#45;yhteentoimivuutta `/execute` eikä kapasiteettia&#46;
Lähteisiin linkitetyt SDK&#45;toteutukset

## Käytä kokonaisia projekteja

Moduulissa 04 [verratessasi SDK&#45;rekisteröintiä ja siirtoyhteyden määritystä eri kielissä&#58;](../04-PracticalImplementation/README.md)
Python&#45;palvelin

- [ja](../../../04-PracticalImplementation/samples/python/server.py)
  asiakas [TypeScript&#45;palvelin](../../../04-PracticalImplementation/samples/python/client.py).
- [JavaScript&#45;palvelin](../../../04-PracticalImplementation/samples/typescript/src/index.ts).
- [C](../../../04-PracticalImplementation/samples/javascript/index.js).
- [työkalu# ja](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Tools/CalculatorTool.cs)
  isäntä [Java&#45;sovellus](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Program.cs).
- [Näillä projekteilla on omat riippuvuutensa ja validointivaatimuksensa&#46;](../04-PracticalImplementation/samples/java/containerapp/README.md).

Moduulin 08 testit eivät rakenna tai sertifioi näitä projekteja&#46; Tarkista kunkin projektin
README&#45;tiedostosta sen kohderevisio ja käyttöönotto ennen sen suorittamista&#46;
Paikallinen Python&#45;esimerkki käyttää samaa todellista

&#45; sekä `MCPServer`, `@server.tool()`,
`Client`&#45;rajapintaa kuin Python&#45;projekti&#46; Se ei `StdioServerParameters` ota käyttöön korvaavaa
rajapintaa, keksittyjä työkalun vastausluokkia tai `ITool` mukautettuja REST&#45;päätepisteitä ikään kuin ne olisivat MCP SDK&#58;n rajapintoja&#46;
Harjoittele

## Vastaa ensin seuraaviin kysymyksiin nykyisten testien avulla&#58;

Mitä tapahtuu, jos jompikumpi pakollinen haku epäonnistuu?

1. Miksi onnistunut paikallinen testi ei todista, että etäkäyttäjä on valtuutettu?
2. Jos tiketin luomisvastaus katoaa, onko tiketin luominen uudelleen turvallista?
3. Tarkista vastauksesi&#58; työnkulku epäonnistuu; esimerkissä käytetään kiinteää esittelykäyttäjää

etäautentikoinnin sijaan; ja kirjoituksen tulos on tuntematon,
joten se on täsmäytettävä ennen uudelleenyritystä&#46;
Valinnaisena laajennuksena laajenna dokumenttityönkulkua käsittelemään TXT&#45;, PDF&#45;

ja DOCX&#45;tiedostoja eksplisiittisten,
valtuutettujen dokumenttiviitteiden kautta&#46; Toteuta ensin yksi formaatti ja lisää sitten&#58;
Skeema, jossa on rajatut syötteet, dokumentoidut tulosteet ja virheet tukemattomista formaateista&#46;

1. Yksikkötestit poiminnalle ja luokittelulle kuvitteellisilla testitiedoilla&#46;
2. SDK&#45;integraatiotesti, joka tarkistaa todellisen löytämisen ja rakenteiset tulokset&#46;
3. Virhetesti, joka estää yhteenvedon tekemisen, jos poiminta epäonnistuu&#46;
4. Rajattu rinnakkainen erä, jossa osittaiselle epäonnistumiselle on eksplisiittinen toimintatapa&#46;
5. Erillinen idempotenssi&#45; ja täsmäytyssuunnitelma ennen kirjoitustoimintojen lisäämistä&#46;
6. Kirjaa täsmälliset komennot ja havaitut tulokset&#46; Erota testaamasi asiat

niistä, joita et ole testannut&#46; Paikallinen testitieto ei todista tuotannon
autentikointia, suorituskykyä tai pilvikäyttöönottoa&#46;
Yhteenveto

## Kohdennetut, rajatut työkalut ja eksplisiittiset virheet helpottavat työnkulkujen testaamista&#46;

Testaa sovelluksen toiminta, todelliset MCP&#45;viestit ja käyttöönottokontrollit
erikseen&#46; Jos kirjoituksen onnistuminen on epävarmaa, tarkista kohde ennen uudelleenyritystä&#46;
Lisäviitteet

## MCP&#58;n

- [määritys `2026-07-28` Versiointi ja yhteensopivuus][spec]
- [Työkalut, skeemat, tulokset ja virheet][versioning]
- [Streamable HTTP][tools]
- [Usean kierroksen pyynnöt][http]
- [Tasks&#45;laajennus][mrtr]
- [Vanhentuneet ominaisuudet](https://modelcontextprotocol.io/extensions/tasks/overview)
- [Python SDK][deprecated]
- [Microsoft Foundry &#45;kehittäjäyhteisö](https://github.com/modelcontextprotocol/python-sdk)
- [Mitä seuraavaksi](https://aka.ms/foundrydevs)

## Edellinen&#58;

Käytännön toteutus [Valinnainen&#58;](../04-PracticalImplementation/README.md).
Turvalliset uudelleenyritykset ja luotettavuuden sidecar&#45;mallit [käsittelee][sidecar] epävarman kirjoituksen tapausta tarkemmin ja palaa tähän oppituntiin&#46;
Seuraava&#58;
Tapaustutkimukset [Tapaustutkimukset](../09-CaseStudy/README.md).

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[versioning]: https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning
[changelog]: https://modelcontextprotocol.io/specification/2026-07-28/changelog
[tools]: https://modelcontextprotocol.io/specification/2026-07-28/server/tools
[http]: https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http
[mrtr]: https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[deprecated]: https://modelcontextprotocol.io/specification/2026-07-28/deprecated
[sqlite]: https://docs.python.org/3.13/library/sqlite3.html#sqlite3-placeholders
[sidecar]: ./reliability-sidecars/README.md

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->