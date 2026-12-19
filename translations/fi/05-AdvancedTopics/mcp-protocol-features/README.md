# Protokollaominaisuudet tilattomassa MCP-sovelluksessa

Tämä oppitunti kohdistuu [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Kaikissa suoritettavissa Python-esimerkeissä käytetään **3.13.17** ja virallista `mcp` SDK:ta
**2.3.0**. Asenna [requirements-test.txt](../../../../05-AdvancedTopics/requirements-test.txt) versiolle
`pytest` **9.2.0** ja lukitulle riippuvuusjoukolle.

**Vaihe 5 · Edistynyt · Arvioitu kesto 60–120 minuuttia**, ilman ympäristön määritystä, latauksia
ja pilvipalvelujen käyttöönottoa. Suorita [Moduuli 09](../../09-CaseStudy/README.md),
ja valmistele sitten [paikallinen testiympäristö](../README.md#run-and-validate).
Elinaika (TTL) ilmaisee, kuinka kauan välimuistissa olevaa tulosta voidaan käyttää uudelleen.
JSON-RPC on pyyntöjen, vastausten ja virheiden viestimuoto.
Palvelimen lähettämät tapahtumat (SSE) kuljettavat palvelintapahtumia HTTP:n kautta.

## Oppimistavoitteet

- Selvitä palvelimen ominaisuudet ilman alustuskättelyä.
- Harjoittele työkaluja, resursseja, resurssimalleja ja kehotteita.
- Ilmoita pyyntökohtaisesta edistymisestä ja siivoa peruutettu työ.
- Suorita monen edestakaisen viestin pyyntö (MRTR).
- Erota protokollavirheet työkalun suorituksen epäonnistumisista.
- Sovella nykyisiä välimuistivihjeitä, lokituskäytäntöjä ja laajennusten rajoja.

## Suorita oikeat esimerkit

Tiedostosta `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Palvelin [-](../../../../05-AdvancedTopics/samples/advanced_server.py) ja
[asiakas](../../../../05-AdvancedTopics/samples/advanced_client.py) ovat tämän oppitunnin suoritettava lähdekoodi
oppitunnin. Asiakas käynnistää oikean stdio-aliprosessin, joka käyttää `sys.executable`,
käyttää `Client(..., mode="2026-07-28")`, ja kutsuu ominaisuuksien selvitystä, työkalujen luettelointia,
resurssin lukemista, kehotteen hakua ja käyttäjän syötettä pyytävää työkalua. Se ei kutsu
`initialize()` eikä ilmoita Roots-, Sampling- tai Logging-tukea.

Asiakas tulostaa `Protocol: 2026-07-28 complete`, työkaluluettelon, resurssin,
sekä brief- ja havaintotyökalujen tulokset. Testikomento ilmoittaa
läpäisy-/ja epäonnistumisyhteenvedon. Jos `mcp` tuonti epäonnistuu, aktivoi ympäristö tiedostosta
kansion [moduulin määritys](../README.md#run-and-validate) ja suorita komennot uudelleen.

## Ominaisuuksien selvitys ja pyyntöjen metatiedot

`server/discover` ilmoittaa tuetuista versioista, ominaisuuksista ja palvelimen
tunnistetiedoista. Jokainen pyyntö sisältää itsenäisesti oman versionsa ja asiakkaan
ominaisuudet kentässä `_meta`; asiakkaan tunnistamista suositellaan. SDK
asettaa nämä kentät automaattisesti. Ominaisuuksien selvitys ei ole todennettu istunto eikä käyttöoikeuden
myöntäminen. Älä luota asiakkaan tunnistetietojen metatietoihin todisteena kutsujasta.

Asiakas kutsuu nimenomaisesti `client.session.send_discover("2026-07-28")`,
tarkistaa palautetun `DiscoverResult`arvon ja ottaa sen käyttöön. SDK 2.3.0:ssa modernin tilan pakottaminen
voi täyttää ominaisuuksien selvityksen synteettisillä tiedoilla etukäteen; pelkkä
`session.discover()` kutsu jälkikäteen ei todista, että viestiliikenteessä tehtiin kysely.
Todellisen tuloksen käyttöönotto päivittää paikalliset metatiedot luomatta
protokollaistuntoa.

Tavalliset onnistuneet tulokset sisältävät `resultType: "complete"`. Ominaisuuksien selvitys,
luettelot, resurssien lukeminen ja resurssimallien luettelointi sisältävät myös `ttlMs`
ja `cacheScope`. Nollan TTL-arvo tarkoittaa, ettei tuoretta tietoa käytetä uudelleen välimuistista. Yksityisten välimuistitietojen
on pysyttävä rajattuina niiden käyttöön oikeutetulle kutsujalle, vaikka resurssin URI täsmäisi.
Palauta työkalut määrätyssä järjestyksessä; sen ei tarvitse olla aakkosjärjestys.

## MRTR

Työkalu `prepare_brief` tarvitsee yleisövalinnan, joka ei sisällä arkaluonteisia tietoja:

1. Asiakas kutsuu työkalua aiheen kanssa.
2. Palvelin tarkistaa asiakkaan käyttäjältä syötteen pyytämisen ominaisuuden ja palauttaa
   `InputRequiredResult` objektin, jossa on `elicitation/create` pyyntö ja objektin skeema.
3. Asiakas kerää yleisön tiedot ja yrittää kutsua samaa työkalua uudelleen käyttäen
   `inputResponses`, uudella JSON-RPC-pyynnön tunnisteella.
4. Palvelin lukee `ctx.input_responses`arvon, validoi vastauksen ja palauttaa
   valmiin briefin.

Korkean tason `Client` hoitaa uudelleenyritykset takaisinkutsunsa kautta. Testi myös
käyttää `client.session.call_tool(..., allow_input_required=True)` tarkastellakseen
välitulosta ja antaakseen vastauksen nimenomaisesti. SDK 2.3.0:n vanhaa
`ctx.elicit()` taustakanava-apumetodia ei tarkoituksella **käytetä** modernissa
palvelimessa. Mitään sivuvaikutuksia aiheuttavaa työtä ei tehdä ennen vastauksen validointia.

Läpinäkymätön `requestState`arvo on tarvittaessa palautettava muuttamattomana. Suojaa
käyttöoikeuksiin tai liiketoimintalogiikkaan vaikuttava palvelintila sitomalla se eheystietoihin, kutsujan tunnisteeseen,
pyynnön parametreihin ja vanhenemisaikaan. Kertakäyttöiset toiminnot tarvitsevat myös palvelimen puoleisen
toistoneston. Tämä vain luku -yleisöesimerkki ei tarvitse jatkotilaa,
eikä siinä käsitellä käyttäjältä syötteen pyytämistä todennuksena tai toiminnon hyväksyntänä.

## Edistyminen ja peruutus

`stream_observations` käsittelee rajatun synteettisen erän. Jokainen valmistunut
tietue tuottaa `ctx.report_progress(...)`; tulos palautetaan vasta, kun
erä on valmis. Asiakas antaa edistymistakaisinkutsun vastaanottaakseen nämä
pyyntökohtaiset ilmoitukset.

Käytä peruutuksen huomioivia await-kutsuja, rajattuja eriä, aikarajoja ja `finally`
siivousta. Älä ota kiinni `BaseException` peruutuksesta äläkä vaienna sitä. MCP-pyynnön
peruuttaminen ei peruuta myöhempää kirjoitusta. Ennen kuin yrität uudelleen rikkoutunutta
pyyntöä, päätä, tarvitseeko sovellus idempotenssiavaimen.

Pitkäkestoiset muutosilmoitukset kuuluvat osoitteeseen `subscriptions/listen`, valinnaisesti käyttöön otettavaan
POST-vastauksen tietovirtaan, eivät erilliseen GET-pyyntöön tai istunnon laajuiseen SSE-kanavaan.
Yhden toiminnon edistyminen pysyy kyseisen toiminnon vastausvirrassa.

## Resurssit, kehotteet ja virheet

Palvelin tarjoaa `lesson://catalog`, mallin
`lesson://documents/{document}`ja `review_evidence`. Asiakirjaparametri
on sallittujen arvojen luettelossa sen sijaan, että sitä tulkittaisiin tiedostopoluksi. Kehote
tuottaa mallille ehdotetun syötteen; se ei ole suoritettava valtuutuskäytäntö.

| Virhetilanne | Nykyinen käsittely |
| --- | --- |
| Versiota ei tueta | JSON-RPC-virhe `-32022`, jossa ilmoitetaan tuetut versiot |
| HTTP-reititysotsakkeen/ristiriita | JSON-RPC-virhe `-32020` |
| Pakollinen ominaisuus puuttuu | JSON-RPC-virhe `-32021` |
| Resurssia ei löydy tai parametrit ovat virheelliset | JSON-RPC-virhe `-32602` |
| Tuntematon metodi | JSON-RPC-virhe `-32601` |
| Työkalun validointi/epäonnistui | Työkalun tulos, jossa on `isError: true` |

Streamable HTTP:ssä vastaus välittyy osittain tilakoodissa:

- Tukematon metodi, kuten käytöstä poistettu `ping`, palauttaa HTTP `404` -tilakoodin
  `-32601`Tämä eroaa pelkästä `404` vastauksesta päätepisteeltä, joka ei tue
  MCP:tä lainkaan.
- Hyväksytty ilmoituksen POST-pyyntö palauttaa `202 Accepted` -tilakoodin ilman vastausrungon sisältöä. Heinäkuun ydinmääritys
  ei määritä ilmoitusta, jonka HTTP-asiakkaan olisi lähetettävä; peruuta HTTP-pyyntö
  sulkemalla sen vastaus.
- Kun kutsu lähettää edistymisilmoituksia ennen valmistumistaan, palvelin lähettää
  `text/event-stream` vastauksen. Palvelinten PITÄISI lähettää `X-Accel-Buffering: no` jotta
  välityspalvelimet eivät puskuroi sitä, ja säännölliset SSE-kommentit pitävät yhteyden elossa. Kutsu, joka
  ei lähetä mitään, palauttaa tavallista JSON-muotoista dataa.

`test_http_request_contract_and_boundary` ja
`test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json`
tiedostossa [testit/test_advanced.py](../../../../05-AdvancedTopics/tests/test_advanced.py) tarkistavat kunkin tapauksen.

Heitä SDK:n `ToolError` odotettujen työkaluvikojen yhteydessä; älä palauta
näennäisesti onnistunutta merkkijonoa, joka alkaa sanalla "Error". Älä paljasta palveluntarjoajan
URL-osoitteita, jotka sisältävät avaimia, tunnuksia tai poikkeusten raakoja sisältöjä.

## Lokitus ja laajennukset

Kirjoita toimintalokit stdio-käytössä stderr-virtaan, älä koskaan stdout-virtaan. Suosi
OpenTelemetrya tuotantoympäristön telemetriaan. Protokollan lokitus on vanhentunut; jos
ylläpidät sitä, aseta `io.modelcontextprotocol/logLevel` kullekin **pyynnölle, joka** pyytää
sitä, äläkä lähetä protokollaviestiä kutsuista, joissa sitä ei pyydetä. `logging/setLevel`
ja `ping` on poistettu.

Pitkäkestoiset Tasks-toiminnot siirrettiin ytimestä
[Tasks-laajennukseen](https://modelcontextprotocol.io/extensions/tasks).
Sovi laajennusten tuesta nimenomaisesti. Älä kopioi aiempia kokeellisia
`tasks/result` tai `tasks/list` esimerkkejä nykyiseen toteutukseen. Tämä
rajattu ydinesimerkki ei ilmoita Tasks-tukea.

## Harjoittele

Tarkastele testissä MRTR:n raakaa tulosta. Hylkää käyttäjältä syötteen pyyntö ja varmista,
ettei briefiä palauteta. Lisää peruutustesti itse hallitsemasi palveluntarjoajaoperaation ympärille
ja sisällytä siihen resurssien siivous. Älä oleta, että peruutus
kumoa ulkoisen toiminnon.

## Tarkista ja kertaa

Valtuuttaako `input_required` tulos sivuvaikutuksen? Ei. Se pyytää
lisätietoja; valtuutus ja mahdollinen hyväksyntä pysyvät erillisinä.
Ominaisuuksien selvitys kuvaa kyvykkyyksiä, ja jokainen nykyinen pyyntö sisältää omat
metatietonsa sen sijaan, että luotettaisiin protokollaistuntoon.

## Lähteet

- [Versiohistoria](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Python SDK:n lähdekoodi versiossa v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Mitä seuraavaksi

**Edellinen:** [mukautettu siirtotapa](../mcp-transport/README.md) ·
**Seuraava:** [vastakkaisasettelu usean agentin päättelyssä](../mcp-adversarial-agents/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->