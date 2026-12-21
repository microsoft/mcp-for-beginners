# Mukauta siirtotapaa muuttamatta MCP:tä

Tämä oppitunti perustuu versioon [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Käytä Pythonia **3.13.17** ja virallista `mcp` SDK:ta **2.3.0**, kiinnitettynä tiedostossa
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Vaihe 5 · Edistynyt · Arvioitu kesto 60–120 minuuttia**, ilman asennusta, latauksia
ja pilvipalvelujen käyttöönottoa. Suorita ensin [Moduuli 09](../../09-CaseStudy/README.md)
ja valmistele [paikallinen testiympäristö](../README.md#run-and-validate).
Siirtotapa välittää MCP-viestejä asiakkaan ja palvelimen välillä.
Myrkyllinen viesti epäonnistuu toistuvasti käsittelyssä ja edellyttää harkittua
käsittelykäytäntöä loputtoman uudelleenyritysloopin sijaan.
Idempotentti toiminto voidaan toistaa aiheuttamatta lisävaikutuksia.
Palvelimen lähettämät tapahtumat (SSE) ovat tapa, jolla palvelin voi lähettää tapahtumia HTTP:n kautta.
JSON-RPC on pyyntöjen ja vastausten viestimuoto.
Usean edestakaisen viestin pyyntö (MRTR) antaa palvelimen pyytää syötettä ennen kuin asiakas
yrittää toimintoa uudelleen vastauksen kanssa.

## Oppimistavoitteet

- Erota JSON-RPC:n/MCP-semantiikka siirtotavan toimitusmekanismista.
- Toteuta rajatut jonot, vastausten kohdistus ja peruutusten siivous.
- Säilytä pyyntökohtaiset metatiedot ja nykyinen etsintätoiminta.
- Arvioi Event Grid/ja Event Hubs -malleja keksimättä SDK-rajapintoja.
- Suosi vakiomuotoisia siirtotapoja, kun yhteentoimivan asiakkaan on yhdistettävä palvelimeen.

## Suorita esimerkki

Tämä [jonosiirtotapa](../../../../05-AdvancedTopics/samples/queue_transport.py) havainnollistaa
sovittimen rajaa. Se käyttää julkisia matalan tason `Server` takaisinkutsuja,
virallisen SDK:n muistivirtoja ja `ClientSession`.

Suorita `05-AdvancedTopics`:

```powershell
python samples\queue_transport.py
python -m pytest tests\test_advanced.py -q
```

Jonoesimerkki luettelee työkalun `echo` ja tulostaa `Bounded queue transport`.
Testit raportoivat läpäisy/ja epäonnistumisyhteenvedon. Jos `mcp` ei voi tuoda, aktivoi
ympäristö hakemistosta [moduulin määritys](../README.md#run-and-validate).

Kaksi rajattua yhden viestin jonoa välittää `SessionMessage` objekteja asiakkaan ja palvelimen välillä. SDK käsittelee pyyntötunnukset, etsinnän, versiotiedot,
skeemat ja vastauskuoret. Sovitin käynnistää palvelimen tehtäväryhmässä
ja peruuttaa
sen/odottaa sen päättymistä yhteyden sulkeutuessa. Hyötykuorman validointi
rajoittaa kaiutusyötteen 1 000 merkkiin.

Tämä on **prosessin sisäinen opetuskäyttöön tarkoitettu siirtotapa,**, ei välittäjän siirtomuoto,
pysyvä jono eikä hajautettu valtuutusmekanismi. Se ei väitä tarjoavansa
Event Grid-, Event Hubs-, Kafka- tai Pulsar-yhteyttä. Todellisen verkkosovittimen
on sarjoitettava ja validoitava kehykset sekä todennettava yhteyskumppaninsa erikseen.

## Säilytä nykyinen sopimus

Jokainen pyyntö on itsenäinen; etsintä ei luo istuntoa.
Käytä `server/discover`pyyntökohtaista versiota ja asiakkaan ominaisuuksia sekä
`resultType` tulosten yhteydessä. Vakaat luettelot sisältävät nykyiset välimuistivihjeet. Pidä
siirtotavan viestin tunniste erillään JSON-RPC-pyynnön tunnisteesta.

Toimita pyyntökohtaiset edistymis- ja diagnostiikkailmoitukset niiden
alkuperäisen toiminnon yhteydessä. Palauta MRTR `input_required` tulokset ja käsittele
asiakkaan uudelleenyritys sen sijaan, että tekisit pyytämättömiä käänteisiä RPC-kutsuja. Validoi kaikki
jatkotila äläkä päättele valtuutusta jonon osiosta.

Pysyvän välittäjän vähintään kerran tapahtuva toimitus ei tee sivuvaikutuksia aiheuttavasta työkalusta
täsmälleen kerran suoritettavaa. Määritä sovellustason idempotenssi, kaksoiskappaleiden esto, rajattu
säilytysaika, määräajat, peruutus ja myrkyllisten viestien käsittely. Uudelleentoimitus
epävarman lopputuloksen jälkeen ei saa suorittaa maksullista toimintoa huomaamatta toistamiseen.

## Vakiomuotoinen HTTP-vaihtoehto

Tämä [HTTP-esimerkki](../../../../05-AdvancedTopics/samples/http_server.py) käyttää virallista Streamable HTTP -
siirtotapaa sekä loopback Host- ja/Origin-tarkistuksia. Suorita se moduulin hakemistosta:

```powershell
python samples\http_server.py
```

Nykyisissä POST-pyynnöissä on `Mcp-Method` ja `Mcp-Name` tarvittaessa.
`MCP-Protocol-Version` ja rungon metatietojen on vastattava toisiaan. GET-virrat, SSE-tapahtumien
tunnukset, `Last-Event-ID` uudelleentoimitus ja protokollan istunto-otsakkeet eivät kuulu
nykyiseen siirtotapaan. Pitkäkestoiset muutosten ilmoitukset käyttävät erikseen käyttöön otettua
`subscriptions/listen` POST-virtaa.

Paikallinen aritmetiikkapalvelin on tarkoituksella todentamaton eikä sisällä
suojattuja tietoja. Käytä [OAuth-esimerkkiä](../mcp-oauth2-demo/README.md) ennen kuin
suunnittelet suojattua etäkäyttöönottoa.

## Event Grid- ja Event Hubs -suunnitteluharjoitus

Pidä vakioitu MCP-päätepiste reunalla ja käytä välittäjää työkalun taustalla,
paitsi jos sekä asiakas että palvelin toteuttavat tarkoituksella saman mukautetun
siirtotavan. Näin säilyvät asiakkaiden yhteentoimivuus ja välittäjän
toimitussemantiikan erillisyys protokollan toiminnasta.

Päätä Event Gridin osalta, miten webhook kuittaa vastaanoton erillään
työkalun valmistumisesta, miten kaksoistapahtumat tunnistetaan ja mistä vastaus
voidaan noutaa. Määritä Event Hubsin osalta osioavaimet, kuluttajien tarkistuspisteet,
järjestys ja säilytysaika. Käytä molemmissa malleissa hallinnoituja tunnistetietoja, vähimpiä
käyttöoikeuksia, salausta, turvallista telemetriaa ja toimintokohtaista valtuutusta.

Testaa järjestyksestä poikkeava toimitus, kaksoistoimitus, liian suuret viestit,
peruutukset, vanhentuneet pyynnöt ja kadonneet vastaukset. Mittaa viive ja jonon
pituus rajatulla työkuormalla. Jonoesimerkin testit eivät osoita toimivaa
Azure-välittäjän toimitusta, käyttöönottoa tai suorituskykyä; ne edellyttävät käyttöönotettuja
resursseja ja erillisiä testejä.

## Tarkista ja kertaa

Tarjoaako prosessin sisäinen jonoesimerkki pysyvän toimituksen? Ei. Sen rajatut
jonot havainnollistavat viestinvaihtoa ja siivousta yhdessä prosessissa. Hajautettu
sovitin tarvitsee erikseen varmennetun todennuksen, toimituksen ja uudelleentoiston
toiminnan säilyttäen samalla MCP-pyyntö- ja vastaussopimuksen.

## Viitteet

- [Siirtotapavaatimukset](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Mitä seuraavaksi

**Edellinen:** [kontekstin suunnittelu](../mcp-contextengineering/README.md) ·
**Seuraava:** [protokollaominaisuudet](../mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->