# URL-tilan selvitystä käyttävä asiakas Javalla

> Tämä oppitunti perustuu [MCP-määritykseen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tämä on Java-porttaus `url_client.py`, oppitunnin
[URL-tilan harjoituksen](../../README.md#run-the-url-mode-lab). Se käyttää vain virallisen MCP Java SDK:n modernia
API-rajapintaa (`io.modelcontextprotocol.modern`) versiosta
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
ja viestii Pythonin `url_server.py`kanssa. Tätä harjoitusta varten ei ole Java-palvelinta.

Asiakas näyttää palvelimen nimen, koko URL-osoitteen ja kohdepalvelimen ja
pyytää luvan ennen minkään avaamista. Se ei koskaan lähetä pyyntöä itse URL-osoitteeseen, vaan
selvittää lopputuloksen vain yrittämällä alkuperäistä uudelleen `tools/call`.

## Edellytykset

- Temurin JDK 25 (testattu versiolla 25.0.5.1+2) ja Maven 3.9.x:llä.
- Pythonin [ratkaisun](../python/README.md) ympäristö, jossa suoritetaan
  `url_server.py` ja vastaavuustarkistus.

## Koonti ja testaus

Komennolla `solution/java`:

```powershell
mvn -B -ntp verify
```

Odotuksena ovat `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` ja
`BUILD SUCCESS`. Koonti kirjoittaa `target/url-client.jar`.

## Suoritus

STDIO:n kautta asiakas käynnistää `../python/url_server.py` komennolla `python` hakemistosta
oma `PATH`-ympäristösi. Aktivoi Python-ympäristö ja suorita sitten komento kohteessa `solution/java`:

```powershell
java -jar target/url-client.jar
```

Lisää `--python <path>` käyttääksesi toista tulkkia, `--no-browser` tulostaaksesi
URL-osoitteen selaimen avaamisen sijaan tai `--city` vaihtaaksesi kaupunkia.

Kirjoita `open`. Oletusselaimesi avaa sivun. Kirjaudu sisään tekaistulla avaimella, kuten `local-process`,
ja valitse `demo-key-12345`, sitten valitse **Yhdistä**. Palaa
päätteeseen ja paina Enter.

HTTP:tä varten käynnistä palvelin hakemistossa `solution/python` ympäristö aktivoituna:

```powershell
python -W error url_server.py --http
```

Suorita sitten toisessa päätteessä hakemistossa `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

Asiakas lähettää `Bearer local-alice`, joten kirjaudu sivulle käyttäjänä `local-alice`.
Tässä suorituksessa käytettiin arvoa `--no-browser`, ja Enteriä painettiin kerran ennen kuin selaimen
vaihe oli valmis. Portti ja linkin tunniste vaihtuvat jokaisella suorituskerralla:

<!-- markdownlint-disable MD013 -->
```text
input_required: original request has ended
Server "Demo forecast" (http://127.0.0.1:8118/mcp) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Copy the full URL above into your browser.
Finish in the browser, then press Enter to retry (or type cancel):
input_required: original request has ended
The server says the browser step isn't finished yet.
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```
<!-- markdownlint-enable MD013 -->

Käynnistä palvelin uudelleen, suorita asiakas uudelleen ja kirjoita `decline` nähdäksesi selkeän
epäonnistumistuloksen:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Vastaavuuden tarkistaminen Python-asiakkaan kanssa

Kun Python-ympäristö on aktivoitu, suorita hakemistossa `solution/java`, koonnin jälkeen:

```powershell
python -W error parity_check.py
```

Odotuksena ovat `Ran 6 tests` ja `OK`. Jokainen skenaario käynnistää uuden `url_server.py`,
koska palvelin muistaa yhdistetyn avaimen. Komentosarja kirjoittaa henkilön
vastaukset ja toimii selaimena: se lataa sivun ja lähettää sitten lomakkeen käyttäen
sivun omaa `Origin`-arvoa. Oikeaa selainta ei avata. Testit osoittavat seuraavaa:

- `test_http_open_connect_and_retry`: kun portit ja linkkien tunnisteet peitetään,
  Java- ja Python-tulosteet ovat identtiset. Molemmissa näkyvät suostumus, varhainen
  uudelleenyritys ja selaimen vaihe, minkä jälkeen `complete:`.
- `test_http_decline`: identtiset tulosteet, jotka päättyvät tilaan `error: decline:`.
- `test_http_unrecognized_answer_cancels`: identtiset tulosteet;
  tuntematon vastaus peruuttaa toiminnon eikä koskaan avaa selainta.
- `test_stdio_open_connect_and_retry`: identtiset tulosteet STDIO:n kautta, ja
  sisäänkirjautuminen `local-process` onnistuu.
- `test_unknown_result_type_is_invalid_not_complete`: välityspalvelin muuttaa
  lopullisen `resultType` arvoksi `mystery`, jolloin Java-asiakas epäonnistuu tuloksen
  tulostamisen sijaan.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: välityspalvelin poistaa
  lopullisen `resultType`arvon, ja Java-asiakas hyväksyy tuloksen valmiina.
  Katso [Mitä Java SDK tekee ja mitä se ei tee tässä](#what-the-java-sdk-does-and-doesnt-do-here).

JUnit-testit hakemistossa `UrlClientTest` kattavat URL-osoitteiden tarkistuksen, ohjausmerkkien
ja niitä muistuttavien merkkien käsittelyn, suostumuksen sekä sen, ettei linkkiä avata kahdesti.

## Harjoituksen vaiheet ja todisteet

Nämä ovat oppitunnin Java-vastaavuusharjoituksen kuusi vaihetta.

1. **Ilmoita `elicitation.url` jokaisella pyynnöllä.** Asiakas rekisteröi vain
   URL-käsittelijän, jonka `ToolSpec.urlElicitation`avulla SDK muodostaa kunkin
   pyynnön asiakasominaisuudet rekisteröidyistä käsittelijöistä. `url_server.py`
   hylkää pyynnön, josta puuttuu `elicitation.url` arvolla `-32021` ennen kuin se luo
   linkin, joten sekä ensimmäinen kutsu että varhainen uudelleenyritys osoittavat tämän.
2. **Näytä palvelin, koko URL-osoite ja palvelinnimi ja pyydä sitten lupa.** Katso
   `UrlModeUser.consent`; tulosteet vastaavat Python-asiakkaan tulosteita.
3. **Avaa vasta sen jälkeen, kun `open`.** Vain `open` kutsuu `java.awt.Desktop.browse` (tai
   tulostaa URL-osoitteen arvolla `--no-browser`). Asiakkaassa ei ole koodipolkua, joka lähettäisi
   pyynnön URL-osoitteeseen. `onlyOpenStartsTheBrowser` tarkistaa suostumussäännön.
4. **Yritä alkuperäistä kutsua uudelleen.** Jokainen `callOnce()` lähettää uuden JSON-RPC-pyynnön
   uudella tunnisteella. Uudelleenyrityksessä säilyvät samat argumentit, täsmälleen sama `requestState`,
   ja `inputResponses.connect`. Palvelin hyväksyy sinetöidyn tilan, jonka se
   sitoo kutsujaan ja argumentteihin, ja suorittaa pyynnön loppuun.
5. **Hylkää tuntematon `resultType`.** SDK tekee tämän, kuten
   `test_unknown_result_type_is_invalid_not_complete` osoittaa. Puuttuva
   `resultType` on tunnettu puute, jota käsitellään seuraavaksi.
6. **Tulosta samat rivit kuin Python-asiakas.** Neljä tulostetestiä
   vertaavat koko tulostetta, mukaan lukien `complete:` ja `error: decline:` rivit.

## Mitä Java SDK tekee ja mitä se ei tee tässä

- **Tekee:** `ToolSpec.callOnce()` palauttaa joko `CallToolResult` - tai
  `InputRequiredResult`tuloksen, joten asiakas suorittaa kierrokset itse ja tulostaa kunkin
  `input_required` rivin Python-asiakkaan tavoin. `call()` suorittaisi kierrokset
  puolestasi rekisteröidyn käsittelijän kautta; katso
  [Kierrosten suorittaminen itse](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **Tekee:** Jokainen pyyntö ilmoittaa vain ne selvitystilat, joille sillä on
  käsittelijä. Tämä asiakas ilmoittaa vain URL-tilan. Python-asiakas ilmoittaa sekä lomake- että
  URL-tilan, koska sen SDK mainostaa molempia yhdelle takaisinkutsulle.
- **Ei tee:** Hylkää puuttuvaa `resultType`arvoa. Määrityksessä 2026-07-28 tulos
  sisältää `resultType`-arvon, ja asiakas käsittelee puuttuvan arvon `complete` vain
  aiempia määritysversioita käyttävillä palvelimilla. Java SDK 2.2.0 tulkitsee puuttuvan arvon
  `complete` kaikkien palvelinten tapauksessa, eivätkä tulkitut tietueet kerro,
  puuttuiko arvo, joten tämä asiakas ei voi lisätä tarkistusta. `url_client.py` hylkää sen.
- **Eroaa tarkoituksella:** Päätteen syötteen loppuminen lasketaan `cancel`.
  Python-asiakas pysähtyy virheeseen `EOFError`.
- **Eroaa tarkoituksella:** Asiakas jäsentää URL-osoitteet käyttämällä `java.net.URI`-kirjastoa, joka
  on tiukempi kuin Pythonin `urlsplit`-kirjasto. Se peruuttaa URL-osoitteen, jota `URI` ei voi jäsentää.
  Se lukee palvelinnimen raakamuotoisesta auktoriteetista, joten myös muut kuin ASCII-merkit sisältävät palvelinnimet saavat
  Punycode-varoituksen.
- **VARMENTAMATON:** oikean selaimen avaaminen käyttämällä `Desktop.browse`. Automaattiset
  tarkistukset käyttävät `--no-browser`-arvoa, joten selain ei käynnisty.
- **Ei käsitellä:** Java-pohjaista URL-tilan palvelinta, lomaketilaa, Taskseja eikä muita
  laajennuksia.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->