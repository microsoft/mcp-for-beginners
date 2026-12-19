# Skaalaa tilatonta MCP-sovellusta

Tämä oppitunti perustuu versioon [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Suoritettavat esimerkit käyttävät Pythonia **3.13.17**, `mcp` **2.3.0**, ja moduulin
[lukittuja riippuvuuksia](../../../../05-AdvancedTopics/requirements.txt).

**Vaihe 5 · Edistynyt · Arvioitu kesto 60–120 minuuttia**, pois lukien ympäristön määritys, lataukset,
ja pilviprovisionointi. Suorita ensin [Moduuli 09](../../09-CaseStudy/README.md)
ja valmistele [paikallinen testiympäristö](../README.md#run-and-validate).
Skaalaus kasvattaa kapasiteettia lisäämällä resursseja tai palvelukopioita (replikoita).
Esimerkiksi p95-viive on vasteaika, jonka kuluessa tai nopeammin 95 %
mitatuista pyynnöistä valmistui.
Elinaika (TTL) on aikaväli, jonka ajan välimuistiin tallennettua tulosta voidaan käyttää uudelleen.
Idempotentti toiminto voidaan toistaa aiheuttamatta ylimääräistä vaikutusta.
Palvelimen lähettämät tapahtumat (SSE) välittävät palvelintapahtumia HTTP:n kautta. JSON-RPC on
pyyntöjen ja vastausten viestimuoto.

## Oppimistavoitteet

- Skaalaa replikoita tukeutumatta MCP-yhteyden tilaan.
- Rajaa CPU:n, I/O:n, samanaikaisuuden ja palveluntarjoajan kustannukset.
- Käytä välimuistivihjeitä ylittämättä valtuutusrajoja.
- Suunnittele virheenkäsittely ja mittaa läpäisykyky sekä häntäviive.

## Aloita todellisesta protokollasta

Käytä [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py). Se tarjoaa aritmetiikka-
työkalun, käyttää Streamable HTTP:tä ja
sitoutuu vain loopback-osoitteeseen Host- ja Origin-tarkistuksin.

Tiedostosta `05-AdvancedTopics`:

```powershell
python samples\http_server.py
```

Palvelin kuuntelee osoitteessa `http://127.0.0.1:8000` ja pysyy käynnissä, kunnes painat
Ctrl+C. Pelkkä käynnissä oleva prosessi ei osoita skaalautuvuutta. Jos
portti on jo käytössä, pysäytä toinen paikallinen palvelu tai valitse vapaa portti
esimerkin kopiossa ennen uudelleenyritystä.

Tämä on julkiseen dataan perustuva **paikallinen testiaineisto,**, ei todennettu käyttöönotto.
Suojattuja kuormia varten aloita
[OAuth-esimerkistä](../mcp-oauth2-demo/README.md) ja tutustu
[tietoturvavaatimuksiin](../mcp-security/README.md) ennen palvelun avaamista.

## Horisontaalinen ja vertikaalinen skaalaus

Jokainen nykyinen pyyntö sisältää protokollaversion ja asiakkaan ominaisuudet;
alustuskättelyä ei ole eikä `Mcp-Session-Id`. Tilattomat
replikat voivat käsitellä itsenäisiä pyyntöjä. Löytäminen ei luo kiinnipysyvää istuntoa,
eivätkä luettelot vaihtele yhteyden mukaan.

Säilytä sovelluksen tila valtuutetussa jaetussa palvelussa, johon viitataan
palvelimen nimenomaisesti luomilla tunnisteilla.
[kontekstiesimerkki](../../../../05-AdvancedTopics/samples/advanced_server.py) tallentaa tarkoituksella sen
lyhytikäiset tunnisteet yhteen prosessiin: se havainnollistaa omistajuutta ja vanhenemista,
**ei** hajautettua tallennusta. Sen siirtäminen kuormantasaajan taakse
korvaamatta tallennusta tekisi tunnisteet muilla replikoilla saavuttamattomiksi.

Vertikaalisessa skaalauksessa käytä palveluntarjoajayhteyksiä uudelleen, huomioi I/O-operaatioiden peruutus,
vältä tapahtumasilmukan estämistä ja rajaa kunkin kutsun työmäärä. Hakupalvelin
käyttää yhtä HTTP-asiakasohjelmaa uudelleen; `stream_observations` hyväksyy vain 1–10 tietuetta.
Käytä CPU-intensiiviseen työhön rajattua työprosessijoukkoa rajattomien
tehtävien luomisen sijaan.

## Välimuistitus

Löytäminen, luettelot ja resurssien lukemiset sisältävät `ttlMs` sekä `cacheScope`.
Noudata nollan TTL-arvoa ja julkisen ja yksityisen välimuistitiedon eroa.
Suojatun sisällön välimuistiavainten on sisällettävä valtuutuskonteksti ja
asiaankuuluvat parametrit; pelkkä jaettu URI ei riitä.

Palauta työkalut vakaassa järjestyksessä ja mitätöi välimuistissa olevat tiedot harkitusti.
Älä koskaan tallenna palveluntarjoajan aikakatkaisua tai valtuutusvirhettä välimuistiin tyhjänä
onnistuneena tuloksena. Noudata palveluntarjoajan tuoreus- ja lisenssiehtoja.

## Luotettavuus ja havainnoitavuus

Aseta päästä päähän -määräajat ja palveluntarjoajakohtaiset aikakatkaisut. Rajaa uudelleenyrityksiä, lisää tarvittaessa satunnaisviivettä
ja edellytä sovellustason idempotenssia uudelleen yritetyiltä sivuvaikutuksilta.
Yhteyden katkeaminen ei todista, ettei toimintoa suoritettu.
SSE-tapahtumatunnukset ja `Last-Event-ID` uudelleenlähetys eivät kuulu nykyiseen
siirtotapaan; lähetä uudelleen sopiva pyyntö uudella JSON-RPC-tunnuksella.

Mittaa pyyntötaajuutta, virhetaajuutta, jonon pituutta, resurssien käyttöä sekä p50/p95/p99
viivettä. Älä sisällytä telemetriaan tunnuksia tai yksityisiä työkalutietoja. Erota
sisäänpääsyn estot, palveluntarjoajavirheet ja protokollavirheet.

## Harjoittele ja kerää näyttöä

```powershell
python -m pytest tests\test_advanced.py tests\test_search.py -q
```

Nämä ovat toiminnallisia tarkistuksia, eivät kapasiteetin vertailutesti. Suunnittele kuormitustesti
kiinteällä työkuormalla, samanaikaisuusrajalla, tavoiteviiveellä ja virhebudjetilla.
Suorita se kahta suojattua replikaa ja jaettua kontekstivarastoa vasten. Paikalliset
tarkistukset eivät osoita hajautettua kuormaa, automaattista skaalausta tai pilvivikasietoisuutta; nämä
edellyttävät käyttöönotettua ympäristöä ja mittauksia.

## Tarkista ja kertaa

Voivatko kaksi replikaa turvallisesti jakaa tämän esimerkin kontekstitunnisteet sellaisinaan? Eivät.
Tunnisteet sijaitsevat yhdessä prosessissa. Usean replikan käyttöönotto edellyttää
valtuutettua jaettua varastoa, käyttökohtaisia tarkistuksia ja mitattua kapasiteettia sen sijaan,
että oletettaisiin toiminnallisten testien osoittavan läpäisykykytavoitteen.

## Seuraavaksi

**Edellinen:** [kutsu mallia suoraan](../mcp-sampling/README.md) ·
**Seuraava:** [tietoturva](../mcp-security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->