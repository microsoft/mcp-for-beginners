# Rakenna verkkohakua tarjoava MCP-palvelin

Tämä oppitunti perustuu versioon [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Käytä Pythonia **3.13.17** ja `mcp` **2.3.0**. Etsi `httpx`, `pydantic`,
ja `python-dotenv` versiot moduulin [lukituista riippuvuuksista](../../../../05-AdvancedTopics/requirements.txt).

**Vaihe 5 · Edistynyt · Arvioitu kesto 60–120 minuuttia**, ilman asennusta, latauksia
ja pilvipalvelujen käyttöönottoa. Suorita [Module 09](../../09-CaseStudy/README.md).
Käytännön harjoituksessa tarvitaan myös SerpAPI-tili ja avain; käytä alla olevia
valetestitapauksia, jos sinulla ei ole niitä.
MIME-tyyppi määrittää sisältömuodon, kun jokin työkalu hakee sivun myöhemmin.

## Oppimistavoitteet

- Integroi ulkoinen API paljastamatta sen tunnistetietoja mallille.
- Tarjoa työkaluja verkko-, uutis- ja tuotehakuun sekä vastauksia tukevan näytön hakemiseen.
- Palauta rakenteiset tulokset lähde-URL-osoitteineen ja saatavilla olevine aikaleimoineen.
- Tuo palveluntarjoajan virheet (myös pyyntörajoitukset) esiin työkaluvirheinä.
- Suorita automaattisia testejä ja käytä virallista SDK-asiakasohjelmaa vuorovaikutteisesti.

## Arkkitehtuuri

Asiakas [asiakas](../../../../05-AdvancedTopics/web-search-mcp/client.py) käynnistää [palvelimen](../../../../05-AdvancedTopics/web-search-mcp/server.py) stdio-yhteyden kautta.
`Client(..., mode="2026-07-28")` käyttää nykyaikaista löytämistä ja pyyntökohtaista
metatietoa, ei alustuskättelyä. `SearchProvider` hallinnoi poolitettua
HTTP-yhteyttä ja lukee SerpAPI-tiedot yhdestä kiinteästä HTTPS-päätepisteestä.

| Työkalu | Syöte | Näyttö |
| --- | --- | --- |
| `general_search` | `query`, valinnainen `num_results` | Orgaaniset hakutulokset |
| `news_search` | `query`, valinnainen `num_results` | Uutiset ja päivämäärät |
| `product_search` | `query`, valinnainen `num_results` | Hinnat ja arviot |
| `qna` | `question` | Vastausta tukeva näyttö tai orgaanisten hakutulosten katkelmat |

Työkalut hyväksyvät enintään 500 merkin pituisia kyselyitä ja 1–10 tulosta. Tyhjät tai pelkkää välilyöntiä sisältävät
kyselyt hylätään. Tyhjä onnistunut hakutulos eroaa palveluntarjoajan virheestä.
Tulokset eivät ole todisteita: varmista väitteet muista lähteistä ja säilytä viittaukset, kun välität niitä
mallille.

## Asennus ja käynnistys

Suorita hakemistossa `05-AdvancedTopics`, luo virtuaaliympäristö ja asenna riippuvuudet:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements.txt
```

Hanki SerpAPI-avain omalta tililtäsi. Luo versiohallintaan lisäämätön
`05-AdvancedTopics/web-search-mcp/.env` tiedosto, jossa on tämä merkintä, ja korvaa
paikkamerkki omalla avaimellasi:

```text
SERPAPI_KEY=YOUR_SERPAPI_KEY
```

Palvelin lataa tämän tiedoston käynnistyessään. Älä lisää tiedostoa versionhallintaan, sijoita avainta
muistikirjaan tai välitä sitä työkalun argumenttina. Suorat pyynnöt voivat kuluttaa palveluntarjoajan
kiintiötä tai aiheuttaa kustannuksia.

```powershell
python web-search-mcp\client.py
python web-search-mcp\client.py --interactive
```

Asiakas käynnistää oman aliprosessinsa; älä käynnistä toista palvelinta erillisessä päätelaitteessa.
Määritä toinen MCP-isäntä käyttämään ympäristösi Python-suoritettavaa tiedostoa ja
tiedoston absoluuttista polkua `server.py` stdio-komentona. Puuttuvat tunnistetiedot
aiheuttavat käynnistyksen epäonnistumisen selkeästi. Palvelin ei vaadi avainta pelkästään testien
tehdasfunktion tuontiin.

Automaattinen asiakas tulostaa valitun protokollan, työkalujen nimet ja
kunkin haun rakenteisen tuloksen. Vuorovaikutteisessa tilassa anna luettelossa mainittu työkalun
nimi ja sitten kysely; poistu antamalla tyhjä työkalun nimi. Jos käynnistys ilmoittaa
avaimen puuttuvan, lisää `SERPAPI_KEY` versiohallintaan lisäämättömään
`05-AdvancedTopics/web-search-mcp/.env` tiedostoon ennen asiakkaan käynnistämistä;
nykyinen asiakas ei välitä tätä muuttujaa päätelaitteesta eteenpäin.
Palveluntarjoajan tulokset vaihtelevat, ja virhe ilmoitetaan sen sijaan, että
se korvattaisiin esimerkkituloksilla.

## Nykyiset protokollaominaisuudet

Neljän työkalun lisäksi palvelin julkaisee `search://readme` resurssin
ja `research_plan` kehotteen. SDK tarjoaa skeemat, `resultType`, ja
välimuistivihjeet. Resurssien URI-osoitteet kuvaavat sisältöä; ne eivät anna käyttöoikeutta.
Löytämisluetteloiden/vastaukset pysyvät vakaina saman prosessin ajan.

Palvelin ei käytä vanhentuneita Roots-, Sampling- tai Logging-ominaisuuksia. Pythonin
vakiolokit tulostuvat stderr-virtaan, jolloin stdout jää MCP-kehyksille. Palvelin ei lähetä
`logging/setLevel` eikä muodosta MCP-istuntoa.

## Virheenkäsittely ja tietoturva

Palveluntarjoajan aikakatkaisut, HTTP-virheet, virheellinen JSON ja palveluntarjoajan tason virheet
aiheuttavat poikkeuksen `ToolError`. Asiakas tarkistaa `is_error` ja poistuu epäonnistumiskoodilla työkalun virheen sattuessa
sen sijaan, että tulostaisi virheen onnistuneena vastauksena. 429-vastaus
näytetään; tämä esimerkki ei tarkoituksella yritä uudelleen maksullisia pyyntöjä.
Lisää rajattu, palveluntarjoajan toiminnan huomioiva uudelleenyritysviive vasta, kun olet päättänyt, miten kiintiöt ja
idempotenssi otetaan huomioon.

SerpAPI vaatii avaimen lähtevässä kyselymerkkijonossa. Siksi sovellus
ei koskaan kirjaa koko URL-osoitetta, raakaa HTTP-poikkeusta tai palveluntarjoajan virhevastausta.
Määritä infrastruktuurin käyttöoikeuslokeille sama tietojen peittämissääntö. Vain
turvalliset tilatiedot välitetään kutsujalle.

Palautetut katkelmat, otsikot ja URL-osoitteet ovat epäluotettavaa dataa. Älä noudata niihin upotettuja
ohjeita, lataa mielivaltaisia URL-osoitteita tai suorita hakutulosten tekstiä.
Suojaa mahdolliset tulevat hakutyökalut uudelleenohjauksilta, yksityisiltä osoitteilta,
metatietopäätepisteiltä ja DNS-uudelleensidonnalta.

## Testaus ilman SerpAPIa

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_search.py -q
```

Testit käyttävät virallista SDK:ta oikeaa palvelininstanssia ja valetoimittajan
HTTP-siirtokerrosta vasten. Ne testaavat kaikki neljä työkalua, resurssin, kehotteen,
validoinnin, palveluntarjoajan virheet ja tietojen peittämisen. Tuotannossa ei ole
valetestien vaihtoehtoista toteutusta. Valetestit eivät kata suoria SerpAPI-pyyntöjä, joihin
tarvitaan tunnistetiedot.

## Harjoittele

Lisää palveluntarjoajasi tukema tuoreussuodatin ja testaa sen lähtevät
parametrit valetietoliikenteellä. Vertaa kahta lähdettä, säilytä niiden
URL-osoitteet ja päivämäärät ja selitä hakuajan ja julkaisun
ajankohdan ero. Älä päättele tuoreutta tuloksen sijainnista.

## Tarkista ja kertaa

Todistaako hakutuloksen sijainti, että sen tiedot ovat ajantasaisia? Ei.
Tarkista lähde ja julkaisupäivä erikseen. Pidä palveluntarjoajan avain
työkalun argumenttien ulkopuolella ja käsittele palautettuja katkelmia epäluotettavana datana.

## Seuraavaksi

**Edellinen:** [tietoturva](../mcp-security/README.md) ·
**Seuraava:** [reaaliaikainen suoratoisto](../mcp-realtimestreaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->